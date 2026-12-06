#!/usr/bin/env bash
set -Eeuo pipefail
block=${1:?block number}
seed=${2:?shuffle seed}
number=${3:?first unused run number}
budget=${4:?run budget in seconds}
deadline=${5:?latest allowed UTC completion epoch}
phase=${6:-full}
[[ $phase == full || $phase == workload-only || $phase == deadline-aware ]]
root=evidence/experiments/stage6-fast
plan=$root/block-$block.txt
set -o noclobber
{
  date -u
  printf 'COMMAND: bash scripts/stage6_block.sh'; printf ' %q' "$@"; printf '\n'
  printf 'COMMAND: python - %q (seeded shuffle of baseline, loss2, loss5)\n' "$seed"
  python - "$seed" <<'PY'
import random, sys
order = ["baseline", "loss2", "loss5"]
random.Random(int(sys.argv[1])).shuffle(order)
print(*order, sep="\n")
PY
} > "$plan"
set +o noclobber
mapfile -t conditions < <(tail -n 3 "$plan")
remaining=${#conditions[@]}
for condition in "${conditions[@]}"; do
  if [[ $block == 1 && $condition == baseline ]]; then
    bash scripts/stage6_run.sh baseline 04
    continue
  fi
  complete=0
  for attempt in 1 2; do
    now=$(date -u +%s)
    run_phase=$phase
    run_budget=$budget
    if [[ $phase == deadline-aware ]]; then
      workload_budget=$((budget - 55))
      if (( now + budget + (remaining - 1) * workload_budget <= deadline )); then
        run_phase=full
      else
        run_phase=workload-only
        run_budget=$workload_budget
      fi
    fi
    if (( now + run_budget > deadline )); then
      printf '%s stopping before block %s condition %s to preserve finalization time\n' \
        "$(date -u +%FT%TZ)" "$block" "$condition" | tee -a "$root/progress.txt"
      exit 3
    fi
    while printf -v id '%02d' "$number" && compgen -G "$root/run-$id-*" >/dev/null; do
      number=$((number+1))
    done
    if bash scripts/stage6_run.sh "$condition" "$id" "$run_phase"; then
      complete=1
      break
    fi
    number=$((number+1))
  done
  (( complete == 1 )) || exit 1
  remaining=$((remaining-1))
done
