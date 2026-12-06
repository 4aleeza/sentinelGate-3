#!/usr/bin/env bash
set -uo pipefail
root=evidence/experiments/stage6-fast
export PYTHONDONTWRITEBYTECODE=1
set -o noclobber

{
  date -u
  echo 'COMMAND: python scripts/stage6_aggregate.py evidence/experiments/stage6-fast'
  python scripts/stage6_aggregate.py "$root"
  echo 'COMMAND: python scripts/stage6_report.py evidence/experiments/stage6-fast results'
  python scripts/stage6_report.py "$root" results
} > "$root/final_aggregation.txt" 2>&1
report_status=$?

{
  date -u
  echo 'COMMAND: ip netns list'
  ip netns list
  echo 'COMMAND: ip -o link show'
  ip -o link show
  echo 'COMMAND: ip -o addr show'
  ip -o addr show
  echo 'COMMAND: tc -s qdisc show'
  tc -s qdisc show
  echo 'COMMAND: ps -eo pid,comm'
  ps -eo pid,comm
  echo 'COMMAND: direct namespace, link, address, qdisc, and process assertions in scripts/stage6_finalize.sh'
  if [[ -z $(ip netns list) &&
        -z $(ip -o link show | awk '$2 != "lo:"') &&
        -z $(ip -o addr show | awk '$2 != "lo" || ($4 != "127.0.0.1/8" && $4 != "::1/128")') &&
        -z $(tc qdisc show | awk '/^qdisc / && ($2 != "noqueue" || $5 != "lo")') &&
        -z $(pgrep -x 'dumpcap|tshark|tcpdump') ]]; then
    echo 'PASS: direct cleanup assertions'
  else
    echo 'FAIL: direct cleanup assertions'
    false
  fi
} > "$root/final_cleanup.txt" 2>&1
cleanup_status=$?

{
  date -u
  echo 'COMMAND: PYTHONDONTWRITEBYTECODE=1 python -m pytest -q'
  python -m pytest -q
} > "$root/final_pytest.txt" 2>&1
pytest_status=$?

{
  date -u
  echo 'COMMAND: python - evidence/experiments/stage6-fast results/per_run.csv (independent Decimal calculation in scripts/stage6_finalize.sh)'
  python - "$root" results/per_run.csv <<'PY'
import csv
import sys
from decimal import Decimal
from pathlib import Path

root, aggregate = map(Path, sys.argv[1:])
with aggregate.open(newline="") as source:
    runs = {}
    for row in csv.DictReader(source):
        runs.setdefault(row["condition"], row)
assert len(runs) >= 2, "Fewer than two conditions are available for independent verification"
print("run,independent_success_fraction,aggregated_success_fraction,independent_goodput_Bps,aggregated_goodput_Bps,match")
for row in list(runs.values())[:2]:
    run = row["run"]
    with (root / run / "raw_requests.csv").open(newline="") as source:
        data = list(csv.DictReader(source))
    data.sort(key=lambda request: int(request["sequence"]))
    assert [int(r["sequence"]) for r in data] == list(range(1, 101))
    valid = [r for r in data if r["http_status"] == "200" and r["outcome"] == "success"]
    good_bytes = sum(int(r["response_bytes"]) for r in valid)
    interval_ns = int(data[-1]["monotonic_end_ns"]) - int(data[0]["monotonic_start_ns"])
    success = Decimal(len(valid)) / Decimal(100)
    goodput = Decimal(good_bytes * 10**9) / Decimal(interval_ns)
    matches = (abs(success - Decimal(row["success_rate"])) < Decimal("1e-12")
               and abs(goodput - Decimal(row["goodput_bytes_per_second"])) < Decimal("1e-8"))
    print(f'{run},{success},{row["success_rate"]},{goodput},{row["goodput_bytes_per_second"]},{matches}')
    assert matches
PY
} > "$root/final_independent_comparison.txt" 2>&1
comparison_status=$?

printf 'aggregation=%s cleanup=%s pytest=%s comparison=%s\n' \
  "$report_status" "$cleanup_status" "$pytest_status" "$comparison_status"
(( report_status == 0 && cleanup_status == 0 && pytest_status == 0 && comparison_status == 0 ))
