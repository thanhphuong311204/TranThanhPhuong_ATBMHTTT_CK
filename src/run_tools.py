import subprocess
import time
import json

def run_slither(sol_path: str, out_json: str, timeout: int = 30) -> dict:
    start = time.time()
    cmd = ["slither", sol_path, "--json", out_json]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return {"status": "ok", "time": time.time() - start, "returncode": proc.returncode}
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "time": timeout, "returncode": -1}

def run_mythril(sol_path: str, out_json: str, timeout: int = 120) -> dict:
    start = time.time()
    cmd = ["myth", "analyze", sol_path, "-o", "json", "--execution-timeout", str(timeout)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 10)
        with open(out_json, "w", encoding="utf-8") as f:
            f.write(proc.stdout)
        return {"status": "ok", "time": time.time() - start, "returncode": proc.returncode}
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "time": timeout, "returncode": -1}
