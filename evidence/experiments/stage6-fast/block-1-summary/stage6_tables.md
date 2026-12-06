UTC Mon Nov 23 18:46:54 UTC 2026

Command `python scripts/stage6_report.py evidence/experiments/stage6-fast evidence/experiments/stage6-fast/block-1-summary`

Each metric cell shows mean / sample SD / min–max across valid runs. A dash indicates that the statistic is unavailable.

| Condition | Configured loss | Valid runs | Success (%) | Goodput (B/s) | Mean latency (ms) | Median (ms) | p95 (ms) | p99 (ms) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0% | 1 | 100.000 / — / 100.000–100.000 | 33561.530 / — / 33561.530–33561.530 | 65.024 / — / 65.024–65.024 | 73.620 / — / 73.620–73.620 | 83.077 / — / 83.077–83.077 | 92.676 / — / 92.676–92.676 |
| loss2 | 2% | 1 | 100.000 / — / 100.000–100.000 | 33446.473 / — / 33446.473–33446.473 | 67.953 / — / 67.953–67.953 | 72.605 / — / 72.605–72.605 | 86.604 / — / 86.604–86.604 | 289.783 / — / 289.783–289.783 |
| loss5 | 5% | 1 | 100.000 / — / 100.000–100.000 | 33443.072 / — / 33443.072–33443.072 | 74.466 / — / 74.466–74.466 | 74.105 / — / 74.105–74.105 | 92.628 / — / 92.628–92.628 | 275.228 / — / 275.228–275.228 |

| Condition | Configured loss | Valid runs | Qdisc loss (%) | P1/P2 loss (%) | P1 retransmission fraction (%) |
| --- | --- | --- | --- | --- | --- |
| baseline | 0% | 1 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 |
| loss2 | 2% | 1 | 1.070 / — / 1.070–1.070 | 1.544 / — / 1.544–1.544 | 0.398 / — / 0.398–0.398 |
| loss5 | 5% | 1 | 3.631 / — / 3.631–3.631 | 5.161 / — / 5.161–5.161 | 2.913 / — / 2.913–2.913 |

| Condition | Configured loss | Valid runs | Client retransmits | Gateway retransmits | Client TCP timeouts | Gateway TCP timeouts | P1 data retransmits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0% | 1 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 |
| loss2 | 2% | 1 | 4.000 / — / 4.000–4.000 | 2.000 / — / 2.000–2.000 | 0.000 / — / 0.000–0.000 | 0.000 / — / 0.000–0.000 | 2.000 / — / 2.000–2.000 |
| loss5 | 5% | 1 | 31.000 / — / 31.000–31.000 | 6.000 / — / 6.000–6.000 | 2.000 / — / 2.000–2.000 | 1.000 / — / 1.000–1.000 | 15.000 / — / 15.000–15.000 |

### Predefined security cases

Each entry gives the run, classification, client HTTP status or transport outcome, gateway final HTTP status and upstream result, and backend reach. A missing final outcome means no matching event was recorded.

| Case | Expected | baseline | loss2 | loss5 |
| --- | --- | --- | --- | --- |
| SC-01 | 200 allowed; backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True |
| SC-02 | 401 missing_token; backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False |
| SC-03 | 401 expired_token; backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False |
| SC-04 | 401 bad_signature; backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False |
| SC-05 | 401 bad_algorithm; backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False |
| SC-06 | 401 bad_claims; backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False |
| SC-07 | 403 insufficient_scope; backend False | run-04-baseline: as expected; client 403; gateway 403 not_forwarded; backend False | run-05-loss2: as expected; client 403; gateway 403 not_forwarded; backend False | run-06-loss5: as expected; client 403; gateway 403 not_forwarded; backend False |
| SC-08 | 400 bad_path; backend False | run-04-baseline: as expected; client 400; gateway 400 not_forwarded; backend False | run-05-loss2: as expected; client 400; gateway 400 not_forwarded; backend False | run-06-loss5: as expected; client 400; gateway 400 not_forwarded; backend False |
| SC-09 | 415 bad_content_type; backend False | run-04-baseline: as expected; client 415; gateway 415 not_forwarded; backend False | run-05-loss2: as expected; client 415; gateway 415 not_forwarded; backend False | run-06-loss5: as expected; client 415; gateway 415 not_forwarded; backend False |
| SC-10 | 413 body_too_large; backend False | run-04-baseline: as expected; client 413; gateway 413 not_forwarded; backend False | run-05-loss2: as expected; client 413; gateway 413 not_forwarded; backend False | run-06-loss5: as expected; client 413; gateway 413 not_forwarded; backend False |
| SC-11 | 429 rate_limited; backend False | run-04-baseline: as expected; client 429; gateway 429 not_forwarded; backend False | run-05-loss2: as expected; client 429; gateway 429 not_forwarded; backend False | run-06-loss5: as expected; client 429; gateway 429 not_forwarded; backend False |
| SC-12 | 403 banned; backend False | run-04-baseline: as expected; client 403; gateway 403 not_forwarded; backend False | run-05-loss2: as expected; client 403; gateway 403 not_forwarded; backend False | run-06-loss5: as expected; client 403; gateway 403 not_forwarded; backend False |
| SC-13 | 200 allowed; backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True |
| SC-14 | 200 allowed; backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True |
| SC-15 | 200 allowed; backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True |
