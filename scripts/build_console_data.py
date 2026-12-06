"""Build the allowlisted evidence snapshot from the original lab outputs."""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from demo_ui.console_scenes import build

PACKET = "evidence/captures/stage5/20261123T040252Z"
SOURCES = {
    "summary": "results/summary.csv",
    "topology": "docs/facts_sheet.md",
    "runs": "results/per_run.csv",
    "verification": f"{PACKET}/verification.csv",
    "tests": "evidence/experiments/stage6-fast/final_pytest.txt",
    "coverage": "evidence/logs/stage4_coverage.txt",
}
SOURCES.update({f"packet_{i}": f"{PACKET}/P-01/P{i}_summary.csv" for i in range(1, 5)})

for result in sorted((ROOT / "evidence/experiments/stage6-fast").glob("run-*/security_cases.csv")):
    run = result.parent.name
    if run in {row["run"] for row in csv.DictReader((ROOT / "results/per_run.csv").read_text().splitlines())}:
        SOURCES[f"cases_{run}"] = result.relative_to(ROOT).as_posix()

def load(key, path):
    source = ROOT / path
    value = None
    timestamp = None
    if source.is_file():
        timestamp = datetime.fromtimestamp(source.stat().st_mtime, timezone.utc).isoformat()
        if source.suffix == ".csv":
            with source.open(encoding="utf-8-sig", newline="") as handle:
                lines = handle.read().splitlines()
                header = "check,result," if key == "verification" else "frame.number,"
                if key == "verification" or key.startswith("packet_"):
                    metadata = next((line[5:] for line in lines if line.startswith("UTC: ")), None)
                    timestamp = metadata or timestamp
                    index = next((i for i, line in enumerate(lines) if line.startswith(header)), len(lines))
                    lines = lines[index:]
                value = list(csv.DictReader(lines))
                if key.startswith("packet_"):
                    request = next((row for row in value if row.get("http.request.method")), None)
                    value = None
                    if request:
                        value = {name: request.get(name) for name in (
                            "ip.src", "ip.dst", "ip.ttl", "tcp.srcport", "tcp.dstport", "tcp.stream"
                        )}
                        for name in ("X-Request-ID", "X-Forwarded-For"):
                            found = re.search(rf"{name}:\s*([A-Za-z0-9.\-]+)", request.get("http.request.line") or "", re.I)
                            value[name] = found.group(1) if found else None
                if key.startswith("cases_"):
                    fields = ("case", "status", "reason", "backend_reached", "client_outcome", "classification")
                    value = [{name: row.get(name) for name in fields} for row in value]
        elif key == "topology":
            rows = source.read_text(encoding="utf-8").splitlines()
            value = [[field.strip().replace("`", "") for field in row.split("|")[1:5]]
                     for row in rows if row.startswith("| sg-")]
        else:
            pattern = r"\b\d+ passed\b[^\n]*" if key == "tests" else r"^TOTAL\s+[^\n]+"
            value = re.findall(pattern, source.read_text(encoding="utf-8"), re.M)
    return {"source": path, "timestamp": timestamp, "value": value}

if __name__ == "__main__":
    snapshot = {key: load(key, path) for key, path in SOURCES.items()}
    snapshot.update(build(ROOT, PACKET))
    dest = ROOT / "demo_ui/data/evidence_snapshot.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8", newline="\n")

