"""Local specialist evidence analysis."""
import json,sys
from pathlib import Path
def evaluate(d):
    vectors=d["vectors"]; runs=d["observed"]
    for k in ("revision","vector_revision","algorithm","platform","operation"):
        if not isinstance(d[k],str) or not d[k].strip(): raise ValueError("provenance required")
    expected={}
    for r in vectors:
        if not r["id"] or r["id"] in expected or r["expected"] not in ("accept","reject"): raise ValueError("invalid vector")
        expected[r["id"]]=r["expected"]
    if not expected: raise ValueError("empty corpus")
    observed={}
    for r in runs:
        if not r["id"] or r["id"] in observed or r["actual"] not in ("accept","reject","error"): raise ValueError("invalid observation")
        observed[r["id"]]=r["actual"]
    missing=sorted(set(expected)-set(observed)); extra=sorted(set(observed)-set(expected))
    bad=[{"id":k,"expected":expected[k],"actual":observed[k]} for k in sorted(set(expected)&set(observed)) if expected[k]!=observed[k]]
    return {"expected_count":len(expected),"missing":missing,"unexpected":extra,"mismatches":bad,"corpus_matches":not (missing or extra or bad),"independently_verified":False}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
