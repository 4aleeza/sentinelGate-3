# SentinelGate lab

SentinelGate is a FastAPI application proxy between a routed client and a separate backend subnet. The lab uses disposable credentials and single-worker, in-memory security and monitoring state. See [architecture](docs/architecture.md), [thresholds](docs/thresholds.md) and [roadmap](ROADMAP.md).

## Run the demo

1. Start Docker Desktop in Linux containers mode.
2. From the project folder, run `run_demo.bat` on Windows or `bash run_demo.sh` with a Linux Docker engine. Open [the console](http://127.0.0.1:8088) if the browser does not open automatically.
3. Stop with `stop_demo.bat` or `bash stop_demo.sh`.

Docker publishes only the controller to the host loopback. The lab's network namespaces use their own veth links and have no link to the container's external interface. The launcher mounts the checkout read-only. The demo uses a random signing secret and shorter bans, with a ten-second initial ban and twenty-second maximum.

The four sections are **How it works**, **Try it live**, **Follow a packet**, and **Proof and results**. Follow a packet pairs six guided animations with the recorded capture and experiment sources.

Open **Feature demos** from Home or **Try it live** to compare a client receipt, the gateway decision, and the backend entry for the same request ID.

For offline viewing, open `demo_ui/dist/sentinelgate_console.html`. See the [demo script](docs/demo_script.md) for what to show and the terminal fallback.

## Windows Command Prompt

Install Docker Desktop using Linux containers. The [Dockerfile](Dockerfile) installs the Linux networking and Python tools. The initial image build needs access to the base image and package repositories. Lab runs use privileged containers for namespace, veth, traffic-control and capture operations, with external container networking disabled. Use a disposable copy of the checkout for reproduction. Several verifiers write to fixed evidence paths, and Stage 6 final output refuses to overwrite existing results.

```bat
cd /d C:\CN-SentinelGate-3
docker build -t sentinelgate:latest .
docker run --rm -it --privileged --network none -v "%cd%:/work" -w /work sentinelgate:latest bash
```

Run the following commands at the resulting **Bash** prompt. The regular test suite can also be launched directly from Command Prompt.

```bat
docker run --rm --network none -v "%cd%:/work" -w /work sentinelgate:latest python -m pytest -q
```

| Stage | Bash command | Output and source |
| --- | --- | --- |
| 1 | `bash scripts/run_stage1_checks.sh` | Timestamped preflight in `evidence/logs/`, topology and cleanup in `evidence/routing/`. This command includes a netem preflight. [Runner](scripts/run_stage1_checks.sh) |
| 2 | `bash scripts/stage2_verify.sh` | `evidence/logs/stage2_integration.txt`, `stage2_pytest.txt`, `stage2_concurrency.json`, captures and exports under `evidence/captures/stage2/`. [Runner](scripts/stage2_verify.sh) |
| 3 | `bash scripts/stage3_verify.sh` | `evidence/logs/stage3_cases.csv`, `stage3_run.txt`, rejection evidence under `evidence/captures/stage3/`, archive under `evidence/archive/`. [Runner](scripts/stage3_verify.sh) |
| 4 | `bash scripts/stage4_verify.sh` | `evidence/logs/stage4_run.txt`, `stage4_counter_comparison.csv`, `stage4_extended_comparison.csv` and credential scan. [Runner](scripts/stage4_verify.sh), [primary checks](scripts/stage4_live.py), [extended checks](scripts/stage4_extended.py) |
| 5 | `bash scripts/stage5_capture.sh` | Timestamped `evidence/captures/stage5/` and `evidence/routing/stage5/`; published manifest, packet guide and Wireshark profile. [Runner](scripts/stage5_capture.sh), [packet guide](docs/packet_evidence.md) |
| 6 | Reproduce the interleaved sequence below, then run `bash scripts/stage6_finalize.sh` | Per-run data under `evidence/experiments/stage6-fast/`; aggregates under `results/`. [Run script](scripts/stage6_run.sh), [finalizer](scripts/stage6_finalize.sh), [recorded progress](evidence/experiments/stage6-fast/progress.txt) |
| 7 | Review [submission checks](docs/claims_check.md) | Documentation, evidence inventory and student deliverables. [Roadmap](ROADMAP.md) |

In a reproduction copy, use a fresh Stage 6 evidence directory and fresh output paths by starting from a copy without the existing `evidence/experiments/stage6-fast/` and `results/` trees. Preserve the original. The sequence below uses the identifiers and full case phases of the valid runs. Stop on failure and retain the attempt.

```bash
set -e
bash scripts/stage6_run.sh baseline 04
bash scripts/stage6_run.sh loss2 05
bash scripts/stage6_run.sh loss5 06
bash scripts/stage6_run.sh loss5 07 full
bash scripts/stage6_run.sh baseline 08 full
bash scripts/stage6_run.sh loss2 09 full
bash scripts/stage6_run.sh loss5 10 full
bash scripts/stage6_run.sh loss2 11 full
bash scripts/stage6_run.sh baseline 12 full
bash scripts/stage6_finalize.sh
```

Sources for order and arguments are the saved [progress](evidence/experiments/stage6-fast/progress.txt) and [block plans](evidence/experiments/stage6-fast/).

## Troubleshooting and evidence handling

- Shell scripts require LF line endings. Check the checkout's line endings if Bash reports an unexpected carriage return. [.gitattributes](.gitattributes)
- Use the privileged Linux run line for networking stages. Keep `--network none` so the lab topology supplies the network path. Stop if preflight or topology verification fails. [Preflight](scripts/preflight.sh), [topology verifier](scripts/verify_topo.sh)
- The saved experiment rejected the netem seed parameter and could not run ethtool. The current Dockerfile lists ethtool, so a fresh image can differ from the measured environment. Keep any new capability results separate. [Capability probe](evidence/experiments/stage6_capability_probe.txt), [experiment config](evidence/experiments/stage6-fast/run-04-baseline/config.json), [Dockerfile](Dockerfile)
- Stage 6 disables IPv6 in the router namespaces before netem. Preserve that setup if an unexpected packet increments the starting counter. [Run script](scripts/stage6_run.sh), [failed starting counter](evidence/experiments/stage6-fast/run-03-baseline/qdisc_before.txt)
- Keep raw Stage 5 pcapng files and archived copies private. Plaintext HTTP captures can contain disposable bearer tokens, including when the signing secret was absent from a scan. Treat unreviewed captures, packet exports and archives as private. Hide Authorization values in any screenshots submitted or shown. [Packet guide](docs/packet_evidence.md), [capture script](scripts/stage5_capture.py)
