# SentinelGate facts sheet

## Interfaces, routes and forwarding

| Namespace | IPv4 addresses | Static or default routes | IPv4 forwarding | Evidence |
| --- | --- | --- | --- | --- |
| sg-client | sg-c0 10.10.1.10/24, 10.10.1.11/24, 10.10.1.12/24, 10.10.1.13/24, 10.10.1.14/24, 10.10.1.15/24, 10.10.1.16/24, 10.10.1.17/24, 10.10.1.18/24, 10.10.1.19/24, 10.10.1.20/24, 10.10.1.21/24, 10.10.1.22/24, 10.10.1.23/24, 10.10.1.24/24, 10.10.1.25/24, 10.10.1.250/24 | default via 10.10.1.1 dev sg-c0 | 0 | evidence/routing/stage5/20261123T040252Z.txt |
| sg-r1 | sg-r10 10.10.1.1/24; sg-r11 10.10.2.1/24 | 10.10.3.0/24 via 10.10.2.2 dev sg-r11 | 1 | evidence/routing/stage5/20261123T040252Z.txt |
| sg-r2 | sg-r20 10.10.2.2/24; sg-r21 10.10.3.1/24 | 10.10.1.0/24 via 10.10.2.1 dev sg-r20 | 1 | evidence/routing/stage5/20261123T040252Z.txt |
| sg-gateway | sg-g0 10.10.3.10/24; sg-g1 10.10.4.1/24 | 10.10.1.0/24 via 10.10.3.1 dev sg-g0 | 0 | evidence/routing/stage5/20261123T040252Z.txt |
| sg-backend | sg-b0 10.10.4.10/24 | default via 10.10.4.1 dev sg-b0 | 0 | evidence/routing/stage5/20261123T040252Z.txt |

| Fact | Value | Evidence |
| --- | --- | --- |
| Traceroute to gateway | 10.10.1.1 → 10.10.2.2 → 10.10.3.10 | evidence/routing/stage5/20261123T040252Z.txt |
| Gateway / backend listen ports | 8000 / 9000 | scripts/stage2_up.sh; evidence/logs/stage2_integration.txt |


## Security defaults

| Setting | Default | Environment override | Evidence |
| --- | --- | --- | --- |
| bucket_capacity | 20.0 | SG_BUCKET_CAPACITY | gateway/security_config.py; docs/thresholds.md |
| bucket_refill_per_second | 10.0 | SG_BUCKET_REFILL_PER_SECOND | gateway/security_config.py; docs/thresholds.md |
| elevated_factor | 0.5 | SG_ELEVATED_FACTOR | gateway/security_config.py; docs/thresholds.md |
| elevated_threshold | 40.0 | SG_ELEVATED_THRESHOLD | gateway/security_config.py; docs/thresholds.md |
| ban_threshold | 70.0 | SG_BAN_THRESHOLD | gateway/security_config.py; docs/thresholds.md |
| score_max | 100.0 | SG_SCORE_MAX | gateway/security_config.py; docs/thresholds.md |
| decay_per_second | 0.5 | SG_DECAY_PER_SECOND | gateway/security_config.py; docs/thresholds.md |
| ban_base_seconds | 30.0 | SG_BAN_BASE_SECONDS | gateway/security_config.py; docs/thresholds.md |
| ban_max_seconds | 240.0 | SG_BAN_MAX_SECONDS | gateway/security_config.py; docs/thresholds.md |
| offence_memory_seconds | 600.0 | SG_OFFENCE_MEMORY_SECONDS | gateway/security_config.py; docs/thresholds.md |
| probation_score | 30.0 | SG_PROBATION_SCORE | gateway/security_config.py; docs/thresholds.md |
| max_ips | 10000 | SG_MAX_IPS | gateway/security_config.py; docs/thresholds.md |
| idle_seconds | 900.0 | SG_IDLE_SECONDS | gateway/security_config.py; docs/thresholds.md |
| max_token_bytes | 4096 | SG_MAX_TOKEN_BYTES | gateway/security_config.py; docs/thresholds.md |
| max_claim_bytes | 256 | SG_MAX_CLAIM_BYTES | gateway/security_config.py; docs/thresholds.md |
| max_path_bytes | 256 | SG_MAX_PATH_BYTES | gateway/security_config.py; docs/thresholds.md |
| max_query_bytes | 512 | SG_MAX_QUERY_BYTES | gateway/security_config.py; docs/thresholds.md |
| max_query_params | 20 | SG_MAX_QUERY_PARAMS | gateway/security_config.py; docs/thresholds.md |
| max_headers | 50 | SG_MAX_HEADERS | gateway/security_config.py; docs/thresholds.md |
| max_header_value_bytes | 2048 | SG_MAX_HEADER_VALUE_BYTES | gateway/security_config.py; docs/thresholds.md |
| max_body_bytes | 65536 | SG_MAX_BODY_BYTES | gateway/security_config.py; docs/thresholds.md |
| max_path_pattern_chars | 200 | SG_MAX_PATH_PATTERN_CHARS | gateway/security_config.py; docs/thresholds.md |
| jwt_leeway_seconds | 5.0 | SG_JWT_LEEWAY_SECONDS | gateway/security_config.py; docs/thresholds.md |
| issuer | sentinelgate-lab | SG_ISSUER | gateway/security_config.py; docs/thresholds.md |
| audience | sentinelgate-api | SG_AUDIENCE | gateway/security_config.py; docs/thresholds.md |
| points_rate_limited | 5.0 | SG_POINTS_RATE_LIMITED | gateway/security_config.py; docs/thresholds.md |
| points_missing_token | 5.0 | SG_POINTS_MISSING_TOKEN | gateway/security_config.py; docs/thresholds.md |
| points_malformed_token | 10.0 | SG_POINTS_MALFORMED_TOKEN | gateway/security_config.py; docs/thresholds.md |
| points_expired_token | 5.0 | SG_POINTS_EXPIRED_TOKEN | gateway/security_config.py; docs/thresholds.md |
| points_bad_claims | 10.0 | SG_POINTS_BAD_CLAIMS | gateway/security_config.py; docs/thresholds.md |
| points_insufficient_scope | 5.0 | SG_POINTS_INSUFFICIENT_SCOPE | gateway/security_config.py; docs/thresholds.md |
| points_bad_request | 10.0 | SG_POINTS_BAD_REQUEST | gateway/security_config.py; docs/thresholds.md |
| points_bad_method | 10.0 | SG_POINTS_BAD_METHOD | gateway/security_config.py; docs/thresholds.md |
| points_bad_path | 10.0 | SG_POINTS_BAD_PATH | gateway/security_config.py; docs/thresholds.md |
| points_bad_content_type | 10.0 | SG_POINTS_BAD_CONTENT_TYPE | gateway/security_config.py; docs/thresholds.md |
| points_body_too_large | 10.0 | SG_POINTS_BODY_TOO_LARGE | gateway/security_config.py; docs/thresholds.md |
| points_suspicious_pattern | 15.0 | SG_POINTS_SUSPICIOUS_PATTERN | gateway/security_config.py; docs/thresholds.md |
| points_bad_signature | 20.0 | SG_POINTS_BAD_SIGNATURE | gateway/security_config.py; docs/thresholds.md |
| points_bad_algorithm | 40.0 | SG_POINTS_BAD_ALGORITHM | gateway/security_config.py; docs/thresholds.md |


## Stage 3 case results

| Case | Expected HTTP / reason / backend | Observed HTTP / reason / backend | Source peer | Pass | Evidence |
| --- | --- | --- | --- | --- | --- |
| SC-01 | 200 / allowed / True | 200 / allowed / True | 10.10.1.11 | True | evidence/logs/stage3_cases.csv |
| SC-02 | 401 / missing_token / False | 401 / missing_token / False | 10.10.1.12 | True | evidence/logs/stage3_cases.csv |
| SC-03 | 401 / expired_token / False | 401 / expired_token / False | 10.10.1.13 | True | evidence/logs/stage3_cases.csv |
| SC-04 | 401 / bad_signature / False | 401 / bad_signature / False | 10.10.1.14 | True | evidence/logs/stage3_cases.csv |
| SC-05 | 401 / bad_algorithm / False | 401 / bad_algorithm / False | 10.10.1.15 | True | evidence/logs/stage3_cases.csv |
| SC-06 | 401 / bad_claims / False | 401 / bad_claims / False | 10.10.1.16 | True | evidence/logs/stage3_cases.csv |
| SC-07 | 403 / insufficient_scope / False | 403 / insufficient_scope / False | 10.10.1.17 | True | evidence/logs/stage3_cases.csv |
| SC-08 | 400 / bad_path / False | 400 / bad_path / False | 10.10.1.18 | True | evidence/logs/stage3_cases.csv |
| SC-09 | 415 / bad_content_type / False | 415 / bad_content_type / False | 10.10.1.19 | True | evidence/logs/stage3_cases.csv |
| SC-10 | 413 / body_too_large / False | 413 / body_too_large / False | 10.10.1.20 | True | evidence/logs/stage3_cases.csv |
| SC-11 | 429 / rate_limited / False | 429 / rate_limited / False | 10.10.1.21 | True | evidence/logs/stage3_cases.csv |
| SC-12 | 403 / banned / False | 403 / banned / False | 10.10.1.22 | True | evidence/logs/stage3_cases.csv |
| SC-13 | 200 / allowed / True | 200 / allowed / True | 10.10.1.23 | True | evidence/logs/stage3_cases.csv |
| SC-14 | 200 / allowed / True | 200 / allowed / True | 10.10.1.24 | True | evidence/logs/stage3_cases.csv |
| SC-15 | 200 / allowed / True | 200 / allowed / True | 10.10.1.25 | True | evidence/logs/stage3_cases.csv |


## Stage 4 counter comparisons

| Counter | Expected | Observed | Log-derived | Evidence |
| --- | --- | --- | --- | --- |
| total_requests | 42 | 42 | 42 | evidence/logs/stage4_counter_comparison.csv |
| api_requests | 41 | 41 | 41 | evidence/logs/stage4_counter_comparison.csv |
| monitor_requests | 0 | 0 | 0 | evidence/logs/stage4_counter_comparison.csv |
| allowed | 31 | 31 | 31 | evidence/logs/stage4_counter_comparison.csv |
| rejected | 11 | 11 | 11 | evidence/logs/stage4_counter_comparison.csv |
| rate_limited | 5 | 5 | 5 | evidence/logs/stage4_counter_comparison.csv |
| reason:allowed | 31 | 31 | 31 | evidence/logs/stage4_counter_comparison.csv |
| reason:missing_token | 3 | 3 | 3 | evidence/logs/stage4_counter_comparison.csv |
| reason:bad_signature | 2 | 2 | 2 | evidence/logs/stage4_counter_comparison.csv |
| reason:bad_path | 1 | 1 | 1 | evidence/logs/stage4_counter_comparison.csv |
| reason:rate_limited | 5 | 5 | 5 | evidence/logs/stage4_counter_comparison.csv |
| status:200 | 31 | 31 | 31 | evidence/logs/stage4_counter_comparison.csv |
| status:401 | 5 | 5 | 5 | evidence/logs/stage4_counter_comparison.csv |
| status:400 | 1 | 1 | 1 | evidence/logs/stage4_counter_comparison.csv |
| status:429 | 5 | 5 | 5 | evidence/logs/stage4_counter_comparison.csv |

| Counter | Expected | Observed | Log-derived | Evidence |
| --- | --- | --- | --- | --- |
| bans_issued | 1 | 1 | 1 | evidence/logs/stage4_extended_comparison.csv |
| ban_expiries | 1 | 1 | 1 | evidence/logs/stage4_extended_comparison.csv |
| upstream_errors | 1 | 1 | 1 | evidence/logs/stage4_extended_comparison.csv |
| latency_count | 8 | 8 | 8 | evidence/logs/stage4_extended_comparison.csv |
| latency_interval_sum | 8 | 8 | 8 | evidence/logs/stage4_extended_comparison.csv |
| api_latency_count | 7 | 7 | 7 | evidence/logs/stage4_extended_comparison.csv |
| api_latency_interval_sum | 7 | 7 | 7 | evidence/logs/stage4_extended_comparison.csv |
| final_status_200 | 2 | 2 | 2 | evidence/logs/stage4_extended_comparison.csv |
| final_status_401 | 3 | 3 | 3 | evidence/logs/stage4_extended_comparison.csv |
| final_status_403 | 2 | 2 | 2 | evidence/logs/stage4_extended_comparison.csv |
| final_status_502 | 1 | 1 | 1 | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_10 |  | 6 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_25 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_50 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_100 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_250 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_500 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_1000 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_2500 |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| latency_bucket_le_+Inf |  | 8 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_10 |  | 5 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_25 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_50 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_100 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_250 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_500 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_1000 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_2500 |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |
| api_latency_bucket_le_+Inf |  | 7 |  | evidence/logs/stage4_extended_comparison.csv |



## Saved tests and coverage

| Checkpoint | Passed | Reported overall coverage | Evidence |
| --- | --- | --- | --- |
| stage2_pytest.txt | 104 | Not reported | evidence/logs/stage2_pytest.txt |
| stage3b_phase1_pytest.txt | 68 | Not reported | evidence/logs/stage3b_phase1_pytest.txt |
| stage3_coverage.txt | 104 | 98% | evidence/logs/stage3_coverage.txt |
| stage4_coverage.txt | 126 | 98% | evidence/logs/stage4_coverage.txt |
| pytest.txt | 126 | Not reported | evidence/captures/stage5/20261123T040252Z/pytest.txt |
| final_pytest.txt | 136 | Not reported | evidence/experiments/stage6-fast/final_pytest.txt |

| Stage 4 module | Reported coverage | Evidence |
| --- | --- | --- |
| backend/app.py | 91% | evidence/logs/stage4_coverage.txt |
| gateway/app.py | 92% | evidence/logs/stage4_coverage.txt |
| gateway/observability.py | 100% | evidence/logs/stage4_coverage.txt |
| gateway/risk_state.py | 99% | evidence/logs/stage4_coverage.txt |
| gateway/security.py | 99% | evidence/logs/stage4_coverage.txt |
| gateway/security_adapter.py | 100% | evidence/logs/stage4_coverage.txt |
| gateway/security_config.py | 100% | evidence/logs/stage4_coverage.txt |


## Routing and packet proof

| P-01 point | HTTP frame | TTL | Source | Destination | Request ID | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| P1 | 4 | 64 | 10.10.1.11:36792 | 10.10.3.10:8000 | sg-p-01-4372485690c1 | evidence/captures/stage5/20261123T040252Z/P-01/P1_summary.csv |
| P2 | 4 | 63 | 10.10.1.11:36792 | 10.10.3.10:8000 | sg-p-01-4372485690c1 | evidence/captures/stage5/20261123T040252Z/P-01/P2_summary.csv |
| P3 | 4 | 62 | 10.10.1.11:36792 | 10.10.3.10:8000 | sg-p-01-4372485690c1 | evidence/captures/stage5/20261123T040252Z/P-01/P3_summary.csv |
| P4 | 4 | 64 | 10.10.4.1:60281 | 10.10.4.10:9000 | sg-p-01-4372485690c1 | evidence/captures/stage5/20261123T040252Z/P-01/P4_summary.csv |

| P-09 frame | Outer ICMP source | Type | Code | Evidence |
| --- | --- | --- | --- | --- |
| 2 | 10.10.1.1 | 3 | 0 | evidence/captures/stage5/20261123T040252Z/P-09/P1_summary.csv |
| 4 | 10.10.1.1 | 3 | 0 | evidence/captures/stage5/20261123T040252Z/P-09/P1_summary.csv |

| Fact | Value | Evidence |
| --- | --- | --- |
| P-03 P4 TCP/ICMP-filtered frames | 0 | evidence/captures/stage5/MANIFEST.csv |
| P-09 downstream capture packet counts | P2=0, P3=0, P4=0 | evidence/captures/stage5/MANIFEST.csv |


## Stage 6 recomputation

Each cell gives mean / sample SD / min–max across valid runs. Workload metrics come from the raw request rows. Capture-based counts come from the saved observation CSV, whose generating commands are in each run directory. Qdisc counts were cross-checked against the saved counter logs.

| Configured loss | Valid runs | Metric | Mean / SD / min–max | Evidence |
| --- | --- | --- | --- | --- |
| 0% | 3 | Success (%) | 100.000 / 0.000 / 100.000–100.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-08-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-12-baseline/raw_requests.csv |
| 0% | 3 | Goodput (B/s) | 33580.452 / 17.982 / 33561.530–33597.316 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-08-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-12-baseline/raw_requests.csv |
| 0% | 3 | Mean latency (ms) | 68.315 / 2.895 / 65.024–70.467 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-08-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-12-baseline/raw_requests.csv |
| 0% | 3 | Median latency (ms) | 73.996 / 1.246 / 72.983–75.387 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-08-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-12-baseline/raw_requests.csv |
| 0% | 3 | p95 (ms) | 83.221 / 2.904 / 80.392–86.194 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-08-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-12-baseline/raw_requests.csv |
| 0% | 3 | p99 (ms) | 90.149 / 3.520 / 86.129–92.676 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-08-baseline/raw_requests.csv, evidence/experiments/stage6-fast/run-12-baseline/raw_requests.csv |
| 0% | 3 | Qdisc loss (%) | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | P1/P2 loss (%) | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | P1 TCP data retransmits (%) | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | Client retransmissions | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | Gateway retransmissions | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | Client TCP timeouts | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | Gateway TCP timeouts | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 0% | 3 | P1 data retransmissions | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-04-baseline/observations.csv, evidence/experiments/stage6-fast/run-08-baseline/observations.csv, evidence/experiments/stage6-fast/run-12-baseline/observations.csv |
| 2% | 3 | Success (%) | 100.000 / 0.000 / 100.000–100.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-09-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-11-loss2/raw_requests.csv |
| 2% | 3 | Goodput (B/s) | 32352.429 / 1110.966 / 31225.281–33446.473 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-09-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-11-loss2/raw_requests.csv |
| 2% | 3 | Mean latency (ms) | 82.225 / 14.052 / 67.953–96.045 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-09-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-11-loss2/raw_requests.csv |
| 2% | 3 | Median latency (ms) | 73.743 / 1.988 / 72.585–76.039 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-09-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-11-loss2/raw_requests.csv |
| 2% | 3 | p95 (ms) | 90.917 / 8.567 / 85.365–100.783 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-09-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-11-loss2/raw_requests.csv |
| 2% | 3 | p99 (ms) | 559.861 / 469.129 / 288.236–1101.564 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-09-loss2/raw_requests.csv, evidence/experiments/stage6-fast/run-11-loss2/raw_requests.csv |
| 2% | 3 | Qdisc loss (%) | 1.222 / 0.150 / 1.070–1.371 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | P1/P2 loss (%) | 1.755 / 0.209 / 1.544–1.961 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | P1 TCP data retransmits (%) | 1.180 / 0.892 / 0.398–2.153 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | Client retransmissions | 11.667 / 9.292 / 4.000–22.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | Gateway retransmissions | 2.000 / 0.000 / 2.000–2.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | Client TCP timeouts | 1.000 / 1.000 / 0.000–2.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | Gateway TCP timeouts | 0.000 / 0.000 / 0.000–0.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 2% | 3 | P1 data retransmissions | 6.000 / 4.583 / 2.000–11.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-05-loss2/observations.csv, evidence/experiments/stage6-fast/run-09-loss2/observations.csv, evidence/experiments/stage6-fast/run-11-loss2/observations.csv |
| 5% | 3 | Success (%) | 100.000 / 0.000 / 100.000–100.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-07-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-10-loss5/raw_requests.csv |
| 5% | 3 | Goodput (B/s) | 31089.401 / 2395.651 / 28653.869–33443.072 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-07-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-10-loss5/raw_requests.csv |
| 5% | 3 | Mean latency (ms) | 100.181 / 24.719 / 74.466–123.765 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-07-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-10-loss5/raw_requests.csv |
| 5% | 3 | Median latency (ms) | 74.666 / 1.198 / 73.851–76.042 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-07-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-10-loss5/raw_requests.csv |
| 5% | 3 | p95 (ms) | 233.960 / 124.262 / 92.628–326.072 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-07-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-10-loss5/raw_requests.csv |
| 5% | 3 | p99 (ms) | 825.711 / 476.741 / 275.228–1103.941 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-07-loss5/raw_requests.csv, evidence/experiments/stage6-fast/run-10-loss5/raw_requests.csv |
| 5% | 3 | Qdisc loss (%) | 3.109 / 0.456 / 2.792–3.631 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | P1/P2 loss (%) | 4.431 / 0.639 / 3.974–5.161 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | P1 TCP data retransmits (%) | 2.595 / 0.550 / 1.961–2.913 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | Client retransmissions | 27.000 / 4.000 / 23.000–31.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | Gateway retransmissions | 5.667 / 3.512 / 2.000–9.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | Client TCP timeouts | 3.000 / 1.732 / 2.000–5.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | Gateway TCP timeouts | 0.667 / 0.577 / 0.000–1.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |
| 5% | 3 | P1 data retransmissions | 13.333 / 2.887 / 10.000–15.000 | results/per_run.csv; evidence/experiments/stage6-fast/run-06-loss5/observations.csv, evidence/experiments/stage6-fast/run-07-loss5/observations.csv, evidence/experiments/stage6-fast/run-10-loss5/observations.csv |

Recomputed per-run metrics agree with results/per_run.csv, and displayed statistics agree with results/stage6_tables.md to the published precision.

## Stage 6 security-case matrix

| Case | Condition | Expected | Client and server results by run | Evidence |
| --- | --- | --- | --- | --- |
| SC-01 | baseline | 200 allowed, backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-08-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-12-baseline: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-01 | loss2 | 200 allowed, backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-09-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-11-loss2: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-01 | loss5 | 200 allowed, backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-07-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-10-loss5: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-02 | baseline | 401 missing_token, backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-08-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-12-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-02 | loss2 | 401 missing_token, backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-09-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-11-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-02 | loss5 | 401 missing_token, backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-07-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-10-loss5: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-03 | baseline | 401 expired_token, backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-08-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-12-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-03 | loss2 | 401 expired_token, backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-09-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-11-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-03 | loss5 | 401 expired_token, backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-07-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-10-loss5: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-04 | baseline | 401 bad_signature, backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-08-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-12-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-04 | loss2 | 401 bad_signature, backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-09-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-11-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-04 | loss5 | 401 bad_signature, backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-07-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-10-loss5: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-05 | baseline | 401 bad_algorithm, backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-08-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-12-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-05 | loss2 | 401 bad_algorithm, backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-09-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-11-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-05 | loss5 | 401 bad_algorithm, backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-07-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-10-loss5: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-06 | baseline | 401 bad_claims, backend False | run-04-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-08-baseline: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-12-baseline: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-06 | loss2 | 401 bad_claims, backend False | run-05-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-09-loss2: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-11-loss2: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-06 | loss5 | 401 bad_claims, backend False | run-06-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-07-loss5: as expected; client 401; gateway 401 not_forwarded; backend False<br>run-10-loss5: as expected; client 401; gateway 401 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-07 | baseline | 403 insufficient_scope, backend False | run-04-baseline: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-08-baseline: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-12-baseline: as expected; client 403; gateway 403 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-07 | loss2 | 403 insufficient_scope, backend False | run-05-loss2: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-09-loss2: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-11-loss2: as expected; client 403; gateway 403 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-07 | loss5 | 403 insufficient_scope, backend False | run-06-loss5: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-07-loss5: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-10-loss5: as expected; client 403; gateway 403 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-08 | baseline | 400 bad_path, backend False | run-04-baseline: as expected; client 400; gateway 400 not_forwarded; backend False<br>run-08-baseline: as expected; client 400; gateway 400 not_forwarded; backend False<br>run-12-baseline: as expected; client 400; gateway 400 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-08 | loss2 | 400 bad_path, backend False | run-05-loss2: as expected; client 400; gateway 400 not_forwarded; backend False<br>run-09-loss2: as expected; client 400; gateway 400 not_forwarded; backend False<br>run-11-loss2: as expected; client 400; gateway 400 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-08 | loss5 | 400 bad_path, backend False | run-06-loss5: as expected; client 400; gateway 400 not_forwarded; backend False<br>run-07-loss5: as expected; client 400; gateway 400 not_forwarded; backend False<br>run-10-loss5: as expected; client 400; gateway 400 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-09 | baseline | 415 bad_content_type, backend False | run-04-baseline: as expected; client 415; gateway 415 not_forwarded; backend False<br>run-08-baseline: as expected; client 415; gateway 415 not_forwarded; backend False<br>run-12-baseline: as expected; client 415; gateway 415 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-09 | loss2 | 415 bad_content_type, backend False | run-05-loss2: as expected; client 415; gateway 415 not_forwarded; backend False<br>run-09-loss2: as expected; client 415; gateway 415 not_forwarded; backend False<br>run-11-loss2: as expected; client 415; gateway 415 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-09 | loss5 | 415 bad_content_type, backend False | run-06-loss5: as expected; client 415; gateway 415 not_forwarded; backend False<br>run-07-loss5: as expected; client 415; gateway 415 not_forwarded; backend False<br>run-10-loss5: as expected; client 415; gateway 415 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-10 | baseline | 413 body_too_large, backend False | run-04-baseline: as expected; client 413; gateway 413 not_forwarded; backend False<br>run-08-baseline: as expected; client 413; gateway 413 not_forwarded; backend False<br>run-12-baseline: as expected; client 413; gateway 413 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-10 | loss2 | 413 body_too_large, backend False | run-05-loss2: as expected; client 413; gateway 413 not_forwarded; backend False<br>run-09-loss2: as expected; client 413; gateway 413 not_forwarded; backend False<br>run-11-loss2: as expected; client 413; gateway 413 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-10 | loss5 | 413 body_too_large, backend False | run-06-loss5: as expected; client 413; gateway 413 not_forwarded; backend False<br>run-07-loss5: as expected; client 413; gateway 413 not_forwarded; backend False<br>run-10-loss5: as expected; client 413; gateway 413 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-11 | baseline | 429 rate_limited, backend False | run-04-baseline: as expected; client 429; gateway 429 not_forwarded; backend False<br>run-08-baseline: as expected; client 429; gateway 429 not_forwarded; backend False<br>run-12-baseline: as expected; client 429; gateway 429 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-11 | loss2 | 429 rate_limited, backend False | run-05-loss2: as expected; client 429; gateway 429 not_forwarded; backend False<br>run-09-loss2: as expected; client 429; gateway 429 not_forwarded; backend False<br>run-11-loss2: as expected; client 429; gateway 429 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-11 | loss5 | 429 rate_limited, backend False | run-06-loss5: as expected; client 429; gateway 429 not_forwarded; backend False<br>run-07-loss5: as expected; client 429; gateway 429 not_forwarded; backend False<br>run-10-loss5: as expected; client 429; gateway 429 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-12 | baseline | 403 banned, backend False | run-04-baseline: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-08-baseline: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-12-baseline: as expected; client 403; gateway 403 not_forwarded; backend False | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-12 | loss2 | 403 banned, backend False | run-05-loss2: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-09-loss2: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-11-loss2: as expected; client 403; gateway 403 not_forwarded; backend False | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-12 | loss5 | 403 banned, backend False | run-06-loss5: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-07-loss5: as expected; client 403; gateway 403 not_forwarded; backend False<br>run-10-loss5: as expected; client 403; gateway 403 not_forwarded; backend False | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-13 | baseline | 200 allowed, backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-08-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-12-baseline: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-13 | loss2 | 200 allowed, backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-09-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-11-loss2: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-13 | loss5 | 200 allowed, backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-07-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-10-loss5: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-14 | baseline | 200 allowed, backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-08-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-12-baseline: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-14 | loss2 | 200 allowed, backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-09-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-11-loss2: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-14 | loss5 | 200 allowed, backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-07-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-10-loss5: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |
| SC-15 | baseline | 200 allowed, backend True | run-04-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-08-baseline: as expected; client 200; gateway 200 ok; backend True<br>run-12-baseline: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-04-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-08-baseline/security_cases.csv<br>evidence/experiments/stage6-fast/run-12-baseline/security_cases.csv |
| SC-15 | loss2 | 200 allowed, backend True | run-05-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-09-loss2: as expected; client 200; gateway 200 ok; backend True<br>run-11-loss2: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-05-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-09-loss2/security_cases.csv<br>evidence/experiments/stage6-fast/run-11-loss2/security_cases.csv |
| SC-15 | loss5 | 200 allowed, backend True | run-06-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-07-loss5: as expected; client 200; gateway 200 ok; backend True<br>run-10-loss5: as expected; client 200; gateway 200 ok; backend True | evidence/experiments/stage6-fast/run-06-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-07-loss5/security_cases.csv<br>evidence/experiments/stage6-fast/run-10-loss5/security_cases.csv |

All recomputed classifications and displayed case entries agree with the saved case CSVs and published matrix.

## Claims to avoid

- Treat goodput as an application result under the configured 250 ms pacing, with successful response bytes divided by elapsed workload time. A link-capacity or throughput claim would require another workload. Sources: scripts/stage6_workload.py, scripts/stage6_metrics.py.
- A 100% workload success rate coexists with changed latency, retransmissions and goodput. Sources: results/per_run.csv, raw runs listed above.
- Keep qdisc, P1/P2 packet-count and TCP retransmission estimates side by side. They disagree, and the dataset does not isolate the causes. Sources: the observation CSVs above, scripts/stage6_aggregate.py.
- Report baseline latency as measured. Keep unverified mechanisms out of the report. Sources: baseline raw request CSVs above.
- Use descriptive statistics for the three runs per condition. Sources: results/per_run.csv, evidence/experiments/stage6-fast/final_manifest_verification.txt.
- Describe the gateway as a single-worker lab POC with in-memory state. Sources: gateway/security_config.py, gateway/observability.py, scripts/stage2_up.sh.
- Treat full HTTP captures and archived copies as private because they can contain plaintext disposable tokens. Source: docs/packet_evidence.md.
- Distinguish the shuffle seed from unsupported netem seeding. Sources: evidence/experiments/stage6-fast/block-1.txt, evidence/experiments/stage6-fast/run-04-baseline/config.json.

## Known deviations

- Baselines 01 and 02 were interrupted after the curl JSON write-out timing issue, and a running curl remained at their cleanup snapshots. Baseline 03 recorded traffic before the zero-counter verification. Sources: evidence/experiments/stage6-fast/run-01-baseline/cleanup.txt, evidence/experiments/stage6-fast/run-02-baseline/cleanup.txt, evidence/experiments/stage6-fast/run-03-baseline/qdisc_before.txt, docs/stage6_status.md.
- Valid runs used curl's explicit output fields and disabled IPv6 in both routers. Full cases ran once per valid run, three times per condition. Sources: scripts/stage6_workload.py, evidence/experiments/stage6-fast/run-04-baseline/sg-r1-ipv6.txt, evidence/experiments/stage6-fast/run-04-baseline/sg-r2-ipv6.txt, case CSVs above.
- An early Stage 5 runner overwrote the then-current gateway/backend logs before archiving. The final runner archived the files available at the time. P-03 P4 differs by run; the final capture is empty, the earlier November 21 capture contains teardown frames. P-08 P4 in the final run also includes teardown traffic. Source: docs/stage5_status.md, evidence/captures/stage5/MANIFEST.csv.
- Stage 3 status records historical command-description gaps and an optional performance close-out blocked on approvals. Source: docs/stage3b_status.md.
- An intermediate Stage 4 comparison used pre-forward statuses and disagreed with the outage counter. Final comparisons use final-outcome records. Source: docs/stage4_status.md, evidence/logs/stage4_extended_comparison.csv.
- Graphical profile import and annotated packet screenshots remain student work. Source: docs/stage5_status.md.
