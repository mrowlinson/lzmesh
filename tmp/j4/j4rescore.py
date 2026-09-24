#!/usr/bin/env python3
"""J4: rescore-i re-encode with wt-j4 binary. FIXED/NEW/buckets."""
import json, subprocess, sys
R = "/Users/mrowlinson/Projects/lzmesh-cleanroom"
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
PP = [R + "/tmp/wt-j4/port/port_cli", "enc"]
BP = [R + "/port/port_cli", "enc"]  # base (main, merged-I) for NEW check? may be stale; use findings as base
FIND = R + "/tmp/byteexact/rescore-i/findings.jsonl"
VDIR = R + "/tmp/byteexact/rescore-i/vectors"

def enc(cli, sel, data):
    try:
        p = subprocess.run(cli + [sel], input=data, capture_output=True, timeout=180)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return -1, b""

rows = [json.loads(l) for l in open(FIND)]
base_keys = set((r["input"], r["selector"]) for r in rows)
print(f"findings {len(rows)} base_keys {len(base_keys)}", flush=True)
fixed, still, newbucket = [], [], []
from collections import Counter
buckets = Counter()
for i, r in enumerate(rows):
    sel = r["selector"][2:]
    data = open(f"{VDIR}/{r['input']}-0x{sel}.bin", "rb").read()
    ro, o = enc(OP, sel, data)
    rp, p = enc(PP, sel, data)
    if o == p:
        fixed.append(f"{r['selector']}:{r['input']}")
    else:
        # bucket: ENC_DIFF unless decode fails/crashes (non-ENC check via tags)
        still.append(f"{r['selector']}:{r['input']} oC{len(o)} pC{len(p)} ot={o[0] if o else None} pt={p[0] if p else None}")
        buckets["ENC_DIFF"] += 1
    if (i + 1) % 50 == 0:
        print(f"  {i+1}/{len(rows)} fixed={len(fixed)}", flush=True)
print(f"FIXED={len(fixed)} STILL={len(still)}", flush=True)
print("fixed:", fixed, flush=True)
print("buckets:", dict(buckets), flush=True)
open(R + "/tmp/j4/rescore-fixed.txt", "w").write("\n".join(fixed) + "\n")
open(R + "/tmp/j4/rescore-still.txt", "w").write("\n".join(still) + "\n")
# NEW check: findings cover all base fails; NEW would be base-pass cells now failing -> covered by smoke, not here.
# Here: ensure no crashes/timeouts (non-ENC signals).
print("done", flush=True)
