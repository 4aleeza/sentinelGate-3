"""Run predefined feature samples inside the isolated client namespace."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import nullcontext
from datetime import datetime, timezone
from pathlib import Path
from threading import Barrier
from time import monotonic, sleep
from uuid import uuid4
import json
import os
import sys

import httpx
import jwt
from scripts.mint_token import mint
from .lab_client import URL, client, monitor
from .feature_records import FEATURES, bucket_prediction

ROOT = Path(__file__).resolve().parents[1]
CASE_FILE = ROOT / "tests/security_cases.json"
CASE_IDS = ("SC-01", "SC-02", "SC-03", "SC-04", "SC-05", "SC-06", "SC-07", "SC-09", "SC-10")
CASE_DATA = {row["id"]: row["request"] for row in json.loads(CASE_FILE.read_text()) if row["id"] in CASE_IDS}
SECRET = os.environ["SENTINELGATE_JWT_SECRET"]

def utc():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")

def safe_headers(headers):
    return {key: "[masked]" if key.lower() in {"authorization","cookie","set-cookie"} else value
            for key,value in headers.items()}

def inspect_token(token):
    if not token:
        return None
    return {"header": jwt.get_unverified_header(token),
            "payload": jwt.decode(token, options={"verify_signature": False}),
            "signature": "[masked]"}

def sample(case_id, address, slow=False, barrier=None, connection=None):
    case = CASE_DATA[case_id]
    variant = case["headers"].get("authorization")
    token = mint(variant, SECRET) if variant else None
    request_id = uuid4().hex
    headers = {"X-Request-ID":request_id}
    if token:
        headers["Authorization"] = "Bearer " + token
    content_type = case["headers"].get("content-type")
    if content_type:
        headers["Content-Type"] = content_type
    body = case["body"]
    if isinstance(body,dict):
        body = (body["repeat"] * body["count"]).encode()
    path = "/api/slow?ms=200" if slow else case["path"]
    with (nullcontext(connection) if connection is not None else client(address)) as session:
        request = session.build_request(case["method"],URL+path,headers=headers,content=body)
        if barrier:
            barrier.wait(timeout=5)
        sent, started = utc(), monotonic()
        response = session.send(request)
        received, finished = utc(), monotonic()
        try:
            response_body = response.json()
        except ValueError:
            response_body = response.text
        stream = response.extensions.get("network_stream")
        socket = stream.get_extra_info("socket") if stream else None
        return {
            "request_id":request_id, "case":case_id, "address":address, "sent":sent, "received":received,
            "started_monotonic":started, "finished_monotonic":finished, "latency_ms":(finished-started)*1000,
            "request_line":f"{request.method} {path}", "request_headers":safe_headers(request.headers),
            "request_body_bytes":len(request.content), "status":response.status_code,
            "response_headers":safe_headers(response.headers), "response_body":response_body,
            "token":inspect_token(token), "socket":socket.getsockname() if socket else None,
            "destination":socket.getpeername() if socket else None
        }

def burst(address, case="SC-01", stop=429, limit=32):
    rows = []
    with client(address) as connection:
        for _ in range(limit):
            row = sample(case,address,connection=connection)
            rows.append(row)
            if row["status"] == stop:
                break
    return rows

def state():
    return monitor("summary","ips")

def lookup(snapshot, address):
    return next((row for row in snapshot["ips"]["ips"] if row["ip"]==address),None)

def until_expiry(address):
    points = []
    deadline = monotonic() + 25
    while monotonic() < deadline:
        current = lookup(monitor("ips"),address)
        points.append({"timestamp":utc(),"state":current})
        if not current or not current["ban_remaining"]:
            return points
        sleep(1)
    return points

def run(feature, a, b):
    if feature not in FEATURES:
        raise ValueError("Unknown feature")
    before = state()
    thresholds = before["summary"]["thresholds"]
    rows, metrics = [], {}
    if feature == "f1":
        rows.append(sample("SC-01",a))
        barrier = Barrier(10)
        with ThreadPoolExecutor(max_workers=10) as pool:
            batch = list(pool.map(lambda _: sample("SC-01",a,slow=True,barrier=barrier),range(10)))
        rows.extend(sorted(batch,key=lambda row:row["started_monotonic"]))
        metrics["concurrent"] = {
            "request_ids":[row["request_id"] for row in batch],
            "wall_ms":(max(row["finished_monotonic"] for row in batch)-min(row["started_monotonic"] for row in batch))*1000,
            "sum_latency_ms":sum(row["latency_ms"] for row in batch),
        }
    elif feature == "f2":
        for index, key in enumerate(CASE_IDS[:7]):
            rows.append(sample(key,a if index < 4 else b))
    elif feature == "f3":
        while True:
            row = sample("SC-04",b)
            rows.append(row)
            ip = lookup(monitor("ips"),b)
            if ip and ip["tier"] != "normal" or len(rows) >= 4:
                break
        sleep(max(0,thresholds["bucket_capacity"]/thresholds["bucket_refill_per_second"]))
        clean = burst(a)
        elevated = burst(b)
        rows.extend(clean+elevated)
        for label,items,factor in (("clean",clean,1),("elevated",elevated,thresholds["elevated_factor"])):
            metrics[label] = {**bucket_prediction(items,thresholds["bucket_capacity"]*factor,thresholds["bucket_refill_per_second"]*factor),
                              "source":items[0]["address"],
                              "retry_after":next((row["response_headers"].get("retry-after") for row in items if row["status"]==429),None)}
    elif feature == "f4":
        rows = [sample("SC-09",a),sample("SC-10",b)]
    elif feature == "f5":
        points = []
        for key in ("SC-04","SC-01","SC-04","SC-01","SC-04"):
            rows.append(sample("SC-01",a))
            rows.append(sample(key,b))
            points.append({"timestamp":utc(),"clients":monitor("ips")["ips"]["ips"]})
            sleep(1)
        for _ in range(4):
            points.append({"timestamp":utc(),"clients":monitor("ips")["ips"]["ips"]})
            sleep(1)
        metrics["score_samples"] = points
    elif feature in {"f6","f7"}:
        rows = burst(a,"SC-04",stop=403,limit=16)
        if feature=="f7":
            rows.append(sample("SC-01",a))
            metrics["expiry_samples"] = until_expiry(a)
            rows.append(sample("SC-01",a))
    elif feature == "f8":
        samples = []
        for i,key in enumerate(("SC-01","SC-02","SC-03","SC-01","SC-07","SC-01")):
            rows.append(sample(key,a if i%2==0 else b))
            samples.append({"timestamp":utc(),"monitor":state()})
            sleep(.35)
        metrics["monitor_samples"] = samples
    else:
        def steady():
            output=[]
            for _ in range(12):
                output.append(sample("SC-01",a))
                sleep(.25)
            return output
        with ThreadPoolExecutor(max_workers=2) as pool:
            legitimate=pool.submit(steady)
            abusive=burst(b)
            sleep(.3)
            abusive.extend(burst(b,"SC-04",stop=403,limit=20))
            rows=legitimate.result()+abusive
        metrics["clients"]={label:{"source":address,"statuses":{str(status):sum(r["status"]==status for r in rows if r["address"]==address)
                  for status in sorted({r["status"] for r in rows if r["address"]==address})}}
                  for label,address in (("legitimate",a),("abusive",b))}
    return {"before":before,"after":state(),"clients":[a,b],"metrics":metrics,
            "requests":sorted(rows,key=lambda row:row["started_monotonic"])}

if __name__ == "__main__":
    print(json.dumps(run(*sys.argv[1:])))
