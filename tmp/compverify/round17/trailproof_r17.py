#!/usr/bin/env python3
"""R17 trailing-short proof (u29 fires R1/R2 only per discovery).
PRE=R14 M30, POST=R17 M32, ORACLE live. Grids: 2-run/3-run/run live
prefixes x R{1,2} x e01/e05/e09 + freeze R0 + R3 boundary + short-
prefix vetoes + gap/lead spots + e00 controls. Full 4 legs + ident.
Acceptance ledger: POST-COMP => self+o_dec_p PASS; oracle-COMP =>
p_dec_o PASS. Any fail = REFUTE + name. Verdict: TRAILPROOF-R17.txt."""
import json, os, subprocess
from collections import Counter

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round17/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))
SELS = ("e01", "e05", "e09")
A, B, C, D, X = 0x41, 0x42, 0x43, 0x44, 0x58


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
    slack = len(data) + 1024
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


def cell(cid, sel, data, cls):
    n = len(data)
    prc, pre = run_cli(PRE, "enc", sel, data)
    qrc, post = run_cli(POST, "enc", sel, data)
    orc, oenc = run_cli(ORACLE, "enc", sel, data)
    qrc2, post2 = run_cli(POST, "enc", sel, data)
    r = {"id": cid, "sel": sel, "n": n, "cls": cls,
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


spec = []
for r0 in (10, 12, 20, 32, 40):
    for r1 in (10, 12, 20):
        for R in (1, 2):
            d = bytes([A]) * r0 + bytes([B]) * r1 + bytes([C]) * R
            for sel in SELS:
                spec.append((f"2r-{r0}-{r1}-R{R}-{sel}", sel, d, "live"))
for r1 in (10, 12):
    for R in (1, 2):
        d = bytes([A]) * 10 + bytes([C]) * 10 + bytes([B]) * r1 + bytes([D]) * R
        for sel in SELS:
            spec.append((f"3r-{r1}-R{R}-{sel}", sel, d, "live"))
for r0 in (22, 32, 40, 100):
    for R in (1, 2):
        d = bytes([A]) * r0 + bytes([B]) * R
        for sel in SELS:
            spec.append((f"run{r0}-R{R}-{sel}", sel, d, "live"))
# freeze R0 (prefix alone, must be byte-frozen pre/post)
for (cid, sel, d) in [(f"frz-2r-20-12-{s}", s, bytes([A]) * 20 + bytes([B]) * 12) for s in SELS] + \
        [(f"frz-run32-{s}", s, bytes([A]) * 32) for s in SELS]:
    spec.append((cid, sel, d, "freeze"))
# R3 boundary (u28-or-RAW territory, record only)
for (cid, sel, d) in [(f"b3-2r-20-12-{s}", s, bytes([A]) * 20 + bytes([B]) * 12 + bytes([C]) * 3) for s in SELS] + \
        [(f"b3-run32-{s}", s, bytes([A]) * 32 + bytes([B]) * 3) for s in SELS]:
    spec.append((cid, sel, d, "bound"))
# short-prefix vetoes (not all-long, expect no flip)
for r0 in (3, 5, 8):
    for R in (1, 2):
        d = bytes([A]) * r0 + bytes([B]) * 10 + bytes([C]) * R
        for sel in SELS:
            spec.append((f"veto-r{r0}-R{R}-{sel}", sel, d, "veto"))
# gap/lead spots (discovery: no fire; confirm + legs)
for (cid, d) in [("gap-R1", bytes([A]) * 20 + bytes([X]) + bytes([B]) * 12 + bytes([C])),
                 ("gap-R2", bytes([A]) * 20 + bytes([X]) + bytes([B]) * 12 + bytes([C]) * 2),
                 ("lead-R1", bytes([X]) + bytes([A]) * 20 + bytes([B]) * 12 + bytes([C])),
                 ("lead-R2", bytes([X]) + bytes([A]) * 20 + bytes([B]) * 12 + bytes([C]) * 2)]:
    for sel in SELS:
        spec.append((f"{cid}-{sel}", sel, d, "spot"))
# e00 controls (L0 out, expect RAW n+6)
for (cid, d) in [("e00-2r-R1", bytes([A]) * 20 + bytes([B]) * 12 + bytes([C])),
                 ("e00-2r-R2", bytes([A]) * 20 + bytes([B]) * 12 + bytes([C]) * 2),
                 ("e00-run-R1", bytes([A]) * 32 + bytes([B])),
                 ("e00-run-R2", bytes([A]) * 32 + bytes([B]) * 2)]:
    spec.append((cid, "e00", d, "e00"))

rows = [cell(cid, sel, d, cls) for (cid, sel, d, cls) in spec]
with open(os.path.join(OUT, "trailproof_r17.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
live = [r for r in rows if r["cls"] == "live"]
flips = [r for r in live if r["flip"]]
refute = []
for r in rows:
    if r["ptag"] == "COMP" and not (r["self"] == "PASS" and r["o_dec_p"] == "PASS"):
        refute.append(f"REFUTE {r['id']} n={r['n']} post={r['ptag']}/{r['plen']} "
                      f"self={r['self']} o_dec_p={r['o_dec_p']}")
    if r["otag"] == "COMP" and r["p_dec_o"] != "PASS":
        refute.append(f"REFUTE {r['id']} n={r['n']} ora={r['otag']}/{r['olen']} "
                      f"p_dec_o={r['p_dec_o']}")
L.extend(refute)
L.append(f"LIVE cells={len(live)} flips={len(flips)} "
         f"flipdir={Counter((r['pre_tag'], r['ptag']) for r in flips)} "
         f"ident={sum(1 for r in flips if r['ident'])}/{len(flips)} "
         f"fliplegs={sum(1 for r in flips if r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/{len(flips)} "
         f"alllegs={sum(1 for r in live if r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS' and r['o_self'] == 'PASS')}/{len(live)} "
         f"nondet={sum(1 for r in live if r['nondet'])} refutes={len(refute)}")
for r in flips:
    L.append(f"FLIP {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']}")
for r in [x for x in live if not x["flip"]]:
    L.append(f"NONFLIP {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"legs={r['self']}/{r['o_dec_p']}/{r['p_dec_o']} ident={r['ident']}")
for cls in ("freeze", "bound", "veto", "spot", "e00"):
    g = [r for r in rows if r["cls"] == cls]
    L.append(f"{cls.upper()} cells={len(g)} flips={sum(1 for r in g if r['flip'])} "
             f"posttags={Counter((r['ptag'], r['plen']) for r in g)} "
             f"legs={sum(1 for r in g if r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/{len(g)} "
             f"ident={sum(1 for r in g if r['ident'])}/{len(g)}")
    for r in g:
        if r["flip"] or r["cls"] in ("bound", "spot") or \
           (r["cls"] == "e00" and not (r["ptag"] == "RAW" and r["plen"] == r["n"] + 6)):
            L.append(f"{cls.upper()}-ROW {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
                     f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
                     f"legs={r['self']}/{r['o_dec_p']}/{r['p_dec_o']} ident={r['ident']}")
open(os.path.join(OUT, "TRAILPROOF-R17.txt"), "w").write("\n".join(L) + "\n")
print("\n".join([l for l in L if l.startswith(("LIVE ", "FREEZE ", "BOUND ", "VETO ", "SPOT ", "E00 ", "REFUTE")) or "-ROW" in l]))
print(f"wrote {len(rows)} rows")
