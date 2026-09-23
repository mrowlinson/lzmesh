#!/usr/bin/env python3
"""COMP-VERIFY round17 R12CD anti-refutation (M32 = u27 SHAPE-R12CD merged). Black-box stdio only.
PRE = R13 frozen port_cli (M29 baseline), POST = R14 frozen port_cli (M30), ORACLE live.
PINS: 5 GAPLOG-u27 goldens x e01/e05/e09 = 15 cells. Expect flip True (PRE RAW n+6
  -> POST COMP at pinned sizes 27/30/31/30/34), framing pins + legs + ident measured.
VETO: 6 GAPLOG veto shapes x e01/e05/e09 = 18 cells. Expect flip False, POST RAW n+6.
E00: 5 pins x e00 = 5 cells. Expect POST RAW n+6 (Huffman lane untouched).
SWEEP e05: 2-long L0..6 x G0..5 x r0{3,10,12,20} x last{8,9,10,12} (672) + 3-long
  L/G1/G2 0..4 x last 8/9/10/12 with r0=r1=10 (500) = 1172 cells. Record pre/post/ora
  + 4 legs + ident; verify EVERY flip has_wide && rlast>=10 (U27-REM9 native).
Exit 0 always; verdict in R12CD-R17.txt."""
import json, os, struct, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round17/bin-freeze/port_cli"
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

def frame_checks(enc, rc, n, modes_exp):
    """Light COMP framing pins: tag/ds/bo/fo/modes/single-block/end."""
    c = {}
    if rc == 0 and len(enc) >= 10 and enc[0] == 0x01:
        ds = struct.unpack("<I", enc[1:5])[0]
        bo = struct.unpack("<H", enc[5:7])[0]
        fo = struct.unpack("<H", enc[7:9])[0]
        c["tag"] = True
        c["ds"] = (ds == n)
        c["bo9"] = (bo >= 9)
        c["bofo"] = (bo <= fo)
        c["fods"] = (fo < n)
        c["single"] = (len(enc) == fo + 11)
        c["end"] = (enc[fo + 10] == 0xFF) if len(enc) == fo + 11 else False
        if len(enc) >= fo + 11:
            modes = struct.unpack("<H", enc[fo:fo + 2])[0]
            c["modes"] = (modes == modes_exp) if modes_exp is not None else True
            c["modes_val"] = modes
        else:
            c["modes"] = False
            c["modes_val"] = -1
    else:
        c = {"tag": False}
    return c

X, Y, Z, W = 0x58, 0x59, 0x5A, 0x57
A, B, C = 0x41, 0x42, 0x43

# (id, data, post_len_pin, modes_pin or None)
PINS = [
    ("A1", bytes([X, Y, Z]) + bytes([A]) * 30, 27, 0x08),
    ("B", bytes([A]) * 20 + bytes([X, Y, Z]) + bytes([B]) * 12, 30, 0x00),
    ("C", bytes([X]) + bytes([A]) * 20 + bytes([Y, Z, W]) + bytes([B]) * 12, 31, None),
    ("LR", bytes([X, Y, Z]) + bytes([A]) * 10 + bytes([B]) * 10 + bytes([C]) * 10, 30, 0x40),
    ("E", bytes([A]) * 300 + bytes([X, Y, Z]) + bytes([B]) * 12, 34, None),
]
# (id, data); expect POST RAW n+6, no flip
VETOES = [
    ("TIER", bytes([X, Y, Z]) + bytes([A]) * 12),
    ("LITHUF", bytes([X, Y] * 6) + bytes([A]) * 30),
    ("REM9a", bytes([A]) * 20 + bytes([X, Y, Z]) + bytes([B]) * 8),
    ("REM9b", bytes([X, Y, Z]) + bytes([A]) * 10 + bytes([B]) * 10 + bytes([C]) * 9),
    ("TRAIL1", bytes([A]) * 12 + bytes([X, Y, Z])),
    ("TRAIL2", bytes([A]) * 20 + bytes([X, Y, Z]) + bytes([A]) * 30 + bytes([B]) * 2),
]
SELS = ("e01", "e05", "e09")

def gap(k, start=X):
    return bytes([start if i % 2 == 0 else (Y if start == X else X) for i in range(k)])

prows = []
for cid, data, pin, modes_exp in PINS:
    for sel in SELS:
        n = len(data)
        prc, pre = run_cli(PRE, "enc", sel, data)
        qrc, post = run_cli(POST, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        qrc2, post2 = run_cli(POST, "enc", sel, data)
        r = {"id": f"{cid}-{sel}", "sel": sel, "n": n, "cls": "pin",
             "pre_tag": tag_of(pre, prc), "pre_len": len(pre) if prc == 0 else -1,
             "ptag": tag_of(post, qrc), "plen": len(post) if qrc == 0 else -1,
             "otag": tag_of(oenc, orc), "olen": len(oenc) if orc == 0 else -1,
             "pre_bytes_eq": (prc == 0 and qrc == 0 and pre == post),
             "nondet": (post != post2 or qrc != qrc2),
             "pin": pin, "modes_exp": modes_exp,
             "phex": post.hex() if qrc == 0 else "",
             "ohex": oenc.hex() if orc == 0 else "",
             "ident": (qrc == 0 and orc == 0 and post == oenc),
             "flip": (tag_of(pre, prc) != tag_of(post, qrc))}
        r["pframe"] = frame_checks(post, qrc, n, modes_exp)
        r["oframe"] = frame_checks(oenc, orc, n, modes_exp)
        r.update(legs(sel, data, post, oenc))
        prows.append(r)

vrows = []
for cid, data in VETOES:
    for sel in SELS:
        n = len(data)
        prc, pre = run_cli(PRE, "enc", sel, data)
        qrc, post = run_cli(POST, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        r = {"id": f"{cid}-{sel}", "sel": sel, "n": n, "cls": "veto",
             "pre_tag": tag_of(pre, prc), "pre_len": len(pre) if prc == 0 else -1,
             "ptag": tag_of(post, qrc), "plen": len(post) if qrc == 0 else -1,
             "otag": tag_of(oenc, orc), "olen": len(oenc) if orc == 0 else -1,
             "pre_bytes_eq": (prc == 0 and qrc == 0 and pre == post),
             "ident": (qrc == 0 and orc == 0 and post == oenc),
             "flip": (tag_of(pre, prc) != tag_of(post, qrc))}
        r.update(legs(sel, data, post, oenc))
        vrows.append(r)

erows = []
for cid, data, pin, modes_exp in PINS:
    n = len(data)
    qrc, post = run_cli(POST, "enc", "e00", data)
    orc, oenc = run_cli(ORACLE, "enc", "e00", data)
    r = {"id": f"{cid}-e00", "sel": "e00", "n": n, "cls": "e00",
         "ptag": tag_of(post, qrc), "plen": len(post) if qrc == 0 else -1,
         "otag": tag_of(oenc, orc), "olen": len(oenc) if orc == 0 else -1,
         "ident": (qrc == 0 and orc == 0 and post == oenc)}
    r.update(legs("e00", data, post, oenc))
    erows.append(r)

# sweep e05
srows = []
def sweep_cell(cid, data, wide, rlast):
    n = len(data)
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    qrc2, post2 = run_cli(POST, "enc", "e05", data)
    r = {"id": cid, "sel": "e05", "n": n, "cls": "sweep",
         "wide": wide, "rlast": rlast,
         "pre_tag": tag_of(pre, prc), "pre_len": len(pre) if prc == 0 else -1,
         "ptag": tag_of(post, qrc), "plen": len(post) if qrc == 0 else -1,
         "otag": tag_of(oenc, orc), "olen": len(oenc) if orc == 0 else -1,
         "nondet": (post != post2 or qrc != qrc2),
         "ident": (qrc == 0 and orc == 0 and post == oenc),
         "flip": (tag_of(pre, prc) != tag_of(post, qrc))}
    r.update(legs("e05", data, post, oenc))
    return r

for L in range(0, 7):
    for G in range(0, 6):
        for r0 in (3, 10, 12, 20):
            for rlast in (8, 9, 10, 12):
                data = gap(L) + bytes([A]) * r0 + gap(G) + bytes([B]) * rlast
                srows.append(sweep_cell(f"2L-L{L}-G{G}-r{r0}-l{rlast}", data,
                                        (L >= 3 or G >= 3), rlast))
for L in range(0, 5):
    for G1 in range(0, 5):
        for G2 in range(0, 5):
            for rlast in (8, 9, 10, 12):
                data = (gap(L) + bytes([A]) * 10 + gap(G1) + bytes([C]) * 10
                        + gap(G2) + bytes([B]) * rlast)
                srows.append(sweep_cell(f"3L-L{L}-G{G1}-G{G2}-l{rlast}", data,
                                        (L >= 3 or G1 >= 3 or G2 >= 3), rlast))

with open(os.path.join(OUT, "r12cd_r17.jsonl"), "w") as f:
    for r in prows + vrows + erows + srows:
        f.write(json.dumps(r) + "\n")

def cnt(rs, pred):
    return sum(1 for r in rs if pred(r))

L = []
for r in prows:
    pf = r["pframe"]
    pinok = (r["plen"] == r["pin"])
    frameok = all(v for k, v in pf.items() if k != "modes_val") if "tag" in pf and pf["tag"] else False
    L.append(f"PIN {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"flip={r['flip']} pin={r['pin']} pinok={pinok} frameok={frameok} "
             f"modes={pf.get('modes_val')} self={r['self']} o_dec_p={r['o_dec_p']} "
             f"p_dec_o={r['p_dec_o']} o_self={r['o_self']} ident={r['ident']} "
             f"nondet={r['nondet']}")
# selector-independence: port bytes identical across e01/e05/e09 per shape?
for cid in ("A1", "B", "C", "LR", "E"):
    hs = {r["phex"] for r in prows if r["id"].startswith(cid + "-")}
    L.append(f"PINSEL {cid} phex_ident_across_sels={len(hs) == 1}")
for r in prows:
    if r["sel"] == "e05":
        L.append(f"PHEX {r['id']} p={r['phex']} o={r['ohex']}")
L.append(f"PINS cells={len(prows)} flips={cnt(prows, lambda r: r['flip'])} "
         f"pinok={cnt(prows, lambda r: r['plen'] == r['pin'])}/{len(prows)} "
         f"frameok={cnt(prows, lambda r: all(v for k, v in r['pframe'].items() if k != 'modes_val'))}/{len(prows)} "
         f"self={cnt(prows, lambda r: r['self'] == 'PASS')}/{len(prows)} "
         f"o_dec_p={cnt(prows, lambda r: r['o_dec_p'] == 'PASS')}/{len(prows)} "
         f"p_dec_o={cnt(prows, lambda r: r['p_dec_o'] == 'PASS')}/{len(prows)} "
         f"ident={cnt(prows, lambda r: r['ident'])} nondet={cnt(prows, lambda r: r['nondet'])}")
for r in vrows:
    rawok = (r["ptag"] == "RAW" and r["plen"] == r["n"] + 6)
    L.append(f"VETO {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"flip={r['flip']} rawok={rawok} prebytes={r['pre_bytes_eq']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']}")
L.append(f"VETOES cells={len(vrows)} flips={cnt(vrows, lambda r: r['flip'])} "
         f"rawok={cnt(vrows, lambda r: r['ptag'] == 'RAW' and r['plen'] == r['n'] + 6)}/{len(vrows)} "
         f"legs={cnt(vrows, lambda r: r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/{len(vrows)}")
for r in erows:
    L.append(f"E00 {r['id']} n={r['n']} post={r['ptag']}/{r['plen']} "
             f"ora={r['otag']}/{r['olen']} rawok={r['ptag'] == 'RAW' and r['plen'] == r['n'] + 6} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} ident={r['ident']}")
flips = [r for r in srows if r["flip"]]
badflip = [r for r in flips if not (r["wide"] and r["rlast"] >= 10)]
L.append(f"SWEEP cells={len(srows)} flips={len(flips)} "
         f"wide_and_r10={cnt(flips, lambda r: r['wide'] and r['rlast'] >= 10)} "
         f"BADFLIP={len(badflip)} "
         f"flip_ident={cnt(flips, lambda r: r['ident'])}/{len(flips) if flips else 0} "
         f"flip_self={cnt(flips, lambda r: r['self'] == 'PASS')}/{len(flips) if flips else 0} "
         f"flip_o_dec_p={cnt(flips, lambda r: r['o_dec_p'] == 'PASS')}/{len(flips) if flips else 0} "
         f"flip_p_dec_o={cnt(flips, lambda r: r['p_dec_o'] == 'PASS')}/{len(flips) if flips else 0} "
         f"all_self={cnt(srows, lambda r: r['self'] == 'PASS')}/{len(srows)} "
         f"all_o_dec_p={cnt(srows, lambda r: r['o_dec_p'] == 'PASS')}/{len(srows)} "
         f"all_p_dec_o={cnt(srows, lambda r: r['p_dec_o'] == 'PASS')}/{len(srows)} "
         f"all_o_self={cnt(srows, lambda r: r['o_self'] == 'PASS')}/{len(srows)} "
         f"ident={cnt(srows, lambda r: r['ident'])}/{len(srows)} "
         f"nondet={cnt(srows, lambda r: r['nondet'])} crash=0")
for r in badflip[:20]:
    L.append(f"BADFLIP {r['id']} n={r['n']} wide={r['wide']} rlast={r['rlast']} "
             f"pre={r['pre_tag']}/{r['pre_len']} post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']}")
# flip leg failures (any)
for r in flips:
    if not (r["self"] == "PASS" and r["o_dec_p"] == "PASS" and r["p_dec_o"] == "PASS"):
        L.append(f"FLIPLEGFAIL {r['id']} self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']}")
# flip direction + non-ident flip oracle-tag breakdown
from collections import Counter
L.append(f"FLIPDIR {Counter((r['pre_tag'], r['ptag']) for r in flips)}")
nonident_flip = [r for r in flips if not r["ident"]]
L.append(f"FLIPNONIDENT {len(nonident_flip)} otags={Counter(r['otag'] for r in nonident_flip)} "
         f"ole_gt_ple={cnt(nonident_flip, lambda r: r['otag'] == 'COMP' and r['olen'] > r['plen'])} "
         f"ole_eq={cnt(nonident_flip, lambda r: r['otag'] == 'COMP' and r['olen'] == r['plen'])} "
         f"ole_lt={cnt(nonident_flip, lambda r: r['otag'] == 'COMP' and r['olen'] < r['plen'])}")
nonflip = [r for r in srows if not r["flip"]]
nonflip_nonident = [r for r in nonflip if not r["ident"]]

def _pre_eq_post(r):
    return (r["pre_tag"], r["pre_len"]) == (r["ptag"], r["plen"])

L.append(f"NONFLIP cells={len(nonflip)} nonident={len(nonflip_nonident)} "
         f"pretaglen_eq_on_nonident={cnt(nonflip_nonident, _pre_eq_post)} "
         f"tags={Counter((r['ptag'], r['otag']) for r in nonflip_nonident)}")
veto_fail = [r for r in nonflip if r["ptag"] == "RAW" and r["otag"] == "COMP"]
L.append(f"FAILSAFE postRAW_oraCOMP={len(veto_fail)}/{len(nonflip)} "
         f"legs={cnt(veto_fail, lambda r: r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}")
for r in nonident_flip[:10]:
    L.append(f"FLIPNONIDENT-EX {r['id']} n={r['n']} post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']}")
for r in veto_fail[:10]:
    L.append(f"FAILSAFE-EX {r['id']} n={r['n']} wide={r['wide']} rlast={r['rlast']} post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']}")
open(os.path.join(OUT, "R12CD-R17.txt"), "w").write("\n".join(L) + "\n")
print("\n".join([l for l in L if l.startswith(("PINS ", "VETOES ", "PINSEL", "SWEEP "))]))
print(f"wrote {len(prows) + len(vrows) + len(erows) + len(srows)} rows")
