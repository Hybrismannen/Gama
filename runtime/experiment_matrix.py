"""Pure bounded experiment planning; no execution or authority."""
from itertools import product
from runtime.reference_contract import validate_reference

def plan(config):
    budget=validate_reference(config)
    cases=[{"id":str(i),"capacity":c,"seed":s,"replay":r}
           for i,(c,s,r) in enumerate(product(config["capacities"],config["seeds"],(0,1)))]
    return {"scope":config["scope"],"budget":budget,"cases":cases}

def coverage(requested,served):
    if type(requested) is not int or type(served) is not int or not 0 <= served <= requested:
        raise ValueError("invalid totals")
    return None if requested == 0 else served/requested
