"""Strict candidate contract for bounded synthetic reference only; no authority grant."""
import math
import re

def validate_reference(config):
    if not isinstance(config, dict) or set(config) != {"id","population","capacities","demand_probability","seeds","steps","scope"}:
        raise ValueError("unexpected reference fields")
    if config["scope"] != "SYNTHETIC_DEVELOPMENT_ONLY" or config["id"] != "synthetic-service-capacity":
        raise ValueError("unsupported experiment")
    def integer(x, lo, hi):
        return type(x) is int and lo <= x <= hi
    def series(x, lo, hi):
        return isinstance(x,list) and 1 <= len(x) <= 4 and all(integer(v,lo,hi) for v in x) and len(set(x)) == len(x)
    p=config["demand_probability"]
    if not integer(config["population"],1,10000) or not integer(config["steps"],1,100):
        raise ValueError("population or horizon outside budget")
    if type(p) not in (int,float) or not math.isfinite(p) or not 0 <= p <= 1:
        raise ValueError("invalid probability")
    if not series(config["capacities"],0,10000) or not series(config["seeds"],0,2147483647):
        raise ValueError("invalid or duplicate capacities/seeds")
    return {"runs":2*len(config["capacities"])*len(config["seeds"]), "cycles":2*len(config["capacities"])*len(config["seeds"])*config["steps"]}

def validate_run_label(label):
    if not isinstance(label,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",label):
        raise ValueError("unsafe run label")
    return label
