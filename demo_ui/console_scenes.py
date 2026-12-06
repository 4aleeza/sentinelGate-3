"""Build scene definitions and safe frame data from checked-in text exports."""
import csv
import re
from decimal import Decimal
from pathlib import Path

REPLAY = "Replay of recorded capture"
ILLUSTRATION = "Illustration"
NODES = ("Client", "R1", "R2", "Gateway", "Backend")
FIELDS = {
    "frame.number": "frame", "ip.src": "source", "ip.dst": "destination", "ip.ttl": "ttl",
    "tcp.srcport": "sourcePort", "tcp.dstport": "destinationPort", "tcp.flags.str": "flags",
    "http.request.method": "method", "http.response.code": "status", "icmp.type": "icmpType",
    "icmp.code": "icmpCode",
}

def read_frames(path):
    if not path.is_file():
        return None, None
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    timestamp = next((line[5:] for line in lines if line.startswith("UTC: ")), None)
    start = next((i for i, line in enumerate(lines) if line.startswith("frame.number,")), len(lines))
    rows = list(csv.DictReader(lines[start:]))
    first = Decimal(rows[0]["frame.time_epoch"]) if rows else None
    frames = []
    for row in rows:
        frame = {label: row[key] for key, label in FIELDS.items() if row.get(key)}
        frame["relativeMs"] = str((Decimal(row["frame.time_epoch"]) - first) * 1000)
        if row.get("http.request.uri") in {"/api/info", "/api/echo", "/health"}:
            frame["path"] = row["http.request.uri"]
        for header, label in (("X-Request-ID", "requestId"), ("X-Forwarded-For", "forwardedFor")):
            match = re.search(rf"{header}:\s*([A-Za-z0-9.\-]+)", row.get("http.request.line") or "", re.I)
            if match:
                frame[label] = match.group(1)
        frames.append(frame)
    return timestamp, frames

def step(node, caption, frame=None, match=None, tone="info", **state):
    item = {"node": node, "caption": caption, "tone": tone, "duration": 1250, **state}
    if frame:
        item["frame"] = {"key": frame, "match": match}
    return item

def scene(title, badge, steps, sources=()):
    return {"title": title, "badge": badge, "nodes": NODES,
            "links": tuple(zip(NODES, NODES[1:])), "steps": steps, "sources": sources}

def build(root, packet_path):
    data = {}
    points = {"01": (1, 2, 3, 4), "03": (1, 3, 4), "04": (1, 3, 4), "05": (1, 3, 4), "09": (1, 2, 3, 4)}
    for case, captures in points.items():
        for point in captures:
            relative = f"{packet_path}/P-{case}/P{point}_summary.csv"
            timestamp, frames = read_frames(root / relative)
            data[f"frames_{case}_{point}"] = {"source": relative, "timestamp": timestamp, "value": frames}
        if case in {"03", "04", "05"}:
            relative = f"{packet_path}/P-{case}/client.txt"
            source = root / relative
            text = source.read_text(encoding="utf-8") if source.exists() else ""
            reason = re.search(r'"error"\s*:\s*"([a-z_]+)"', text)
            stamp = re.search(r"^UTC: (.+)$", text, re.M)
            data[f"reason_{case}"] = {"source": relative, "timestamp": stamp.group(1) if stamp else None,
                                    "value": reason.group(1) if reason else None}
    summary_path = "evidence/logs/stage4_summary.json"
    summary_file = root / summary_path
    import json
    if summary_file.is_file():
        import datetime
        summary = json.loads(summary_file.read_text(encoding="utf-8"))
        when = datetime.datetime.fromtimestamp(summary_file.stat().st_mtime, datetime.timezone.utc).isoformat()
        data["control_thresholds"] = {"source": summary_path, "timestamp": when, "value": summary.get("thresholds")}
    else:
        data["control_thresholds"] = {"source": summary_path, "timestamp": None, "value": None}
    route = [
        step("Client","The client sends the API request.","frames_01_1","method"),
        step("R1","The first router forwards the request.","frames_01_2","method"),
        step("R2","The second router forwards the request to the gateway.","frames_01_3","method"),
    ]
    a = [
        step("Client","The client starts the TCP handshake.","frames_01_1","syn"),
        step("Gateway","The gateway acknowledges the connection.","frames_01_1","synAck"),
        step("Client","The client completes the handshake.","frames_01_1","ack"),
        *route,
        *[step("Gateway","The request passes this illustrated check.",tone="allowed",checkLabel=label)
          for label in ('Ban', 'Rate', 'Request structure', 'Token and permissions', 'Forward')],
        step("Gateway","The gateway accepts the recorded request.","frames_01_3","method",tone="allowed"),
        step("Gateway","The gateway starts a separate backend handshake.","frames_01_4","syn",tone="allowed"),
        step("Backend","The backend acknowledges the new connection.","frames_01_4","synAck",tone="allowed"),
        step("Gateway","The gateway completes its own handshake.","frames_01_4","ack",tone="allowed"),
        step("Backend","The gateway forwards the request with the same request ID.","frames_01_4","method",tone="allowed"),
        step("Gateway","The backend returns an HTTP response.","frames_01_4","status",tone="allowed"),
        step("Client","The gateway sends the response back to the client.","frames_01_1","status",tone="allowed"),
    ]
    scenes = {
        "end-to-end": scene("One request, end to end",REPLAY,a,tuple(f"frames_01_{i}" for i in range(1,5))),
        "proxy": scene("Why the backend sees the gateway",REPLAY,[
            route[0], step("Gateway","The client connection ends at the gateway.","frames_01_3","method"),
            step("Backend","A new connection carries the original client address in X-Forwarded-For.","frames_01_4","method",tone="allowed")
        ],("frames_01_1","frames_01_3","frames_01_4")),
        "direct": scene("Can the client reach the backend directly?",REPLAY,[
            step("Client","The client attempts a direct connection.","frames_09_1","syn"),
            step("R1","The first router has no route to the backend.", "frames_09_1","unreachable",tone="rejected"),
            step("Client","The router returns an ICMP destination-unreachable message.","frames_09_1","unreachable",tone="info")
        ],tuple(f"frames_09_{i}" for i in range(1,5))),
        "ban": scene("Too many requests, then a ban",ILLUSTRATION,[
            step("Client","The client begins sending a burst.", gauge="Available", bind=["control_thresholds","bucket_capacity"]),
            step("Gateway","Each request consumes a token.", gauge="Falling"),
            step("Gateway","The bucket empties. The gateway responds with a rate-limit status and a Retry-After header.",tone="limited", gauge="Empty"),
            step("Gateway","Repeated violations raise the risk score.",bind=["control_thresholds","ban_threshold"]),
            step("Gateway","The client is temporarily banned.",tone="rejected",bind=["control_thresholds","ban_base_seconds"]),
            step("Gateway","The ban expires and the client returns at its probation score.",bind=["control_thresholds","probation_score"]),
            step("Backend","A valid request can pass again.",tone="allowed")
        ],("control_thresholds",)),
        "loss": scene("What packet loss does",ILLUSTRATION,[
            step("Client","The client starts a request."),
            step("R1","A packet leaves the first router."),
            step("R2","A packet is lost on the link between the routers.",tone="dropped"),
            step("R1","TCP waits for a response before retransmitting.", gauge="Waiting for timeout"),
            step("R2","TCP sends a fresh copy of the missing packet.",tone="allowed"),
            step("Backend","The recovered request completes after extra delay.",tone="allowed")
        ],("summary","runs")),
        "architecture": scene("A request across the lab",ILLUSTRATION,[
            step("Client","The client starts a request."), step("R1","The first router passes it on."),
            step("R2","The second router delivers it to the gateway."),
            step("Gateway","SentinelGate checks the request."),
            step("Backend","The backend receives the accepted request.",tone="allowed")
        ]),
        "pipeline": scene("One request, five checks",ILLUSTRATION,[
            step("Gateway",caption,check=index,tone="allowed") for index,caption in enumerate((
                "Check whether the client is temporarily banned.",
                "Apply the request-rate limit before doing more work.",
                "Validate the request structure before checking credentials.",
                "Check the token and permissions before talking to the server.",
                "Forward the request only after it passes the earlier checks."
            ))
        ],("control_thresholds",))
    }
    for case in ("03","04","05"):
        scenes[f"reject-{case}"] = scene("Blocked at the gateway",REPLAY,[
            step("Client","The client sends a request.",f"frames_{case}_1","method"),
            step("R1","The first router forwards it."),
            step("R2","The second router forwards it to SentinelGate."),
            step("Gateway","The token or its permissions fail the gateway check.",f"frames_{case}_3","method","rejected",bind=[f"reason_{case}"],checkLabel="Token and permissions"),
            step("Client","The gateway returns the rejection. The backend capture shows no request.",f"frames_{case}_1","status","rejected")
        ],(f"frames_{case}_1",f"frames_{case}_3",f"frames_{case}_4",f"reason_{case}"))
    data["scenes"] = {"source":None,"timestamp":None,"value":scenes}
    return data
