#!/usr/bin/env bash
set -Eeuo pipefail
cd /work
cp -r /source/backend /source/gateway /source/scripts /source/demo_ui /source/tests /source/docs /work/
mkdir -p /work/evidence
ln -s /source/results /work/results
for dir in captures experiments; do
  ln -s "/source/evidence/$dir" "/work/evidence/$dir"
done
mkdir -p /work/evidence/logs
ln -s /source/evidence/logs/stage4_coverage.txt /work/evidence/logs/stage4_coverage.txt
ln -s /source/evidence/logs/stage4_summary.json /work/evidence/logs/stage4_summary.json
export PYTHONDONTWRITEBYTECODE=1
export SG_BAN_BASE_SECONDS=10 SG_BAN_MAX_SECONDS=20
export SENTINELGATE_JWT_SECRET="$(python -c 'import secrets; print(secrets.token_hex(32))')"
mkdir -p /run/sentinelgate evidence/demo
run_id="$(date -u +%Y%m%dT%H%M%SZ)"
export SG_CONSOLE_LOG="/work/evidence/demo/startup_${run_id}.txt"
checklist=/run/sentinelgate/checklist
run_check() {
  local label="$1"; shift
  printf '%s\t%s\trunning\n' "$(date -u +%FT%TZ)" "$label" >>"$checklist"
  { echo 'COMMAND: date -u'; date -u; printf 'COMMAND:'; printf ' %q' "$@"; printf '\n'; } >>"$SG_CONSOLE_LOG"
  if "$@" >>"$SG_CONSOLE_LOG" 2>&1; then
    printf '%s\t%s\tpassed\n' "$(date -u +%FT%TZ)" "$label" >>"$checklist"
  else
    printf '%s\t%s\tfailed\n' "$(date -u +%FT%TZ)" "$label" >>"$checklist"
    cat "$SG_CONSOLE_LOG" >&2
    return 1
  fi
}
cleanup() {
  {
    echo 'COMMAND: date -u'; date -u
    echo 'COMMAND: bash scripts/stage2_down.sh'; bash scripts/stage2_down.sh
    echo 'COMMAND: bash scripts/topo_down.sh'; bash scripts/topo_down.sh
    echo 'COMMAND: ip netns list'; ip netns list
    echo 'COMMAND: ip -br link'; ip -br link
    echo 'COMMAND: ip -br address'; ip -br address
    echo 'COMMAND: tc qdisc show'; tc qdisc show
    echo 'COMMAND: ps -eo comm'; ps -eo comm
  } 2>&1 | tee -a "$SG_CONSOLE_LOG"
}
trap 'cleanup' EXIT
trap 'exit 0' TERM INT
python -m uvicorn demo_ui.controller:app --host 0.0.0.0 --port 8088 &
controller=$!
printf 'SG_BAN_BASE_SECONDS=%s\nSG_BAN_MAX_SECONDS=%s\n' "$SG_BAN_BASE_SECONDS" "$SG_BAN_MAX_SECONDS" >>"$SG_CONSOLE_LOG"
if run_check "Build evidence snapshot" python scripts/build_console_data.py &&
   run_check "Start topology and services" bash scripts/stage2_up.sh &&
   run_check "Verify routing and isolation" bash scripts/verify_topo.sh &&
   run_check "Check gateway and backend" ip netns exec sg-client curl --noproxy '*' -fsS http://10.10.3.10:8000/ready; then
  touch /run/sentinelgate/ready
fi
wait "$controller"

