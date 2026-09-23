#!/usr/bin/env python3
"""COMP-VERIFY round17 trailing-short batch (u29 SHAPE-R-TRAIL, M32).
Black-box stdio only. PRE=R14-frozen M30, POST=R17-frozen M32, ORACLE live.
Cells: 4 live prefixes x trailing R=1..12 x e01/e05/e09 (144) + e00
controls R=1..9 (36) + prefix-freeze x3 sels (12) = 192 rows.
Acceptance ledger: every POST-COMP cell MUST self+o_dec_p PASS exact;
every oracle-COMP cell MUST p_dec_o PASS exact. Any fail = REFUTE.
Exit 0 always; verdict in TRAIL-R17.txt."""
import json, os, subprocess
from collections import Counter

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round17/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))
SELS = ("e01", "e05", "e09")
A, B, C, D, X, Y, Z = 0x41, 0x42, 0x43, 0x44, 0x58, 0x59, 0x5A

PREFIX = {
    "run22": bytes([A]) * 22,
    "n24": bytes([A]) * 12 + bytes([B]) * 12,
    "n39t": bytes([0x23]) * 32 + bytes([0xAA]) * 3 + bytes([0xBB]) * 4,
    "B35": bytes([A]) * 20 + bytes([X, Y, Z]) + bytes([B]) * 12,
}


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
    n = len(data)
    slack = n + 1024
    d = {}
    drc, dout = run_cli(POST, "dec", sel, penc, slack)
    d["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
    xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
    d["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
    yrc, yout = run_cli(POST, "dec", sel, oenc, slack)
    d["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
    zrc, zout = run_cli(ORACLE, "dec", sel, oenc, slack)
    d["o_self"] = "PASS" if (zrc == 0 and zout == data) else f"exit-{zrc}"
    return d


def cell(cid, sel, data, cls, R=None):
    n = len(data)
    prc, pre = run_cli(PRE, "enc", sel, data)
    qrc, post = run_cli(POST, "enc", sel, data)
    orc, oenc = run_cli(ORACLE, "enc", sel, data)
    qrc2, post2 = run_cli(POST, "enc", sel, data)
    r = {"id": cid, "sel": sel, "n": n, "cls": cls, "R": R,
         "pre_tag": tag_of(pre, prc), "pre_len": len(pre) if prc == 0 else -1,
         "ptag": tag_of(post, qrc), "plen": len(post) if qrc == 0 else -1,
         "otag": tag_of(oenc, orc), "olen": len(oenc) if orc == 0 else -1,
         "nondet": (post != post2 or qrc != qrc2),
         "ident": (qrc == 0 and orc == 0 and post == oenc),
         "flip": (tag_of(pre, prc) != tag_of(post, qrc)),
         "phex": post.hex() if qrc == 0 else "",
         "ohex": oenc.hex() if orc == 0 else ""}
    r.update(legs(sel, data, post, oenc))
    return r


rows = []
for pname, pfx in PREFIX.items():
    for R in range(1, 13):
        data = pfx + bytes([D]) * R
        for sel in SELS:
            rows.append(cell(f"{pname}-R{R}-{sel}", sel, data, "trail", R))
    for sel in SELS:
        rows.append(cell(f"{pname}-base-{sel}", sel, pfx, "freeze"))
    for R in range(1, 10):
        rows.append(cell(f"{pname}-R{R}-e00", "e00", pfx + bytes([D]) * R, "e00", R))

with open(os.path.join(OUT, "trail_r17.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
trail = [r for r in rows if r["cls"] == "trail"]
frz = [r for r in rows if r["cls"] == "freeze"]
e00 = [r for r in rows if r["cls"] == "e00"]
flips = [r for r in trail if r["flip"]]
# acceptance ledger: POST-COMP cells need self+o_dec_p; oracle-COMP need p_dec_o
refute = []
for r in trail:
    if r["ptag"] == "COMP" and not (r["self"] == "PASS" and r["o_dec_p"] == "PASS"):
        refute.append(f"REFUTE {r['id']} n={r['n']} post={r['ptag']}/{r['plen']} "
                      f"self={r['self']} o_dec_p={r['o_dec_p']}")
    if r["otag"] == "COMP" and r["p_dec_o"] != "PASS":
        refute.append(f"REFUTE {r['id']} n={r['n']} ora={r['otag']}/{r['olen']} "
                      f"p_dec_o={r['p_dec_o']}")
L.extend(refute)
L.append(f"TRAIL cells={len(trail)} flips={len(flips)} "
         f"flipdir={Counter((r['pre_tag'], r['ptag']) for r in flips)} "
         f"ident={sum(1 for r in trail if r['ident'])}/{len(trail)} "
         f"self={sum(1 for r in trail if r['self'] == 'PASS')}/{len(trail)} "
         f"o_dec_p={sum(1 for r in trail if r['o_dec_p'] == 'PASS')}/{len(trail)} "
         f"p_dec_o={sum(1 for r in trail if r['p_dec_o'] == 'PASS')}/{len(trail)} "
         f"o_self={sum(1 for r in trail if r['o_self'] == 'PASS')}/{len(trail)} "
         f"nondet={sum(1 for r in trail if r['nondet'])} refutes={len(refute)}")
for R in range(1, 13):
    g = [r for r in trail if r["R"] == R]
    L.append(f"R{R}: cells={len(g)} flips={sum(1 for r in g if r['flip'])} "
             f"postCOMP={sum(1 for r in g if r['ptag'] == 'COMP')} "
             f"oraCOMP={sum(1 for r in g if r['otag'] == 'COMP')} "
             f"ident={sum(1 for r in g if r['ident'])}")
for r in flips:
    L.append(f"FLIP {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']}")
for r in [x for x in trail if not x["flip"] and x["ptag"] == "RAW" and x["otag"] == "COMP"]:
    L.append(f"FAILSAFE {r['id']} n={r['n']} post={r['ptag']}/{r['plen']} "
             f"ora={r['otag']}/{r['olen']} self={r['self']} "
             f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']}")
L.append(f"FREEZE cells={len(frz)} flips={sum(1 for r in frz if r['flip'])} "
         f"ident={sum(1 for r in frz if r['ident'])}/{len(frz)} "
         f"legs={sum(1 for r in frz if r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/{len(frz)}")
for r in frz:
    L.append(f"FRZ {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"ident={r['ident']}")
L.append(f"E00 cells={len(e00)} rawok={sum(1 for r in e00 if r['ptag'] == 'RAW' and r['plen'] == r['n'] + 6)}/{len(e00)} "
         f"legs={sum(1 for r in e00 if r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/{len(e00)}")
open(os.path.join(OUT, "TRAIL-R17.txt"), "w").write("\n".join(L) + "\n")
print("\n".join([l for l in L if l.startswith(("TRAIL ", "FREEZE ", "E00 ", "REFUTE"))]))
print(f"wrote {len(rows)} rows")
