"""Local, fixed-command controller for the isolated SentinelGate lab."""
from pathlib import Path
import json
import csv
import hashlib
import os
import re
from threading import Lock
from datetime import datetime, timezone
import subprocess
import time

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse

BASE = Path(__file__).resolve().parent
STATE = Path("/run/sentinelgate")
START = time.monotonic()
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
@app.middleware("http")
async def local_requests(request: Request, call_next):
    host = request.headers.get("host")
    if host not in {"127.0.0.1:8088", "localhost:8088"}:
        return JSONResponse({"detail": "Invalid host"}, 403)
    origin = request.headers.get("origin")
    if origin and origin != "http://" + host:
        return JSONResponse({"detail": "Invalid origin"}, 403)
    if request.method == "POST" and (request.headers.get("content-length", "0") != "0" or
                                     "transfer-encoding" in request.headers):
        return JSONResponse({"detail": "This endpoint does not accept a request body"}, 413)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response

CLIENT = ("ip", "netns", "exec", "sg-client")
VERIFY = {
    "addresses": (*CLIENT, "ip", "-br", "addr"),
    "routes": (*CLIENT, "ip", "route"),
    "gateway-route": (*CLIENT, "traceroute", "-n", "-q", "1", "-w", "2", "10.10.3.10"),
    "backend-isolation": (*CLIENT, "ping", "-c", "1", "-W", "2", "10.10.4.10"),
    **{name: ("ip", "netns", "exec", namespace, "sysctl", "net.ipv4.ip_forward")
       for name, namespace in (("client-forwarding", "sg-client"), ("r1-forwarding", "sg-r1"),
                               ("r2-forwarding", "sg-r2"), ("gateway-forwarding", "sg-gateway"),
                               ("backend-forwarding", "sg-backend"))},
}

def run(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=10, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise HTTPException(503, str(exc)) from exc
    return {"command": list(command), "exit_code": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr}

@app.get("/api/state")
def state():
    checklist = STATE / "checklist"
    checks = {}
    if checklist.exists():
        for line in checklist.read_text().splitlines():
            timestamp, label, outcome = line.split("\t")
            checks[label] = {"timestamp": timestamp, "outcome": outcome}
    return {"mode": "LIVE", "uptime_seconds": int(time.monotonic() - START),
            "ready": (STATE / "ready").exists(), "checks": checks}

@app.get("/api/verify/{name}")
def verify(name: str):
    if name not in VERIFY:
        raise HTTPException(404, "Unknown verification check")
    if not (STATE / "ready").exists():
        raise HTTPException(503, "Lab is not ready")
    return run(VERIFY[name])

@app.get("/api/evidence")
def evidence():
    path = BASE / "data/evidence_snapshot.json"
    if not path.is_file():
        raise HTTPException(503, "Evidence snapshot is not ready")
    return json.loads(path.read_text(encoding="utf-8"))

@app.get("/")
def index():
    return FileResponse(BASE / "index.html")

# All browser inputs select predefined operations.
SCENARIOS = {
    "valid": "Valid request", "missing-token": "Missing token", "bad-signature": "Bad signature",
    "expired-token": "Expired token", "wrong-audience": "Wrong audience", "insufficient-scope": "Insufficient scope",
    "oversized-body": "Oversized body", "wrong-content-type": "Wrong content type",
    "request-burst": "Request burst", "repeated-violations": "Repeated violations",
}
CASE_FILE = BASE.parent / "tests/security_cases.json"
ADDRESSES = tuple(dict.fromkeys(case["source_ip"] for case in json.loads(CASE_FILE.read_text())))
POOL = iter(())
ACTION_LOCK = Lock()

def next_source():
    global POOL
    address = next(POOL, None)
    if address is None:
        POOL = iter(ADDRESSES)
        address = next(POOL)
    return address

def namespace_json(*arguments):
    try:
        process = subprocess.run((*CLIENT, "python", "-m", "demo_ui.lab_client", *arguments),
                                 capture_output=True, text=True, timeout=15, check=False)
        if process.returncode:
            error = process.stderr.strip().splitlines()
            message = error[-1] if error else "No error details"
            secret = os.getenv("SENTINELGATE_JWT_SECRET", "")
            if secret:
                message = message.replace(secret, "[masked]")
            message = re.sub(r"[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+", "[masked]", message)
            raise HTTPException(503, message)
        return json.loads(process.stdout)
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        raise HTTPException(503, "The lab request did not return a valid response") from exc

def backend_reached(request_id, backend_log, gateway_log):
    for line in reversed(backend_log.splitlines()):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("request_id") == request_id:
            return True
    for line in reversed(gateway_log.splitlines()):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("event") == "final_outcome" and event.get("request_id") == request_id:
            return {"ok": True, "not_forwarded": False}.get(event.get("upstream_result"))
    return None

def read_log(name):
    path = BASE.parent / "evidence/logs" / name
    return path.read_text(encoding="utf-8") if path.exists() else ""

@app.get("/api/scenarios")
def scenarios():
    return SCENARIOS

@app.post("/api/scenario/{name}")
def scenario(name: str):
    if name not in SCENARIOS:
        raise HTTPException(404, "Unknown scenario")
    with ACTION_LOCK:
        result = namespace_json(name, next_source())
        result["backend_reached"] = backend_reached(result["request_id"], read_log("backend.log"), read_log("gateway.log"))
        record(name, result)
    return result

@app.get("/api/monitor")
def monitoring():
    return namespace_json("monitor")

@app.post("/api/reset")
def reset():
    with ACTION_LOCK:
        for script in ("scripts/stage2_down.sh", "scripts/stage2_up.sh"):
            result = run(("bash", script))
            if result["exit_code"]:
                raise HTTPException(503, "Gateway restart failed. See container startup and service logs.")
    return {"reset": True}

ROOT = BASE.parent
SESSION_PATH = ROOT / "evidence/demo" / f"session_{datetime.now(timezone.utc):%Y%m%dT%H%M%S.%fZ}.json"
SESSION = {"timestamp": datetime.now(timezone.utc).isoformat(), "scenarios": {}}

def record(name, result):
    SESSION["scenarios"].setdefault(name, []).append(result)
    temporary = SESSION_PATH.with_suffix(".tmp")
    temporary.write_text(json.dumps(SESSION, indent=2) + "\n", encoding="utf-8")
    temporary.replace(SESSION_PATH)

def check_manifest(manifest, base):
    results = []
    with manifest.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            file = (base / row["file"]).resolve()
            roots = ((ROOT / "evidence").resolve(), Path("/source/evidence").resolve())
            if not any(file.is_relative_to(root) for root in roots):
                results.append({"file": row["file"], "status": "invalid path"})
                continue
            if file.is_file():
                with file.open("rb") as source:
                    digest = hashlib.file_digest(source, "sha256").hexdigest()
                status = "match" if digest == row["sha256"].lower() else "mismatch"
            else:
                status = "missing"
            # Display a filename only; never provide a capture download route.
            results.append({"file": row["file"], "status": status})
    return results

@app.get("/api/integrity")
def integrity():
    captured = ROOT / "evidence/captures/stage5/MANIFEST.csv"
    runs = ROOT / "evidence/experiments/stage6-fast"
    names = {row["run"] for row in csv.DictReader((ROOT / "results/per_run.csv").read_text().splitlines())}
    checks = [(captured, ROOT)] + [(runs / name / "MANIFEST.csv", runs / name) for name in sorted(names)]
    return [{"manifest": path.relative_to(ROOT).as_posix(), "files": check_manifest(path, base) if path.is_file() else None}
            for path, base in checks]

@app.get("/api/documents/{name}")
def document(name: str):
    filename = {"ai-disclosure": "ai_use_disclosure.md", "contributions": "claims_check.md"}.get(name)
    if filename is None:
        raise HTTPException(404, "Unknown document")
    return FileResponse(ROOT / "docs" / filename, media_type="text/plain")



from .feature_records import FEATURES, correlate, records_by_id
from .feature_wire import capture, request_frames

@app.get("/api/features")
def feature_catalog():
    return FEATURES

@app.post("/api/features/{name}")
def run_feature(name: str):
    if name not in FEATURES:
        raise HTTPException(404, "Unknown feature")
    if not (STATE / "ready").exists():
        raise HTTPException(503, "Lab is not ready")
    with ACTION_LOCK:
        started = datetime.now(timezone.utc)
        tag = started.strftime("%Y%m%dT%H%M%S.%fZ")
        directory = ROOT / "evidence/demo"
        directory.mkdir(exist_ok=True)
        output = directory / f"feature_{name}_{tag}.json"
        addresses = (next_source(), next_source())
        with capture(directory / output.stem, name in {"f1","f7"}) as captures:
            try:
                result = subprocess.run((*CLIENT,"python","-m","demo_ui.feature_client",name,*addresses),
                                        timeout=43,capture_output=True,text=True,check=False)
                result.check_returncode()
                data = json.loads(result.stdout)
            except (OSError, ValueError, subprocess.SubprocessError) as error:
                raise HTTPException(503, "The fixed feature run did not complete. Check service logs.") from error
        gateway = records_by_id(read_log("gateway.log"))
        backend = records_by_id(read_log("backend.log"))
        exchanges = [correlate(row,gateway,backend) for row in data.pop("requests")]
        if captures and exchanges:
            selected = [exchanges[0]] if name == "f1" else [exchange for exchange in exchanges
                if exchange["client"]["case"] == "SC-01"]
            for exchange in selected:
                exchange["wire"] = {point: {"source": file.relative_to(ROOT).as_posix(),
                                     "frames": request_frames(file,exchange["request_id"])}
                                    for point,file in captures.items()}
        if name == "f8":
            before,after = data["before"]["summary"],data["after"]["summary"]
            relevant = [entry for bucket in gateway.values() for entry in bucket if "decision" in entry]
            logged = {key: sum(row.get("decision")==value and row.get("timestamp","") >= before["start_time"]
                       for row in relevant) for key,value in (("allowed","allow"),("rejected","reject"))}
            data["metrics"]["counter_reconciliation"] = {
                "monitor_cumulative": {key:after[key] for key in logged},
                "structured_decisions_cumulative": logged,
                "matches": {key:after[key]==value for key,value in logged.items()},
                "note":"Inclusive counters may be sampled at different instants.",
            }
        record = {"id":name,"timestamp":started.isoformat(),"mode":"LIVE","exchanges":exchanges,**data}
        encoded = json.dumps(record,indent=2) + "\n"
        secret = os.getenv("SENTINELGATE_JWT_SECRET")
        if (secret and secret in encoded) or re.search(r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]*",encoded):
            raise HTTPException(500, "A credential-shaped value was removed from display by withholding the record.")
        temporary = output.with_suffix(".tmp")
        temporary.write_text(encoded,encoding="utf-8")
        temporary.replace(output)
        return record
