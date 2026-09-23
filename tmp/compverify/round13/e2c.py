#!/usr/bin/env python3
"""COMP-VERIFY round11 E2c proof (M27/u26). Black-box stdio only.
PRE = R10 frozen port_cli, POST = R11 frozen port_cli, ORACLE live.
Witnesses (GAPLOG-u26 Task 3 + merge-T5b pins) x e01/e05/e09 + 6x6:
F1 n29 RAW35, F2 4x8 n32 RAW38, F3 n24 RAW30, F4 n33 RAW39,
F6 n33 KEPT COMP27, F5 n39 RAW45 (expect E2b->E1 NONIDENT), 6x6 n36 RAW42.
Sweep e05: k=2 3..20, k=3 3..10, k=4 3..8 (2132 cells): every flip must
have r_last<10 + n in 24..37 + post==oracle==RAW ident.
Exit 0 always; verdict in E2C.txt."""
import json, os, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round10/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round13/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run_cli(cli, op, sel, data, dec_size=None, timeout=60):
    env = dict(os.environ)
    if dec_size is not None:
        env["DECODE_SIZE"] = str(dec_size)
    try:
        p = subprocess.run([cli, op, sel], input=data, capture_output=True,
                           env=env, timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return ("TIMEOUT", b"")

def tag_of(enc, rc):
    if rc != 0:
        return f"exit-{rc}"
    if not enc:
        return "EMPTY"
    return {0x00: "RAW", 0x01: "COMP", 0xFF: "END"}.get(enc[0], f"TAG-{enc[0]:02x}")

def legs(sel, data, penc, oenc):
    """Full legs POST-vs-ORACLE. Returns dict."""
    n = len(data)
    slack = n + 1024
    d = {}
    drc, dout = run_cli(POST, "dec", sel, penc, slack)
    d["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
    xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
    d["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
    yrc, yout = run_cli(POST, "dec", sel, oenc, slack)
    d["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
    return d

def wit_cell(cid, sel, data, pin, expect, ident_expect=True):
    n = len(data)
    prc, pre = run_cli(PRE, "enc", sel, data)
    qrc, post = run_cli(POST, "enc", sel, data)
    orc, oenc = run_cli(ORACLE, "enc", sel, data)
    qrc2, post2 = run_cli(POST, "enc", sel, data)
    r = {"id": cid, "sel": sel, "n": n, "cls": "wit",
         "pre_tag": tag_of(pre, prc), "ptag": tag_of(post, qrc), "otag": tag_of(oenc, orc),
         "pre_len": len(pre) if prc == 0 else -1,
         "plen": len(post) if qrc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "nondet": (post != post2 or qrc != qrc2),
         "pin": pin, "expect": expect}
    r.update(legs(sel, data, post, oenc))
    r["ident"] = (qrc == 0 and orc == 0 and post == oenc)
    r["flip"] = (tag_of(pre, prc) != tag_of(post, qrc))
    r["ident_expect"] = ident_expect
    return r

A = lambda k, b=b"A": b * k
RUNB = [b"A", b"B", b"C", b"D", b"E", b"F", b"G", b"H"]
def runs(spec):
    return b"".join(RUNB[i] * k for i, k in enumerate(spec))

# witnesses: (cid, data, pin-len, expect-tag, ident-expect)
WIT = [
    ("F1", bytes([0x35]) * 10 + bytes([0x0d]) * 10 + bytes([0x45]) * 9, 35, "RAW", True),
    ("F2-4x8", runs((8, 8, 8, 8)), 38, "RAW", True),
    ("F3", runs((15, 9)), 30, "RAW", True),
    ("F4", runs((12, 12, 9)), 39, "RAW", True),
    ("F6-keep", runs((9, 12, 12)), 27, "COMP", True),
    ("F5-e2bmove", runs((32, 3, 4)), 45, "RAW", False),
    ("W-6x6", runs((6, 6, 6, 6, 6, 6)), 42, "RAW", True),
]

wrows = []
for cid, data, pin, expect, ie in WIT:
    for sel in ("e01", "e05", "e09"):
        wrows.append(wit_cell(f"{cid}-{sel}", sel, data, pin, expect, ie))

# sweep e05
srows = []
specs = []
for a in range(3, 21):
    for b in range(3, 21):
        specs.append((a, b))
for a in range(3, 11):
    for b in range(3, 11):
        for c in range(3, 11):
            specs.append((a, b, c))
for a in range(3, 9):
    for b in range(3, 9):
        for c in range(3, 9):
            for d in range(3, 9):
                specs.append((a, b, c, d))
for spec in specs:
    data = runs(spec)
    n = len(data)
    rlast = spec[-1]
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    pre_t, post_t, o_t = tag_of(pre, prc), tag_of(post, qrc), tag_of(oenc, orc)
    flip = (pre_t != post_t)
    ident = (qrc == 0 and orc == 0 and post == oenc)
    r = {"id": "sw-" + "-".join(map(str, spec)), "sel": "e05", "n": n,
         "cls": "sweep", "k": len(spec), "rlast": rlast,
         "pre_tag": pre_t, "ptag": post_t, "otag": o_t,
         "pre_len": len(pre) if prc == 0 else -1,
         "plen": len(post) if qrc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "flip": flip, "ident": ident}
    if flip or not ident:
        r.update(legs("e05", data, post, oenc))
    srows.append(r)

with open(os.path.join(OUT, "e2c.jsonl"), "w") as f:
    for r in wrows + srows:
        f.write(json.dumps(r) + "\n")

def cnt(rs, pred):
    return sum(1 for r in rs if pred(r))

L = []
for r in wrows:
    L.append(f"CELL {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"flip={r['flip']} pin={r['pin']} pinok={r['plen'] == r['pin']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']} iexp={r['ident_expect']} nondet={r['nondet']}")
L.append(f"WIT cells={len(wrows)} pinok={cnt(wrows, lambda r: r['plen'] == r['pin'])}/{len(wrows)} "
         f"flip={cnt(wrows, lambda r: r['flip'])} "
         f"self={cnt(wrows, lambda r: r['self'] == 'PASS')}/{len(wrows)} "
         f"o_dec_p={cnt(wrows, lambda r: r['o_dec_p'] == 'PASS')}/{len(wrows)} "
         f"p_dec_o={cnt(wrows, lambda r: r['p_dec_o'] == 'PASS')}/{len(wrows)} "
         f"ident={cnt(wrows, lambda r: r['ident'])} "
         f"identmatch={cnt(wrows, lambda r: r['ident'] == r['ident_expect'])}/{len(wrows)} "
         f"nondet={cnt(wrows, lambda r: r['nondet'])}")
flips = [r for r in srows if r["flip"]]
kept_comp = [r for r in srows if r["ptag"] == "COMP"]
pre_comp = [r for r in srows if r["pre_tag"] == "COMP"]
L.append(f"SWEEP cells={len(srows)} preCOMP={len(pre_comp)} postCOMP={len(kept_comp)} "
         f"flips={len(flips)} "
         f"flip2raw={cnt(flips, lambda r: r['ptag'] == 'RAW')} "
         f"flipident={cnt(flips, lambda r: r['ident'])}/{len(flips)} "
         f"fliplegs={cnt(flips, lambda r: r.get('self') == 'PASS' and r.get('o_dec_p') == 'PASS' and r.get('p_dec_o') == 'PASS')}/{len(flips)}")
if flips:
    L.append(f"FLIPBAND nmin={min(r['n'] for r in flips)} nmax={max(r['n'] for r in flips)} "
             f"rlastmax={max(r['rlast'] for r in flips)} "
             f"inband={cnt(flips, lambda r: 24 <= r['n'] <= 37)}/{len(flips)} "
             f"rlastlt10={cnt(flips, lambda r: r['rlast'] < 10)}/{len(flips)} "
             f"oraRAW={cnt(flips, lambda r: r['otag'] == 'RAW')}/{len(flips)}")
if kept_comp:
    L.append(f"KEPT minrlast={min(r['rlast'] for r in kept_comp)} "
             f"badkept={cnt(kept_comp, lambda r: r['rlast'] < 10)} "
             f"keptident={cnt(kept_comp, lambda r: r['ident'])}/{len(kept_comp)}")
# every pre-COMP rlast<10 in-band cell must flip (veto exactness)
should = [r for r in pre_comp if r["rlast"] < 10 and 24 <= r["n"] <= 37]
L.append(f"VETOEXACT preCOMP-rlastlt10-inband={len(should)} flipped={cnt(should, lambda r: r['flip'])}")
for r in flips:
    if not (r["rlast"] < 10 and 24 <= r["n"] <= 37):
        L.append(f"BAND-VIOL {r['id']} n={r['n']} rlast={r['rlast']} pre={r['pre_tag']} post={r['ptag']} ora={r['otag']}")
for r in flips:
    if not r["ident"]:
        L.append(f"FLIP-NONIDENT {r['id']} n={r['n']} rlast={r['rlast']} post={r['ptag']}/{r['plen']} "
                 f"ora={r['otag']}/{r['olen']} self={r.get('self')} o_dec_p={r.get('o_dec_p')} p_dec_o={r.get('p_dec_o')}")
for r in kept_comp:
    if r["rlast"] < 10:
        L.append(f"KEPT-RLASTLT10 {r['id']} n={r['n']} rlast={r['rlast']} post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} ident={r['ident']}")
for r in srows:
    if not r["flip"] and not r["ident"]:
        L.append(f"NONFLIP-NONIDENT {r['id']} n={r['n']} rlast={r['rlast']} pre={r['pre_tag']} post={r['ptag']} ora={r['otag']} "
                 f"plen={r['plen']} olen={r['olen']} self={r.get('self')} o_dec_p={r.get('o_dec_p')} p_dec_o={r.get('p_dec_o')}")
open(os.path.join(OUT, "E2C.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L[-12:]))
print(f"wrote {len(wrows) + len(srows)} rows")
