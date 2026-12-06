"""Check exported exchanges against their recorded statuses and private wire captures."""
import argparse
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from demo_ui.feature_wire import request_frames

def compare(directory, verify_wire):
    for path in sorted(directory.glob("feature_*.json")):
        record=json.loads(path.read_text(encoding="utf-8"))
        for exchange in record["exchanges"]:
            key=exchange["request_id"]
            client=exchange["client"]
            outcome=exchange["final_outcome"]
            decision=exchange["decision"]
            backend=exchange["backend"]
            wire=exchange.get("wire")
            match_wire=None
            if verify_wire and wire:
                match_wire=all(value["frames"] is not None and request_frames(ROOT / value["source"],key)==value["frames"]
                               for value in wire.values())
            yield {"feature":record["id"],"utc":record["timestamp"],"request_id":key,
                   "status_matches":bool(outcome and client["status"]==outcome["status"]),
                   "decision_id_matches":bool(decision and decision["request_id"]==key),
                   "backend_matches":exchange["backend_reached"]==(backend is not None) and
                                      (backend is None or backend["request_id"]==key),
                   "wire_matches":match_wire}

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--recordings",type=Path,default=ROOT/"evidence/demo")
    parser.add_argument("--wire",action="store_true")
    options=parser.parse_args()
    rows=list(compare(options.recordings,options.wire))
    if not rows:
        raise SystemExit("No recordings found")
    report=csv.DictWriter(sys.stdout,fieldnames=rows[0].keys(),lineterminator="\n")
    report.writeheader()
    report.writerows(rows)
    if any(False in [row[key] for key in ("status_matches","decision_id_matches","backend_matches","wire_matches")] for row in rows):
        raise SystemExit(1)
