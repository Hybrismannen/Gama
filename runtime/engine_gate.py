"""Fail-closed bounded engine execution; preserve logs on failure."""
import re
import subprocess
from pathlib import Path

ERROR = re.compile(r"NullPointerException|Runtime error|Java error:|GamaRuntimeException|Exception in thread|compilation error|An error has occurred|StackOverflowError|OutOfMemoryError", re.I)

def validate_log(text, returncode):
    if returncode or ERROR.search(text):
        raise RuntimeError("Engine execution failed; inspect preserved engine logs")
    # Known upstream launcher warning is not silently discarded.
    return {"status": "PASS_KNOWN_LAUNCHER_WARNING" if "mkdir: missing operand" in text else "PASS", "returncode": returncode}

def run_engine(cmd, work, timeout):
    work=Path(work)
    log=work/"engine.log"
    with log.open("w",encoding="utf-8") as stream:
        result=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT,text=True,timeout=timeout)
    text=log.read_text(errors="replace")
    print(text)
    # GAMA can log exceptions to per-simulation console outputs rather than stdout.
    for p in (work/"raw").rglob("console-outputs*.txt"):
        text += "\n" + p.read_text(errors="replace")
    return validate_log(text,result.returncode)
