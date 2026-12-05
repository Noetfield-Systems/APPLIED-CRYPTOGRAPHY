"""Bounded specialist reference instrument. Local explicit inputs only."""
import json
import sys
from pathlib import Path

def analyze(data):
    for k in ("revision","platform","algorithm"):
        if not isinstance(data[k],str) or not data[k].strip(): raise ValueError("provenance required")
    s=sorted(data["samples_ns"]); p=data["vectors_passed"]; t=data["vectors_total"]
    if not s or any(type(x) is not int or x<=0 for x in s) or type(p) is not int or type(t) is not int or not 0<=p<=t or t<=0: raise ValueError("invalid samples or vectors")
    def nearest_rank(percent): return s[(len(s)*percent+99)//100-1]
    return {"count":len(s),"p50_ns":nearest_rank(50),"p95_ns":nearest_rank(95),"vectors_all_reported_passed":p==t,"provenance":{k:data[k] for k in ("revision","platform","algorithm")},"independently_verified":False}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    result=analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(json.dumps(result,indent=2,sort_keys=True))
