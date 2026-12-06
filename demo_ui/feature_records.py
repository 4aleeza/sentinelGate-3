"""Exchange correlation and feature catalog for the local console."""
import json

FEATURES = {
    "f1": ("F1 API Gateway / Reverse Proxy", "Follow one forwarded request and compare overlapping requests."),
    "f2": ("F2 JWT Authentication and Authorization", "Compare the gateway's decisions across the recorded token variants."),
    "f3": ("F3 Adaptive Rate Limiting", "Compare bursts from a clean and an elevated client."),
    "f4": ("F4 Request Validation and Threat Detection", "Compare the fixed content-type and body-size checks."),
    "f5": ("F5 IP Reputation System", "Compare client scores while the gateway applies time decay."),
    "f6": ("F6 Dynamic Risk Scoring Engine", "Watch repeated rejected requests move a client through the risk tiers."),
    "f7": ("F7 Automated IP Blocking and Temporary Bans", "Watch a ban start, then check what happens after it expires."),
    "f8": ("F8 Real-Time Traffic Monitoring", "Compare monitoring counter changes with the gateway's own decisions."),
    "mixed": ("Mixed traffic", "Compare a steady valid client with a client that keeps breaking the rules."),
}

def records_by_id(text):
    index = {}
    for line in text.splitlines():
        try:
            record = json.loads(line)
        except (TypeError, ValueError):
            continue
        if isinstance(record, dict) and record.get("request_id"):
            index.setdefault(record["request_id"], []).append(record)
    return index

def correlate(client, gateway, backend):
    key = client["request_id"]
    entries = gateway.get(key, [])
    decision = next((row for row in entries if "decision" in row), None)
    outcome = next((row for row in entries if row.get("event") == "final_outcome"), None)
    backend_line = next(iter(backend.get(key, [])), None)
    return {
        "request_id": key, "client": client, "decision": decision, "final_outcome": outcome,
        "backend": backend_line, "backend_reached": backend_line is not None,
        "sources": {"client": "demo_ui/feature_client.py", "decision": "evidence/logs/gateway.log",
                    "final_outcome": "evidence/logs/gateway.log", "backend": "evidence/logs/backend.log"},
    }

def bucket_prediction(rows, capacity, refill):
    """Model a full bucket against the client's observed monotonic send offsets."""
    if not rows:
        return {"predicted": None, "observed": None, "matches": None}
    balance = capacity
    previous = rows[0]["started_monotonic"]
    predicted = None
    for index, row in enumerate(rows, 1):
        current = row["started_monotonic"]
        balance = min(capacity, balance + (current - previous) * refill)
        if balance < 1:
            predicted = index
            break
        balance -= 1
        previous = current
    observed = next((i for i,row in enumerate(rows, 1) if row["status"] == 429), None)
    return {"predicted": predicted, "observed": observed, "matches": predicted == observed}
