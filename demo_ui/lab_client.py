"""Execute fixed lab requests from inside sg-client."""
import json
import os
import sys
from time import monotonic
from uuid import uuid4

import httpx
from scripts.mint_token import mint

URL = "http://10.10.3.10:8000"
CASES = {
    "valid": ("valid", "GET", "/api/info"),
    "missing-token": (None, "GET", "/api/info"),
    "bad-signature": ("wrong-signature", "GET", "/api/info"),
    "expired-token": ("expired", "GET", "/api/info"),
    "wrong-audience": ("wrong-audience", "GET", "/api/info"),
    "insufficient-scope": ("insufficient-scope", "GET", "/api/info"),
    "oversized-body": ("valid", "POST", "/api/echo"),
    "wrong-content-type": ("valid", "POST", "/api/echo"),
    "request-burst": ("valid", "GET", "/api/info"),
    "repeated-violations": (None, "GET", "/api/info"),
}
SECRET = os.environ["SENTINELGATE_JWT_SECRET"]

def client(address):
    return httpx.Client(transport=httpx.HTTPTransport(local_address=address), timeout=5, trust_env=False)

def monitor(*names):
    headers = {"Authorization": f"Bearer {mint('monitor', SECRET)}"}
    with client("10.10.1.250") as session:
        values = {}
        for name in names:
            response = session.get(f"{URL}/monitor/{name}", headers=headers)
            response.raise_for_status()
            values[name] = response.json()
        return values

def send(session, case, address):
    variant, method, path = CASES[case]
    request_id = uuid4().hex
    headers = {"X-Request-ID": request_id}
    if variant:
        headers["Authorization"] = f"Bearer {mint(variant, SECRET)}"
    content = None
    if case == "oversized-body":
        cap = int(os.getenv("SG_MAX_BODY_BYTES", "65536"))
        content = json.dumps({"value": "a" * (cap + 1)})
        headers["Content-Type"] = "application/json"
    if case == "wrong-content-type":
        content = "example"
        headers["Content-Type"] = "text/plain"
    started = monotonic()
    response = session.request(method, URL + path, headers=headers, content=content)
    latency = (monotonic() - started) * 1000
    try:
        data = response.json()
    except ValueError:
        data = {}
    return {"request_id": request_id, "client_ip": address, "method": method, "path": path,
            "credential": "[masked]" if variant else "none", "status": response.status_code,
            "reason": data.get("error"), "latency_ms": round(latency, 2),
            "peer_host": data.get("peer_host"), "x_forwarded_for": data.get("x_forwarded_for")}

def run(case, address):
    before = next((row for row in monitor("ips")["ips"]["ips"] if row["ip"] == address), None)
    with client(address) as session:
        history = []
        limit = 60 if case in {"request-burst", "repeated-violations"} else 1
        for _ in range(limit):
            result = send(session, case, address)
            history.append(result)
            if (case == "request-burst" and result["status"] == 429) or (
                case == "repeated-violations" and result["reason"] == "banned"
            ):
                break
    result = history[-1]
    telemetry = monitor("events", "ips")
    event = next((row for row in telemetry["events"]["events"] if row["request_id"] == result["request_id"]), None)
    after = next((row for row in telemetry["ips"]["ips"] if row["ip"] == address), None)
    if event:
        result["reason"] = event["reason"]
    result["score_before"] = before["score"] if before else None
    result["score_after"] = event["score_after"] if event else None
    result["ban_remaining"] = after["ban_remaining"] if after else None
    result["requests_sent"] = len(history)
    return result

if __name__ == "__main__":
    if sys.argv[1] == "monitor":
        print(json.dumps(monitor("summary", "ips", "events")))
    else:
        print(json.dumps(run(sys.argv[1], sys.argv[2])))

