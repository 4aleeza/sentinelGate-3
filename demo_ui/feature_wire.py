"""Private capture manager for two fixed interfaces in the lab."""
from contextlib import contextmanager
from pathlib import Path
import csv
import signal
import subprocess
from time import sleep

POINTS = {"inter_router": ("sg-r1","sg-r11"), "backend_link": ("sg-gateway","sg-g1")}
FIELDS = ("frame.number","frame.time_relative","ip.src","ip.dst","tcp.srcport","tcp.dstport",
          "ip.ttl","tcp.flags","tcp.stream","http.request.method","http.request.uri","http.response.code")

@contextmanager
def capture(directory, enabled):
    captures, processes = {}, []
    if enabled:
        directory.mkdir(mode=0o700)
    try:
        for name,(namespace,interface) in (POINTS.items() if enabled else ()):
            file = directory / (name + ".pcapng")
            process = subprocess.Popen(("ip","netns","exec",namespace,"dumpcap","-q","-i",interface,
                "-f","tcp port 8000 or tcp port 9000","-a","duration:24","-w",str(file)),
                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            processes.append(process)
            captures[name] = file
        for attempt in range(20):
            if all(file.exists() and file.stat().st_size for file in captures.values()):
                break
            sleep(.1)
        yield captures
    finally:
        for process in processes:
            if process.poll() is None:
                process.send_signal(signal.SIGINT)
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()

def request_frames(file, request_id):
    """Filter by the known request ID without exporting request header lines."""
    if not file.is_file():
        return None
    command = ["tshark","-r",str(file),"-d","tcp.port==8000,http","-d","tcp.port==9000,http",
               "-Y",f'http.request.line contains "{request_id}"',"-T","fields","-E","header=y","-E","separator=,","-E","quote=d"]
    for field in FIELDS:
        command.extend(("-e",field))
    result = subprocess.run(command,capture_output=True,text=True,timeout=10,check=False)
    if result.returncode:
        return None
    return list(csv.DictReader(result.stdout.splitlines()))
