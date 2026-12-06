# Submission claims checklist

Requirements follow ROADMAP.md. Done means the mapped artifacts exist. Student actions require human completion.

| Stage | Acceptance item | Status | Evidence |
| --- | --- | --- | --- |
| 1 | Topology, IPv4 addresses, static routes, ping, traceroute and teardown | done | scripts/topo_up.sh; scripts/topo_down.sh; evidence/routing/topology-20261121T214546Z-719653384.txt; evidence/routing/cleanup-20261121T214546Z-719653384.txt |
| 1 | Complete addressing and ports | done | docs/diagrams/topology.svg; docs/diagrams/topology.md; docs/diagrams/topology.png |
| 2 | Backend, health/readiness, asynchronous proxy and routed traffic | done | backend/app.py; gateway/app.py; evidence/logs/stage2_integration.txt; evidence/logs/stage2_concurrency.json |
| 3 | JWT and request validation, rate limiting, risk, recovery and bans | done | gateway/security.py; gateway/risk_state.py; docs/thresholds.md |
| 3 | Allow, reject, limit, ban and expiry cases | done | evidence/logs/stage3_cases.csv; evidence/logs/stage3_run.txt; evidence/captures/stage3/summary.txt |
| 4 | Protected read-only monitoring and in-memory POC | done | gateway/observability.py; gateway/app.py; docs/architecture.md; evidence/logs/stage4_negative.json; evidence/logs/stage4_readonly.json |
| 4 | Structured event and counter comparisons | done | evidence/logs/stage4_counter_comparison.csv; evidence/logs/stage4_extended_comparison.csv; evidence/logs/stage4_coverage.txt |
| 5 | Real captures with success, rejection and routing evidence | done | evidence/captures/stage5/MANIFEST.csv; evidence/captures/stage5/20261123T040252Z/verification.csv; evidence/routing/stage5/20261123T040252Z.txt |
| 6 | Valid independent runs at baseline, 2% and 5% | done | results/per_run.csv; evidence/experiments/stage6-fast/block-1.txt; evidence/experiments/stage6-fast/block-2.txt; evidence/experiments/stage6-fast/block-3.txt |
| 6 | Raw requests, case outcomes, commands, qdisc counters and traces | done | results/per_run.csv; evidence/experiments/stage6-fast/final_manifest_verification.txt |
| 6 | Per-run and condition statistics; observed loss separately | done | results/per_run.csv; results/summary.csv; results/stage6_tables.md; docs/facts_sheet.md |
| 6 | Independent calculation, cleanup and test results | done | evidence/experiments/stage6-fast/final_independent_comparison.txt; evidence/experiments/stage6-fast/final_cleanup.txt; evidence/experiments/stage6-fast/final_pytest.txt |
| 7 | README, diagram, evidence draft, outline, experiment table and demo | done | README.md; docs/diagrams/topology.svg; docs/diagrams/topology.png; docs/report_evidence_sections.md; docs/report_outline.md; results/stage6_tables.md; docs/demo_script.md |
| 7 | Claims and submission-package inventory | done | docs/claims_check.md; docs/repo_hygiene.md |
| 5 | Annotated P-01, P-03 and P-09 screenshots | needs student action | docs/packet_evidence.md; docs/report_outline.md |
| 5 | Wireshark profile GUI import and column test | needs student action | evidence/captures/stage5/wireshark_profile/; docs/stage5_status.md |
| 7 | Instructor confirmation of team size and contributions | needs student action | ROADMAP.md; docs/ai_use_log.md |
| 7 | Completed AI-use disclosure | needs student action | docs/ai_use_disclosure.md |
| 7 | Student-written 6–10 page report and export validation | needs student action | docs/report_outline.md; docs/report_evidence_sections.md |
| 7 | Live demo rehearsal and fallback check | needs student action | docs/demo_script.md |

## Discrepancies

- ROADMAP.md retains early Docker-access and no-successful-evidence statements. Later execution is recorded in evidence/routing/topology-20261121T214546Z-719653384.txt and evidence/experiments/stage6-fast/final_manifest_verification.txt.
- Team-size instructions conflict in ROADMAP.md. The three-person response in docs/ai_use_log.md still needs instructor confirmation.
- Stage 5 P2 is sg-r11 on R1. Stage 6 P2 is sg-r20 on R2. Sources: evidence/captures/stage5/MANIFEST.csv, evidence/experiments/stage6-fast/run-04-baseline/P2.txt.
- The earlier P-03 P4 contains teardown packets, while the final P-03 P4 is empty. The final P-08 P4 also contains teardown traffic. Use the run ID with any claim. Sources: docs/stage5_status.md, evidence/captures/stage5/MANIFEST.csv.
- An earlier Stage 5 runner overwrote gateway.log and backend.log before archiving. Use the preserved Stage 3 case CSV and run log for that run. Source: docs/stage5_status.md.
- The saved Stage 6 environment lacked ethtool. The current Dockerfile installs it. Fresh-image behavior was not tested. Sources: Dockerfile, evidence/experiments/stage6_capability_probe.txt, evidence/experiments/stage6-fast/run-04-baseline/config.json.
- An intermediate Stage 4 outage comparison used screening status; the final comparison uses completed events. Sources: docs/stage4_status.md, evidence/logs/stage4_extended_comparison.csv.
- Final Stage 6 pytest reports no coverage. Coverage figures apply to the historical checkpoints. Sources: evidence/logs/stage4_coverage.txt, evidence/experiments/stage6-fast/final_pytest.txt.
- Stage 3b records gaps in historical evidence command descriptions and optional performance close-out. Source: docs/stage3b_status.md.
- Root .gitignore is absent; see docs/repo_hygiene.md for proposed patterns.
- No numerical difference was found in the Stage 6 recomputation at published precision. Sources: docs/facts_sheet.md, results/stage6_tables.md.
- Annotated screenshots, graphical profile verification, student-authored report and rehearsal evidence remain open. See the student-action rows.


The local product console is additional Codex-generated demonstration tooling. See console_status.md for its verification status.

The console animations support the explanation. Each is labelled Replay of recorded capture or Illustration. The linked capture summaries and measurements are the supporting evidence.

The feature demo positions are schematic. The recorded decision, client receipt, backend entry, timing and monitor values come from the correlated exchange. The token-bucket prediction is identified as a model and compared with the observed request index.
