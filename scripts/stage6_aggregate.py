"""Extract observation counts, then summarize valid Stage 6 run CSVs."""

import csv
import re
import subprocess
import sys
from pathlib import Path

from stage6_metrics import describe, observed_loss, request_metrics

observe_only = sys.argv[1] == "--observe"
root = Path(sys.argv[2] if observe_only else sys.argv[1])


def read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def write(path, rows):
    with path.open("x", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def packets(trace, predicate, commands):
    command = ["tshark", "-r", str(trace), "-Y", predicate, "-T", "fields", "-e", "frame.number"]
    import shlex
    commands.write(shlex.join(command) + "\n")
    return len(subprocess.check_output(command, text=True).splitlines())


def counters(path):
    return {
        name: int(value)
        for name, value in re.findall(r"^(TcpRetransSegs|TcpExtTCPTimeouts)\s+(\d+)", path.read_text(), re.M)
    }


metrics = []
for run in [root] if observe_only else sorted(root.glob("run-*")):
    if not observe_only and (not (run / "VALID").exists() or (run / "INVALID").exists()):
        continue
    requests = read(run / "raw_requests.csv")
    observations = run / "observations.csv"
    if observe_only:
        with (run / "observation_commands.txt").open("x") as commands:
            commands.write("COMMAND: date -u\n" + subprocess.check_output(["date", "-u"], text=True))
            commands.write("COMMAND: " + " ".join(["python", *sys.argv]) + "\n")
            sent, dropped = map(int, re.search(r"Sent \d+ bytes (\d+) pkt \(dropped (\d+),", (run / "qdisc_after.txt").read_text()).groups())
            forward = "ip.src == 10.10.1.200 && tcp.dstport == 8000"
            data = "tcp.len > 0"
            retrans = "(tcp.analysis.retransmission || tcp.analysis.fast_retransmission || tcp.analysis.spurious_retransmission)"
            filter_data = "ip.addr == 10.10.1.200 && tcp.port == 8000 && " + data
            p1, p2 = run / "P1.pcapng", run / "P2.pcapng"
            counts = dict(sent=sent, dropped=dropped,
                p1_forward=packets(p1, forward, commands), p2_forward=packets(p2, forward, commands),
                p1_retrans_data=packets(p1, filter_data + " && " + retrans, commands),
                p1_data=packets(p1, filter_data, commands))
            for ns in ("sg-client", "sg-gateway"):
                before = counters(run / f"{ns}-nstat-before.txt")
                after = counters(run / f"{ns}-nstat-after.txt")
                for key in before.keys() & after.keys():
                    counts[f"{ns}_{key}"] = after[key] - before[key]
            write(observations, [counts])
        continue
    counts = {key: int(value) for key, value in read(observations)[0].items()}
    condition = requests[0]["condition"]
    metrics.append(dict(run=run.name, condition=condition, configured_loss_percent={"baseline": 0, "loss2": 2, "loss5": 5}[condition],
                        **request_metrics(requests), **counts,
                        **observed_loss(*(counts[key] for key in ("sent", "dropped", "p1_forward", "p2_forward", "p1_retrans_data", "p1_data")))))
if observe_only:
    raise SystemExit(0)
if not metrics:
    raise SystemExit("No valid workload runs")
output = Path(sys.argv[2]) if len(sys.argv) == 3 else Path("results")
output.mkdir(parents=True, exist_ok=True)
write(output / "per_run.csv", metrics)
summary = []
for condition in ("baseline", "loss2", "loss5"):
    selected = [row for row in metrics if row["condition"] == condition]
    if selected:
        for key in metrics[0]:
            if key not in ("run", "condition"):
                summary.append(dict(condition=condition, metric=key, **describe([row.get(key) for row in selected])))
write(output / "summary.csv", summary)
