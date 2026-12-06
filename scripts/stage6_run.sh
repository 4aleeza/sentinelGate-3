#!/usr/bin/env bash
set -Eeuo pipefail
condition=${1:?condition}
number=${2:?run number}
phase=${3:-full}
[[ $phase == full || $phase == workload-only ]]
invocation=(bash scripts/stage6_run.sh "$@")
[[ $number =~ ^[0-9]{2}$ ]]
case "$condition" in baseline) loss=0;; loss2) loss=2;; loss5) loss=5;; *) exit 2;; esac
root=evidence/experiments/stage6-fast
id=run-$number-$condition
dir=$root/$id
mkdir -p "$root"
if [[ -d $dir ]]; then
  python - "$dir" <<'CHECK'
import csv, hashlib, json, sys
from pathlib import Path
root = Path(sys.argv[1])
assert (root / "VALID").is_file() and not (root / "INVALID").exists()
with (root / "MANIFEST.csv").open(newline="") as manifest:
    rows = list(csv.DictReader(manifest))
required = {"raw_requests.csv", "observations.csv", "P1.pcapng", "P2.pcapng"}
if json.loads((root / "config.json").read_text()).get("security_case_phase", True):
    required.add("security_cases.csv")
assert required <= {row["file"] for row in rows}
assert all(hashlib.sha256((root / row["file"]).read_bytes()).hexdigest() == row["sha256"] for row in rows)
CHECK
  exit
fi
mkdir "$dir"
SECONDS=0
progress() { printf '%s %s %s\n' "$(date -u +%FT%TZ)" "$id" "$*" | tee -a "$root/progress.txt"; }
record() { local file=$1; shift; { date -u; printf 'COMMAND:'; printf ' %q' "$@"; printf '\n'; "$@"; } > "$dir/$file" 2>&1; }
progress "started via $(printf '%q ' "${invocation[@]}")"
exec 3> "$dir/commands.txt"
BASH_XTRACEFD=3
date -u >&3
set -x
finish() {
  local status=$?
  trap - EXIT
  set +e
  for pid in ${p1:-} ${p2:-}; do kill -TERM "$pid" 2>/dev/null; wait "$pid"; done
  for pid in ${gateway:-} ${backend:-}; do kill "$pid" 2>/dev/null; wait "$pid"; done
  if [[ ${topology:-} ]]; then
    if [[ ${qdisc:-} ]]; then bash scripts/sg-stage6-netem.sh remove || status=1; fi
    if [[ ${case_addresses:-} ]]; then bash scripts/sg-case-addresses.sh down || status=1; fi
    bash scripts/sg-stage6-address.sh down || status=1
    bash scripts/topo_down.sh || status=1
  fi
  record cleanup.txt bash -e -c '
    ip netns list; ip -o link show; ip -o addr show; tc -s qdisc show; ps -eo pid,comm
    [[ -z $(ip netns list) ]]
    [[ -z $(ip -o link show | grep -vE "^[0-9]+: lo:") ]]
    [[ -z $(ip -o addr show | grep -vE "^[0-9]+: lo[[:space:]]+inet(6)? (127\.0\.0\.1/8|::1/128) ") ]]
    [[ -z $(tc qdisc show | grep "^qdisc " | grep -v "qdisc noqueue .* dev lo ") ]]
    [[ -z $(pgrep -x "dumpcap|tshark|tcpdump") ]]
  ' || status=1
  set +x
  if printf '%s\n' "$SENTINELGATE_JWT_SECRET" | grep -a -rFq -f /dev/stdin "$dir"; then
    status=1
    printf 'Secret found\n' > "$dir/secret_scan.txt"
  else
    grep_status=$?
    (( grep_status == 1 )) || status=1
    { date -u; echo 'COMMAND: grep -a -rFq -f /dev/stdin on run directory, secret provided through stdin'; echo "grep exit: $grep_status"; } > "$dir/secret_scan.txt"
  fi
  marker=INVALID
  (( status != 0 )) || marker=VALID
  { date -u; printf 'COMMAND:'; printf ' %q' "${invocation[@]}"; printf '\n'; printf 'exit=%s wall_seconds=%s\n' "$status" "$SECONDS"; } > "$dir/$marker"
  exec 3>&-
  python - "$dir" <<'PY'
import csv, hashlib, sys
from pathlib import Path
root = Path(sys.argv[1])
with (root / "MANIFEST.csv").open("x", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(("file", "sha256"))
    for p in sorted(root.iterdir()):
        if p.name != "MANIFEST.csv":
            writer.writerow((p.name, hashlib.sha256(p.read_bytes()).hexdigest()))
PY
  manifest_status=$?
  [[ $marker != INVALID ]] || status=1
  progress "$marker wall_seconds=$SECONDS manifest_exit=$manifest_status"
  (( manifest_status == 0 )) || exit 1
  exit "$status"
}
set +x
export SENTINELGATE_JWT_SECRET="$(python -c 'import secrets; print(secrets.token_hex(32))')"
set -x
trap finish EXIT
trap 'exit 130' INT TERM
topology=1
record topology.txt bash scripts/topo_up.sh
record address.txt bash scripts/sg-stage6-address.sh up
for ns in sg-r1 sg-r2; do
  record "$ns-ipv6.txt" ip netns exec "$ns" sysctl -w net.ipv6.conf.all.disable_ipv6=1
done
record netem_apply.txt bash scripts/sg-stage6-netem.sh apply "$loss"
qdisc=1
record qdisc_before.txt ip netns exec sg-r1 tc -s qdisc show dev sg-r11
python - "$condition" "$loss" "$dir" "$phase" <<'PY'
import json, subprocess, sys
from pathlib import Path
condition, loss, root, phase = sys.argv[1:]
config = dict(condition=condition, configured_loss_percent=int(loss), security_case_phase=phase == "full",
    interface="sg-r11", direction="R1 egress toward R2, client to gateway",
    netem_command=f"ip netns exec sg-r1 tc qdisc add dev sg-r11 root netem loss {loss}%",
    netem_seed="unsupported", netem_seed_error='What is "seed"?',
    offload="unavailable", offload_error='exec of "ethtool" failed: No such file or directory',
    utc=subprocess.check_output(["date", "-u"], text=True).strip())
(Path(root) / "config.json").write_text(json.dumps(config, indent=2) + "\n")
PY
grep -q 'qdisc netem ' "$dir/qdisc_before.txt"
grep -q 'Sent 0 bytes 0 pkt (dropped 0,' "$dir/qdisc_before.txt"
if (( loss )); then grep -Fq "loss $loss%" "$dir/qdisc_before.txt"; else ! grep -q 'loss ' "$dir/qdisc_before.txt"; fi
capture() {
  local ns=$1 iface=$2 name=$3
  local cmd=(ip netns exec "$ns" dumpcap -i "$iface" -s 96 -f 'host 10.10.1.200 and tcp port 8000' -w "$dir/$name.pcapng")
  { date -u; printf 'COMMAND:'; printf ' %q' "${cmd[@]}"; printf '\n'; } > "$dir/$name.txt"
  "${cmd[@]}" >> "$dir/$name.txt" 2>&1 &
}
capture sg-client sg-c0 P1; p1=$!
capture sg-r2 sg-r20 P2; p2=$!
for name in P1 P2; do
  for ((i=0;i<50;i++)); do
    grep -q 'File:' "$dir/$name.txt" && break
    sleep .1
  done
  (( i < 50 ))
done
start() {
  local ns=$1 module=$2 host=$3 port=$4 name=$5
  local cmd=(ip netns exec "$ns" /opt/venv/bin/uvicorn "$module" --host "$host" --port "$port" --no-proxy-headers --workers 1)
  { date -u; printf 'COMMAND:'; printf ' %q' "${cmd[@]}"; printf '\n'; } > "$dir/$name.log"
  "${cmd[@]}" >> "$dir/$name.log" 2>&1 &
}
start sg-backend backend.app:app 10.10.4.10 9000 backend; backend=$!
start sg-gateway gateway.app:app 10.10.3.10 8000 gateway; gateway=$!
health() {
 ip netns exec sg-backend curl -fsS --max-time 2 http://10.10.4.10:9000/health
 ip netns exec sg-gateway curl -fsS --max-time 2 http://10.10.3.10:8000/health
}
for ((i=0;i<50;i++)); do
  if health >/dev/null 2>&1; then break; fi
  sleep .2
done
(( i < 50 ))
monitor() {
  ip netns exec sg-gateway python -c 'import os, sys, urllib.request; sys.path.insert(0,"scripts"); from mint_token import mint; token=mint("monitor",os.environ["SENTINELGATE_JWT_SECRET"]); print(urllib.request.urlopen(urllib.request.Request("http://10.10.3.10:8000/monitor/summary",headers={"Authorization":"Bearer "+token}),timeout=5).read().decode())'
}
record monitor_before.txt monitor
for ns in sg-client sg-gateway; do record "$ns-nstat-before.txt" ip netns exec "$ns" nstat -asz TcpRetransSegs TcpExtTCPTimeouts; done
record workload.txt ip netns exec sg-client python scripts/stage6_workload.py "$id" "$condition" "$dir/raw_requests.csv"
for ns in sg-client sg-gateway; do record "$ns-nstat-after.txt" ip netns exec "$ns" nstat -asz TcpRetransSegs TcpExtTCPTimeouts; done
record qdisc_after.txt ip netns exec sg-r1 tc -s qdisc show dev sg-r11
record monitor_after.txt monitor
record health_after.txt health
kill -0 "$backend" "$gateway" "$p1" "$p2"
kill -TERM "$p1" "$p2"
wait "$p1"; wait "$p2"
p1= p2=
for name in P1 P2; do grep -Eq 'Packets dropped: 0|dropped: 0|Packets received/dropped on interface .*: [0-9]+/0([[:space:]]|$)' "$dir/$name.txt"; done
python - "$dir" <<'PY'
import csv, sys
from pathlib import Path
root = Path(sys.argv[1])
with (root / "raw_requests.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 100, len(rows)
assert all(row["http_status"] != "429" for row in rows), "workload HTTP 429"
PY

if [[ $phase == full ]]; then
  kill "$gateway" "$backend"
  wait "$gateway" || [[ $? == 143 ]]
  wait "$backend" || [[ $? == 143 ]]
  gateway= backend=
  unset SG_BAN_BASE_SECONDS SG_BUCKET_REFILL_PER_SECOND
  export SG_BAN_BASE_SECONDS=10 SG_BUCKET_REFILL_PER_SECOND=0.001
  case_addresses=1
  record case_addresses.txt bash scripts/sg-case-addresses.sh up
  start sg-backend backend.app:app 10.10.4.10 9000 security_backend; backend=$!
  start sg-gateway gateway.app:app 10.10.3.10 8000 security_gateway; gateway=$!
  for ((i=0;i<50;i++)); do
    if health >/dev/null 2>&1; then break; fi
    sleep .2
  done
  (( i < 50 ))
  STAGE6_CASE_DIR="$dir" record security_cases.txt ip netns exec sg-client python scripts/stage3_cases.py
  [[ $(wc -l < "$dir/security_cases.csv") == 16 ]]
  record security_health_after.txt health
  kill -0 "$backend" "$gateway"
  record qdisc_after_security.txt ip netns exec sg-r1 tc -s qdisc show dev sg-r11
fi
record observations.txt python scripts/stage6_aggregate.py --observe "$dir"
