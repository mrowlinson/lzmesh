#!/usr/bin/env python3
"""M1X x0: bytes sanity — base(build/port_cli) vs trial(wt-x-tc2rework) vs m7 findings."""
import sys, json
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, sha8
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc"]
TRIAL = [R + "/tmp/wt-x-tc2rework/port/port_cli", "enc"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
rows = [json.loads(l) for l in open(R + "/tmp/verify-w/m7-full/findings.jsonl")]
print(f"{'cell':28s} {'o':>6s} {'b':>6s} {'t':>6s} {'bgap':>5s} {'tgap':>5s} {'bsha-ok?':>8s} dir")
for r in rows:
    fn = f"{r['input']}-{r['selector']}.bin"
    try:
        V = open(f"{VDIR}/{fn}", "rb").read()
    except FileNotFoundError:
        print(f"{fn:28s} MISSING"); continue
    sel = 'e' + r['selector'][-2:]  # 0xe09 -> e09
    ob = oenc(V, sel)
    pb = enc(BASE + [sel], V)
    tb = enc(TRIAL + [sel], V)
    bg, tg = len(pb) - len(ob), len(tb) - len(ob)
    ok = "OK" if sha8(pb) == r['p_sha'] and sha8(ob) == r['o_sha'] else "MISMATCH"
    d = "CONV" if abs(tg) < abs(bg) else ("DIV" if abs(tg) > abs(bg) else ("SAME" if tb == pb else "LAT"))
    print(f"{fn:28s} {len(ob):6d} {len(pb):6d} {len(tb):6d} {bg:5d} {tg:5d} {ok:>8s} {d}")
