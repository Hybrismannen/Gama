"""Fail-closed bounded engine execution; retain failure receipts."""
import json
import re
import subprocess
from pathlib import Path

ERROR = re.compile(r"NullPointerException|ConcurrentModificationException|Runtime error|Java error:|GamaRuntimeException|Exception in thread|compilation error|An error has occurred|StackOverflowError|OutOfMemoryError", re.I)

def validate_log(text, returncode):
    if returncode or ERROR.search(text):
        raise RuntimeError("Engine execution failed; inspect preserved engine logs")
    return {"status": "PASS_KNOWN_LAUNCHER_WARNING" if "mkdir: missing operand" in text else "PASS", "returncode": returncode}

def run_engine(cmd, work, timeout):
    work = Path(work)
    log = work / "engine.log"
    receipt = work / "engine-verification.json"
    try:
        with log.open("w", encoding="utf-8") as stream:
            result = subprocess.run(cmd, stdout=stream, stderr=subprocess.STDOUT, text=True, timeout=timeout)
        text = log.read_text(errors="replace")
        for p in sorted((work / "raw").rglob("console-outputs*.txt")):
            text += "\n" + p.read_text(errors="replace")
        print(text)
        gate = validate_log(text, result.returncode)
    except (subprocess.TimeoutExpired, OSError, RuntimeError) as exc:
        receipt.write_text(json.dumps({"status":"FAIL","reason":type(exc).__name__,"returncode":getattr(locals().get("result"),"returncode",None)},indent=2)+"\n")
        raise
    receipt.write_text(json.dumps(gate,indent=2)+"\n")
    return gate
