"""Report Stage 6 descriptive statistics and predefined case results."""
import ast
import csv
import subprocess
import sys
from pathlib import Path


def read_csv(path):
    with path.open(newline="") as source:
        return list(csv.DictReader(source))


def condition_statistics(summary, condition, name, scale=1):
    row = summary.get((condition, name))
    if not row or not row["mean"]:
        return "—"
    mean, low, high = (float(row[key]) * scale for key in ("mean", "min", "max"))
    deviation = f'{float(row["sample_sd"]) * scale:.3f}' if row["sample_sd"] else "—"
    return f"{mean:.3f} / {deviation} / {low:.3f}–{high:.3f}"


def write_table(destination, headers, rows):
    for row in (headers, ["---"] * len(headers), *rows):
        print("| " + " | ".join(row) + " |", file=destination)


def main():
    root, output = (Path(arg) for arg in sys.argv[1:])
    runs = read_csv(output / "per_run.csv")
    summary = {(row["condition"], row["metric"]): row for row in read_csv(output / "summary.csv")}
    conditions = ("baseline", "loss2", "loss5")
    with (output / "stage6_tables.md").open("x", encoding="utf-8") as destination:
        utc = subprocess.check_output(["date", "-u"], text=True).strip()
        print(f"UTC {utc}\n\nCommand `python {' '.join(sys.argv)}`\n", file=destination)
        print("Each metric cell shows mean / sample SD / min–max across valid runs. "
              "A dash indicates that the statistic is unavailable.\n", file=destination)
        for group in (
            (("Success (%)", "success_rate", 100), ("Goodput (B/s)", "goodput_bytes_per_second", 1),
             ("Mean latency (ms)", "latency_mean_ms", 1), ("Median (ms)", "latency_median_ms", 1),
             ("p95 (ms)", "latency_p95_ms", 1), ("p99 (ms)", "latency_p99_ms", 1)),
            (("Qdisc loss (%)", "qdisc_loss", 100), ("P1/P2 loss (%)", "capture_loss", 100),
             ("P1 retransmission fraction (%)", "p1_retransmission_fraction", 100)),
            (("Client retransmits", "sg-client_TcpRetransSegs", 1),
             ("Gateway retransmits", "sg-gateway_TcpRetransSegs", 1),
             ("Client TCP timeouts", "sg-client_TcpExtTCPTimeouts", 1),
             ("Gateway TCP timeouts", "sg-gateway_TcpExtTCPTimeouts", 1),
             ("P1 data retransmits", "p1_retrans_data", 1)),
        ):
            headers = ["Condition", "Configured loss", "Valid runs", *(label for label, _, _ in group)]
            rows = []
            for condition, loss in zip(conditions, ("0%", "2%", "5%")):
                count = sum(row["condition"] == condition for row in runs)
                rows.append([condition, loss, str(count), *(
                    condition_statistics(summary, condition, name, scale) for _, name, scale in group)])
            write_table(destination, headers, rows)
            print(file=destination)
        print("### Predefined security cases\n", file=destination)
        print("Each entry gives the run, classification, client HTTP status or transport outcome, "
              "gateway final HTTP status and upstream result, and backend reach. "
              "A missing final outcome means no matching event was recorded.\n", file=destination)
        cells = {}
        expectations = {}
        for run in runs:
            path = root / run["run"] / "security_cases.csv"
            if not path.is_file():
                continue
            for row in read_csv(path):
                case = row["case"]
                expectations[case] = f'{row["expected_status"]} {row["expected_reason"]}; backend {row["expected_backend"]}'
                final = ast.literal_eval(row["final_outcome"]) if row["final_outcome"] else None
                server = f'{final["status"]} {final["upstream_result"]}' if final else "no event"
                client = row["status"] or row["client_outcome"]
                cell = (f'{run["run"]}: {row["classification"]}; client {client}; '
                        f'gateway {server}; backend {row["backend_reached"]}')
                cells.setdefault((case, run["condition"]), []).append(cell)
        rows = [[case, expected, *("<br>".join(cells.get((case, condition), ["—"]))
                                   for condition in conditions)] for case, expected in sorted(expectations.items())]
        write_table(destination, ["Case", "Expected", *conditions], rows)


if __name__ == "__main__":
    main()
