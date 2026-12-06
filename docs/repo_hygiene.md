# Repository hygiene and submission package

| Check | Result | Evidence |
| --- | --- | --- |
| Root ignore file | Absent | .gitignore |
| Shell line-ending configuration | *.sh text eol=lf | .gitattributes |
| Shell bytes | 18 checked; 0 with carriage returns  | scripts/*.sh |
| Evidence inventory | 1585 files, 10,141,170 bytes including archives | evidence/ |
| Capture inventory | 249 pcapng files, 4,849,756 bytes, 227 tracked | evidence/ and git ls-files |
| Credential-pattern scan | 240 files with JWT-shaped strings; values suppressed | Selected evidence CSV, log, text, JSON and pcapng files up to 32 MiB |

## Credential-related filenames

A suggestive name alone does not establish that a file contains a credential.

| Path | Bytes | Git tracked | Evidence |
| --- | --- | --- | --- |
| evidence/archive/20261121T204018Z/logs/stage3_secret_scan.txt | 189 | yes | evidence/archive/20261121T204018Z/logs/stage3_secret_scan.txt |
| evidence/experiments/stage6-fast/run-01-baseline/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-01-baseline/secret_scan.txt |
| evidence/experiments/stage6-fast/run-02-baseline/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-02-baseline/secret_scan.txt |
| evidence/experiments/stage6-fast/run-03-baseline/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-03-baseline/secret_scan.txt |
| evidence/experiments/stage6-fast/run-04-baseline/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-04-baseline/secret_scan.txt |
| evidence/experiments/stage6-fast/run-05-loss2/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-05-loss2/secret_scan.txt |
| evidence/experiments/stage6-fast/run-06-loss5/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-06-loss5/secret_scan.txt |
| evidence/experiments/stage6-fast/run-07-loss5/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-07-loss5/secret_scan.txt |
| evidence/experiments/stage6-fast/run-08-baseline/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-08-baseline/secret_scan.txt |
| evidence/experiments/stage6-fast/run-09-loss2/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-09-loss2/secret_scan.txt |
| evidence/experiments/stage6-fast/run-10-loss5/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-10-loss5/secret_scan.txt |
| evidence/experiments/stage6-fast/run-11-loss2/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-11-loss2/secret_scan.txt |
| evidence/experiments/stage6-fast/run-12-baseline/secret_scan.txt | 126 | no | evidence/experiments/stage6-fast/run-12-baseline/secret_scan.txt |
| evidence/logs/stage3_secret_scan.txt | 214 | yes | evidence/logs/stage3_secret_scan.txt |
| evidence/logs/stage4_extended_secret_scan.txt | 113 | yes | evidence/logs/stage4_extended_secret_scan.txt |
| evidence/logs/stage4_secret_scan.txt | 232 | yes | evidence/logs/stage4_secret_scan.txt |
| scripts/__pycache__/mint_token.cpython-312.pyc | 1980 | yes | scripts/__pycache__/mint_token.cpython-312.pyc |
| scripts/mint_token.py | 1350 | yes | scripts/mint_token.py |

## JWT-shaped content

| Path | Bytes | Git tracked | Evidence |
| --- | --- | --- | --- |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P1_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P2_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P3_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P1_summary.csv | 2938 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P2_summary.csv | 2938 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P3_summary.csv | 2938 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P1_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P2_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P3_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P1_summary.csv | 2869 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P2_summary.csv | 2869 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P3_summary.csv | 2869 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P1_summary.csv | 2888 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P2_summary.csv | 2888 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P3_summary.csv | 2888 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P1_summary.csv | 43645 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P2_summary.csv | 43645 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P3_summary.csv | 43645 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P1_summary.csv | 2880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P2_summary.csv | 2880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P3_summary.csv | 2880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P1_summary.csv | 3839 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P2_summary.csv | 3839 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P3_summary.csv | 3839 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P1_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P2_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P3_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P1_summary.csv | 2938 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P2_summary.csv | 2938 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P3_summary.csv | 2938 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P1_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P2_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P3_summary.csv | 2881 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P1_summary.csv | 2869 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P2_summary.csv | 2869 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P3_summary.csv | 2869 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P1_summary.csv | 2888 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P2_summary.csv | 2888 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P3_summary.csv | 2888 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P1_summary.csv | 43645 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P2_summary.csv | 43645 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P3_summary.csv | 43645 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P1_summary.csv | 2880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P2_summary.csv | 2880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P3_summary.csv | 2880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P3_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P1_summary.csv | 3839 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P1_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P2_summary.csv | 3839 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P2_summary.csv |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P3_summary.csv | 3839 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng | 2464 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P1_summary.csv | 2881 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng | 2464 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P2_summary.csv | 2881 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng | 2464 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P3_summary.csv | 2881 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng | 2416 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P1_summary.csv | 2938 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng | 2416 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P2_summary.csv | 2938 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng | 2416 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P3_summary.csv | 2938 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng | 2320 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P1_summary.csv | 2881 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng | 2320 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P2_summary.csv | 2881 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng | 2320 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P3_summary.csv | 2881 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng | 2284 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P1_summary.csv | 2869 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng | 2284 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P2_summary.csv | 2869 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng | 2284 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P3_summary.csv | 2869 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng | 2296 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P1_summary.csv | 2888 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng | 2296 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P2_summary.csv | 2888 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng | 2296 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P3_summary.csv | 2888 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng | 42636 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P1_summary.csv | 43645 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng | 42636 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P2_summary.csv | 43645 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng | 42636 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P3_summary.csv | 43645 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng | 2300 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P1_summary.csv | 2880 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng | 2300 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P2_summary.csv | 2880 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng | 2300 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P3_summary.csv | 2880 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P3_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng | 3664 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P1_summary.csv | 3839 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P1_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng | 3664 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P2_summary.csv | 3839 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P2_summary.csv |
| evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng | 3664 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P3_summary.csv | 3839 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng | 2464 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P1_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng | 2464 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P2_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng | 2464 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P3_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng | 2416 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P1_summary.csv | 2938 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng | 2416 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P2_summary.csv | 2938 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng | 2416 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P3_summary.csv | 2938 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng | 2320 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P1_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng | 2320 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P2_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng | 2320 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P3_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng | 2284 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P1_summary.csv | 2869 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng | 2284 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P2_summary.csv | 2869 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng | 2284 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P3_summary.csv | 2869 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng | 2296 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P1_summary.csv | 2888 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng | 2296 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P2_summary.csv | 2888 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng | 2296 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P3_summary.csv | 2888 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng | 42636 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P1_summary.csv | 43645 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng | 42636 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P2_summary.csv | 43645 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng | 42636 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P3_summary.csv | 43645 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng | 2300 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P1_summary.csv | 2880 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng | 2300 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P2_summary.csv | 2880 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng | 2300 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P3_summary.csv | 2880 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P3_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng | 3664 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P1_summary.csv | 3839 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P1_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng | 3664 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P2_summary.csv | 3839 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P2_summary.csv |
| evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng | 3664 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P3_summary.csv | 3839 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-01/P1.pcapng | 2464 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P1_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-01/P2.pcapng | 2464 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P2_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-01/P3.pcapng | 2464 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P3_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-02/P1.pcapng | 2416 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P1_summary.csv | 2938 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-02/P2.pcapng | 2416 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P2_summary.csv | 2938 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-02/P3.pcapng | 2416 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P3_summary.csv | 2938 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-04/P1.pcapng | 2320 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P1_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-04/P2.pcapng | 2320 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P2_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-04/P3.pcapng | 2320 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P3_summary.csv | 2881 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-05/P1.pcapng | 2284 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P1_summary.csv | 2869 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-05/P2.pcapng | 2284 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P2_summary.csv | 2869 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-05/P3.pcapng | 2284 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P3_summary.csv | 2869 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-06/P1.pcapng | 2296 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P1_summary.csv | 2888 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-06/P2.pcapng | 2296 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P2_summary.csv | 2888 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-06/P3.pcapng | 2296 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P3_summary.csv | 2888 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-07/P1.pcapng | 42636 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P1_summary.csv | 43645 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-07/P2.pcapng | 42636 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P2_summary.csv | 43645 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-07/P3.pcapng | 42636 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P3_summary.csv | 43645 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-08/P1.pcapng | 2300 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P1_summary.csv | 2880 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-08/P2.pcapng | 2300 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P2_summary.csv | 2880 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-08/P3.pcapng | 2300 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P3_summary.csv | 2880 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P3_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-10/P1.pcapng | 3664 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P1_summary.csv | 3839 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P1_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-10/P2.pcapng | 3664 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P2_summary.csv | 3839 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P2_summary.csv |
| evidence/captures/stage5/20261123T040252Z/P-10/P3.pcapng | 3664 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P3_summary.csv | 3839 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P3_summary.csv |

## Large raw evidence

No evidence file reached the 1 MiB review threshold. Largest files below.

| Path | Bytes | Git tracked | Evidence |
| --- | --- | --- | --- |
| evidence/experiments/stage6-fast/run-06-loss5/P1.pcapng | 181908 | no | evidence/experiments/stage6-fast/run-06-loss5/P1.pcapng |
| evidence/experiments/stage6-fast/run-10-loss5/P1.pcapng | 181688 | no | evidence/experiments/stage6-fast/run-10-loss5/P1.pcapng |
| evidence/experiments/stage6-fast/run-07-loss5/P1.pcapng | 179572 | no | evidence/experiments/stage6-fast/run-07-loss5/P1.pcapng |
| evidence/experiments/stage6-fast/run-09-loss2/P1.pcapng | 179376 | no | evidence/experiments/stage6-fast/run-09-loss2/P1.pcapng |
| evidence/experiments/stage6-fast/run-11-loss2/P1.pcapng | 177928 | no | evidence/experiments/stage6-fast/run-11-loss2/P1.pcapng |
| evidence/experiments/stage6-fast/run-10-loss5/P2.pcapng | 177720 | no | evidence/experiments/stage6-fast/run-10-loss5/P2.pcapng |
| evidence/experiments/stage6-fast/run-09-loss2/P2.pcapng | 177420 | no | evidence/experiments/stage6-fast/run-09-loss2/P2.pcapng |
| evidence/experiments/stage6-fast/run-05-loss2/P1.pcapng | 177300 | no | evidence/experiments/stage6-fast/run-05-loss2/P1.pcapng |

## Capture paths

| Path | Bytes | Git tracked | Evidence |
| --- | --- | --- | --- |
| evidence/archive/20261121T083238Z/captures/stage2/gateway-backend.pcapng | 21868 | yes | evidence/archive/20261121T083238Z/captures/stage2/gateway-backend.pcapng |
| evidence/archive/20261121T083238Z/captures/stage2/gateway-client.pcapng | 2136 | yes | evidence/archive/20261121T083238Z/captures/stage2/gateway-client.pcapng |
| evidence/archive/20261121T083238Z/captures/stage2/inter-router.pcapng | 2136 | yes | evidence/archive/20261121T083238Z/captures/stage2/inter-router.pcapng |
| evidence/archive/20261121T124442Z/captures/stage2/gateway-backend.pcapng | 21868 | yes | evidence/archive/20261121T124442Z/captures/stage2/gateway-backend.pcapng |
| evidence/archive/20261121T124442Z/captures/stage2/gateway-client.pcapng | 2136 | yes | evidence/archive/20261121T124442Z/captures/stage2/gateway-client.pcapng |
| evidence/archive/20261121T124442Z/captures/stage2/inter-router.pcapng | 2136 | yes | evidence/archive/20261121T124442Z/captures/stage2/inter-router.pcapng |
| evidence/archive/20261121T133650Z/captures/stage2/gateway-backend.pcapng | 21868 | yes | evidence/archive/20261121T133650Z/captures/stage2/gateway-backend.pcapng |
| evidence/archive/20261121T133650Z/captures/stage2/gateway-client.pcapng | 2136 | yes | evidence/archive/20261121T133650Z/captures/stage2/gateway-client.pcapng |
| evidence/archive/20261121T133650Z/captures/stage2/inter-router.pcapng | 2136 | yes | evidence/archive/20261121T133650Z/captures/stage2/inter-router.pcapng |
| evidence/archive/20261121T203644Z/captures/stage2/gateway-backend.pcapng | 11868 | yes | evidence/archive/20261121T203644Z/captures/stage2/gateway-backend.pcapng |
| evidence/archive/20261121T203644Z/captures/stage2/gateway-client.pcapng | 1564 | yes | evidence/archive/20261121T203644Z/captures/stage2/gateway-client.pcapng |
| evidence/archive/20261121T203644Z/captures/stage2/inter-router.pcapng | 1564 | yes | evidence/archive/20261121T203644Z/captures/stage2/inter-router.pcapng |
| evidence/archive/20261121T203811Z/captures/stage2/gateway-backend.pcapng | 11868 | yes | evidence/archive/20261121T203811Z/captures/stage2/gateway-backend.pcapng |
| evidence/archive/20261121T203811Z/captures/stage2/gateway-client.pcapng | 1564 | yes | evidence/archive/20261121T203811Z/captures/stage2/gateway-client.pcapng |
| evidence/archive/20261121T203811Z/captures/stage2/inter-router.pcapng | 1564 | yes | evidence/archive/20261121T203811Z/captures/stage2/inter-router.pcapng |
| evidence/archive/20261121T203811Z/captures/stage3/backend-cases.pcapng | 1888 | yes | evidence/archive/20261121T203811Z/captures/stage3/backend-cases.pcapng |
| evidence/archive/20261121T204018Z/captures/stage2/gateway-backend.pcapng | 11868 | yes | evidence/archive/20261121T204018Z/captures/stage2/gateway-backend.pcapng |
| evidence/archive/20261121T204018Z/captures/stage2/gateway-client.pcapng | 1564 | yes | evidence/archive/20261121T204018Z/captures/stage2/gateway-client.pcapng |
| evidence/archive/20261121T204018Z/captures/stage2/inter-router.pcapng | 1564 | yes | evidence/archive/20261121T204018Z/captures/stage2/inter-router.pcapng |
| evidence/archive/20261121T204018Z/captures/stage3/backend-cases.pcapng | 1888 | yes | evidence/archive/20261121T204018Z/captures/stage3/backend-cases.pcapng |
| evidence/archive/stage2-incomplete-captures-20261121T064330Z/stage2/gateway-backend.pcapng | 10412 | yes | evidence/archive/stage2-incomplete-captures-20261121T064330Z/stage2/gateway-backend.pcapng |
| evidence/archive/stage2-incomplete-captures-20261121T064330Z/stage2/gateway-client.pcapng | 412 | yes | evidence/archive/stage2-incomplete-captures-20261121T064330Z/stage2/gateway-client.pcapng |
| evidence/archive/stage2-incomplete-captures-20261121T064330Z/stage2/inter-router.pcapng | 412 | yes | evidence/archive/stage2-incomplete-captures-20261121T064330Z/stage2/inter-router.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P4.pcapng | 1880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-01/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P4.pcapng | 1612 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-02/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P1.pcapng | 2040 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P2.pcapng | 2040 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P3.pcapng | 2040 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P4.pcapng | 648 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-03/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-04/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-05/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-06/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P4.pcapng | 19604 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-07/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-08/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P1.pcapng | 984 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P2.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P3.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-09/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P4.pcapng | 2988 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261121T215817Z/P-10/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng | 2464 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P4.pcapng | 1880 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-01/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng | 2416 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P4.pcapng | 2228 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-02/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P1.pcapng | 2040 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P2.pcapng | 2040 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P3.pcapng | 2040 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-03/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng | 2320 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-04/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng | 2284 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-05/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng | 2296 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-06/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng | 42636 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P4.pcapng | 19604 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-07/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng | 2300 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-08/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P1.pcapng | 984 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P2.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P3.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P4.pcapng | 448 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-09/P4.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng | 3664 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng |
| evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P4.pcapng | 2988 | yes | evidence/archive/stage5-20261123T040252Z/evidence/captures/stage5/20261123T030641Z/P-10/P4.pcapng |
| evidence/captures/stage2/gateway-backend.pcapng | 11868 | yes | evidence/captures/stage2/gateway-backend.pcapng |
| evidence/captures/stage2/gateway-client.pcapng | 1564 | yes | evidence/captures/stage2/gateway-client.pcapng |
| evidence/captures/stage2/inter-router.pcapng | 1564 | yes | evidence/captures/stage2/inter-router.pcapng |
| evidence/captures/stage3/backend-cases.pcapng | 1888 | yes | evidence/captures/stage3/backend-cases.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng | 2464 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng | 2464 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng | 2464 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-01/P4.pcapng | 1880 | yes | evidence/captures/stage5/20261121T215817Z/P-01/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng | 2416 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng | 2416 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng | 2416 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-02/P4.pcapng | 1612 | yes | evidence/captures/stage5/20261121T215817Z/P-02/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-03/P1.pcapng | 2040 | yes | evidence/captures/stage5/20261121T215817Z/P-03/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-03/P2.pcapng | 2040 | yes | evidence/captures/stage5/20261121T215817Z/P-03/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-03/P3.pcapng | 2040 | yes | evidence/captures/stage5/20261121T215817Z/P-03/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-03/P4.pcapng | 648 | yes | evidence/captures/stage5/20261121T215817Z/P-03/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng | 2320 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng | 2320 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng | 2320 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-04/P4.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-04/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng | 2284 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng | 2284 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng | 2284 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-05/P4.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-05/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng | 2296 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng | 2296 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng | 2296 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-06/P4.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-06/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng | 42636 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng | 42636 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng | 42636 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-07/P4.pcapng | 19604 | yes | evidence/captures/stage5/20261121T215817Z/P-07/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng | 2300 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng | 2300 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng | 2300 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-08/P4.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-08/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-09/P1.pcapng | 984 | yes | evidence/captures/stage5/20261121T215817Z/P-09/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-09/P2.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-09/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-09/P3.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-09/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-09/P4.pcapng | 448 | yes | evidence/captures/stage5/20261121T215817Z/P-09/P4.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng | 3664 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P1.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng | 3664 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P2.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng | 3664 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P3.pcapng |
| evidence/captures/stage5/20261121T215817Z/P-10/P4.pcapng | 2988 | yes | evidence/captures/stage5/20261121T215817Z/P-10/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng | 2464 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng | 2464 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng | 2464 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-01/P4.pcapng | 1880 | yes | evidence/captures/stage5/20261123T030641Z/P-01/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng | 2416 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng | 2416 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng | 2416 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-02/P4.pcapng | 2228 | yes | evidence/captures/stage5/20261123T030641Z/P-02/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-03/P1.pcapng | 2040 | yes | evidence/captures/stage5/20261123T030641Z/P-03/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-03/P2.pcapng | 2040 | yes | evidence/captures/stage5/20261123T030641Z/P-03/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-03/P3.pcapng | 2040 | yes | evidence/captures/stage5/20261123T030641Z/P-03/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-03/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-03/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng | 2320 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng | 2320 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng | 2320 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-04/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-04/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng | 2284 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng | 2284 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng | 2284 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-05/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-05/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng | 2296 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng | 2296 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng | 2296 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-06/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-06/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng | 42636 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng | 42636 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng | 42636 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-07/P4.pcapng | 19604 | yes | evidence/captures/stage5/20261123T030641Z/P-07/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng | 2300 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng | 2300 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng | 2300 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-08/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-08/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-09/P1.pcapng | 984 | yes | evidence/captures/stage5/20261123T030641Z/P-09/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-09/P2.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-09/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-09/P3.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-09/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-09/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T030641Z/P-09/P4.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng | 3664 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P1.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng | 3664 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P2.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng | 3664 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P3.pcapng |
| evidence/captures/stage5/20261123T030641Z/P-10/P4.pcapng | 2988 | yes | evidence/captures/stage5/20261123T030641Z/P-10/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P1.pcapng | 2464 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P2.pcapng | 2464 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P3.pcapng | 2464 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-01/P4.pcapng | 1880 | yes | evidence/captures/stage5/20261123T040252Z/P-01/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P1.pcapng | 2416 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P2.pcapng | 2416 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P3.pcapng | 2416 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-02/P4.pcapng | 2228 | yes | evidence/captures/stage5/20261123T040252Z/P-02/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-03/P1.pcapng | 2040 | yes | evidence/captures/stage5/20261123T040252Z/P-03/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-03/P2.pcapng | 2040 | yes | evidence/captures/stage5/20261123T040252Z/P-03/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-03/P3.pcapng | 2040 | yes | evidence/captures/stage5/20261123T040252Z/P-03/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-03/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-03/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P1.pcapng | 2320 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P2.pcapng | 2320 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P3.pcapng | 2320 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-04/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-04/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P1.pcapng | 2284 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P2.pcapng | 2284 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P3.pcapng | 2284 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-05/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-05/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P1.pcapng | 2296 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P2.pcapng | 2296 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P3.pcapng | 2296 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-06/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-06/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P1.pcapng | 42636 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P2.pcapng | 42636 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P3.pcapng | 42636 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-07/P4.pcapng | 19404 | yes | evidence/captures/stage5/20261123T040252Z/P-07/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P1.pcapng | 2300 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P2.pcapng | 2300 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P3.pcapng | 2300 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-08/P4.pcapng | 648 | yes | evidence/captures/stage5/20261123T040252Z/P-08/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-09/P1.pcapng | 984 | yes | evidence/captures/stage5/20261123T040252Z/P-09/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-09/P2.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-09/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-09/P3.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-09/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-09/P4.pcapng | 448 | yes | evidence/captures/stage5/20261123T040252Z/P-09/P4.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P1.pcapng | 3664 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P1.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P2.pcapng | 3664 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P2.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P3.pcapng | 3664 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P3.pcapng |
| evidence/captures/stage5/20261123T040252Z/P-10/P4.pcapng | 2988 | yes | evidence/captures/stage5/20261123T040252Z/P-10/P4.pcapng |
| evidence/experiments/stage6-fast/run-01-baseline/P1.pcapng | 160940 | no | evidence/experiments/stage6-fast/run-01-baseline/P1.pcapng |
| evidence/experiments/stage6-fast/run-01-baseline/P2.pcapng | 160940 | no | evidence/experiments/stage6-fast/run-01-baseline/P2.pcapng |
| evidence/experiments/stage6-fast/run-02-baseline/P1.pcapng | 42588 | no | evidence/experiments/stage6-fast/run-02-baseline/P1.pcapng |
| evidence/experiments/stage6-fast/run-02-baseline/P2.pcapng | 42588 | no | evidence/experiments/stage6-fast/run-02-baseline/P2.pcapng |
| evidence/experiments/stage6-fast/run-04-baseline/P1.pcapng | 176544 | no | evidence/experiments/stage6-fast/run-04-baseline/P1.pcapng |
| evidence/experiments/stage6-fast/run-04-baseline/P2.pcapng | 176544 | no | evidence/experiments/stage6-fast/run-04-baseline/P2.pcapng |
| evidence/experiments/stage6-fast/run-05-loss2/P1.pcapng | 177300 | no | evidence/experiments/stage6-fast/run-05-loss2/P1.pcapng |
| evidence/experiments/stage6-fast/run-05-loss2/P2.pcapng | 175844 | no | evidence/experiments/stage6-fast/run-05-loss2/P2.pcapng |
| evidence/experiments/stage6-fast/run-06-loss5/P1.pcapng | 181908 | no | evidence/experiments/stage6-fast/run-06-loss5/P1.pcapng |
| evidence/experiments/stage6-fast/run-06-loss5/P2.pcapng | 176912 | no | evidence/experiments/stage6-fast/run-06-loss5/P2.pcapng |
| evidence/experiments/stage6-fast/run-07-loss5/P1.pcapng | 179572 | no | evidence/experiments/stage6-fast/run-07-loss5/P1.pcapng |
| evidence/experiments/stage6-fast/run-07-loss5/P2.pcapng | 175620 | no | evidence/experiments/stage6-fast/run-07-loss5/P2.pcapng |
| evidence/experiments/stage6-fast/run-08-baseline/P1.pcapng | 176344 | no | evidence/experiments/stage6-fast/run-08-baseline/P1.pcapng |
| evidence/experiments/stage6-fast/run-08-baseline/P2.pcapng | 176344 | no | evidence/experiments/stage6-fast/run-08-baseline/P2.pcapng |
| evidence/experiments/stage6-fast/run-09-loss2/P1.pcapng | 179376 | no | evidence/experiments/stage6-fast/run-09-loss2/P1.pcapng |
| evidence/experiments/stage6-fast/run-09-loss2/P2.pcapng | 177420 | no | evidence/experiments/stage6-fast/run-09-loss2/P2.pcapng |
| evidence/experiments/stage6-fast/run-10-loss5/P1.pcapng | 181688 | no | evidence/experiments/stage6-fast/run-10-loss5/P1.pcapng |
| evidence/experiments/stage6-fast/run-10-loss5/P2.pcapng | 177720 | no | evidence/experiments/stage6-fast/run-10-loss5/P2.pcapng |
| evidence/experiments/stage6-fast/run-11-loss2/P1.pcapng | 177928 | no | evidence/experiments/stage6-fast/run-11-loss2/P1.pcapng |
| evidence/experiments/stage6-fast/run-11-loss2/P2.pcapng | 176236 | no | evidence/experiments/stage6-fast/run-11-loss2/P2.pcapng |
| evidence/experiments/stage6-fast/run-12-baseline/P1.pcapng | 176144 | no | evidence/experiments/stage6-fast/run-12-baseline/P1.pcapng |
| evidence/experiments/stage6-fast/run-12-baseline/P2.pcapng | 176144 | no | evidence/experiments/stage6-fast/run-12-baseline/P2.pcapng |

## Proposed ignore entries

Review before applying. Ignore patterns apply to untracked files; tracked evidence needs separate packaging review.

    __pycache__/
    *.py[cod]
    .pytest_cache/
    .coverage
    .coverage.*
    htmlcov/
    .venv/
    .env
    .env.*
    !.env.example
    *.pem
    *.key
    *.pfx
    *.pid
    *.pcapng
    evidence/archive/
    evidence/captures/stage5/*/P-*/P[1-4]_summary.csv

## Submission-package list

| Handling | Files | Basis |
| --- | --- | --- |
| Submit after student review | Final report, disclosure and contribution statement, README, topology exports, demo and masked screenshots | ROADMAP.md; docs/report_outline.md; docs/ai_use_disclosure.md |
| Include reproduction source | Dockerfile, requirements, pytest config, application code, scripts and tests | Dockerfile; requirements.txt; pytest.ini; README.md |
| Include reviewed evidence | Results CSVs/tables, selected routing and test logs, case and counter comparisons, manifests where accepted | results/; evidence/routing/; evidence/logs/stage3_cases.csv; evidence/logs/stage4_counter_comparison.csv |
| Keep private | Raw captures, exports carrying tokens, unreviewed logs and archives; use an approved private channel if original captures are required | docs/packet_evidence.md; capture and JWT-pattern inventories |
| Leave out of package | Caches, local environments, credentials and PID files | Proposed patterns above |
