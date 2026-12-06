# Stage 6 status

## M1 — design and harness in progress

- Read the requested design and prior-stage documents, Stage 3 case definitions and topology and case scripts. No previous Stage 6 status was present. `docs/experiments.md` records the proposed definitions before any experiment runs.
- `evidence/experiments/stage6_capability_probe.txt` records a real container probe: installed `tc` rejects `netem ... seed`, and `command -v ethtool` exits 1. The `nstat` executable is present. Seeded netem and offload collection therefore need an explicitly documented workable approach before the harness can satisfy the design.
- M1 is incomplete: scripts, tests and saved pytest output are not yet built. No pilot or full experiment has been run.
- Added preliminary `scripts/sg-stage6-netem.sh` and `scripts/sg-stage6-address.sh`; these helpers have not yet been tested. The netem helper currently omits a seed because the installed `tc` rejected that option. The remaining M1 harness and tests are outstanding.

## Stage 6 fast-path checks

- Corrected Windows line endings in both Stage 6 shell helpers after the first address-helper probe failed. The original output is in `evidence/experiments/stage6_helper_probe.Jhf2bQ.txt`.
- The retry verified the source address with ICMP. The 2% qdisc on R1 egress started with zero counters and recorded 505 sent and 14 dropped. The helper removed the qdisc and address, and direct checks after topology removal found only loopback. See `evidence/experiments/stage6_helper_probe.F17FbT.txt`.
- Added the benign echo workload client and descriptive-statistics functions. The client passed a two-request integration check with fresh services and at least 250 ms between starts. No run secret was found in its smoke artifacts. Direct cleanup checks found no project namespaces, interfaces, extra addresses, netem qdiscs or capture processes. See `evidence/experiments/stage6_workload_check.RFJvl4.txt` and `evidence/experiments/stage6_workload_smoke.LW1h7M/`.
- The focused tests passed for classification, sample standard deviation, goodput and the three observed-loss calculations. See `evidence/experiments/stage6_metrics_tests.kL6KO8.txt`.
- M1 remains incomplete. Per-run orchestration, evidence collection and aggregation output are outstanding. Zero experiment runs were completed.
- The normal regression command `python -m pytest -q` passed all 136 tests, including the 10 new Stage 6 tests. The same session recorded only loopback and its default qdisc, with no project namespaces or capture processes. See `evidence/experiments/stage6_pytest.Vttr1J.txt`.
- SC-01 through SC-15 did not run under netem. There is no condition summary, case matrix or independent two-run verification.

## Fast-path resume

- Added the benign workload runner and checked its shell syntax. First runtime validation pending.

## Resume verification and runner preparation

The first baseline directory contained 46 request rows and lacked an exit marker and manifest. Its raw files were retained, and an INVALID marker records the incomplete attempt. The revised runner stages the workload and predefined cases with separate service logs, collects observations before sealing the manifest, and checks cleanup directly. Runtime validation follows.

Baseline 04 passed in 100 seconds, including the predefined case phase. The starting 0% qdisc counters were zero. The workload produced 100 request records, no HTTP 429, zero P1/P2 capture drops and healthy service checks. Cleanup, run-secret scan and SHA-256 manifest passed. Baselines 01 and 02 were still active when inspected and were stopped after diagnosing curl's write-out delay. Both are retained as invalid. Baseline 03 was rejected at startup because the qdisc had already counted one packet before workload traffic. IPv6 was disabled in the router namespaces for subsequent runs.

## First interleaved block

Seed 6102 gave baseline, 2%, 5%. Runs 04, 05 and 06 were valid in that order, taking 100, 103 and 103 seconds. All issued 100 requests, with zero HTTP 429 and zero P1/P2 capture drops. See the first-block CSVs and tables in evidence/experiments/stage6-fast/block-1-summary/. Every condition ran the full predefined case set. Attempts 01, 02 and 03 remain excluded.

## Final Stage 6 verification

9 valid workloads (baseline 3, loss2 3, loss5 3). Predefined case sets in valid runs: baseline 3, loss2 3, loss5 3. Case outcomes: 135 as expected, 0 unexpected, 0 timeout.

The retained invalid attempts are listed in [experiments.md](experiments.md). The recorded execution order is in the block plan files and progress log.

Final direct cleanup passed. Existing regression suite passed with 136 tests. Independent success-rate and goodput verification matched in two runs. Per-run secret scan outputs and the final check evidence are under evidence/experiments/stage6-fast/.
