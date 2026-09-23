#!/usr/bin/env python3
"""COMP-VERIFY round13 E2b closure proof (M29 = u28-rework merged). Black-box stdio only.
PRE = R12 frozen port_cli (M27 baseline), POST = R13 frozen port_cli (M29), ORACLE live.
(3a) MERGE proof: 7 R11 witnesses x e01/e05/e09 = 21 cells. Expect EXACTLY 3 flips
    (F5-n39 x3 RAW45->COMP32, the fix); other 18 cells NO flip, prebytes equal.
    F1 RAW35, F2 RAW38, F3 RAW30, F4 RAW39, F6 COMP27 kept, W-6x6 RAW42 kept.
    ident 21/21 (F5 x3 now oracle-identical), all legs 21/21.
(3b) 32B PIN x3: n39 e01/e05/e09. e05: oracle 11/11 M28-T5b checks AND port 11/11
    same checks AND port==oracle full-hex identical. e01/e09: port==oracle
    byte-ident + legs (selector-specific bytes, no e05-hex assumption).
(3c) M28 sweep spots (r0,3,4) e05 n=19/27/39/107/307: post RAW/RAW/COMP/COMP/COMP,
    oracle sizes 25/33/32/32/36, ident measured at n>=39, legs pass all.
(3d) R-sweep (32,3,R) R=3..9 e05: post COMP all 7, ident vs oracle measured,
    3 legs + o_self pass all (independent R-3 generalization check).
Exit 0 always; verdict in E2B-R13.txt."""
import json, os, struct, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round12/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

# M28 T5b oracle-32B pin, n39=(32,3,4) e05, A/B/C run bytes (R11 runs() convention).
O32_HEX = "012700000015001500414242424343434307c0160400000200020008000000ff"
O32 = {"tag": 0x01, "ds": 39, "bo": 21, "fo": 21,
       "lit": bytes([0x41]) + b"\x42" * 3 + b"\x43" * 4,
       "tok": bytes([0x07, 0xC0]), "len": bytes([0x16, 0x04]),
       "footer": bytes([0, 0, 2, 0, 2, 0, 8, 0, 0, 0]), "end": 0xFF, "len32": 32}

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

def pin32_checks(enc, rc):
    checks = {}
    if rc == 0 and len(enc) == 32:
        checks["tag"] = (enc[0] == O32["tag"])
        checks["ds"] = (struct.unpack("<I", enc[1:5])[0] == O32["ds"])
        checks["bo"] = (struct.unpack("<H", enc[5:7])[0] == O32["bo"])
        checks["fo"] = (struct.unpack("<H", enc[7:9])[0] == O32["fo"])
        checks["lit"] = (enc[9:17] == O32["lit"])
        checks["tok"] = (enc[17:19] == O32["tok"])
        checks["len"] = (enc[19:21] == O32["len"])
        checks["footer"] = (enc[21:31] == O32["footer"])
        checks["end"] = (enc[31] == O32["end"])
        checks["hex"] = (enc.hex() == O32_HEX)
        checks["len32"] = True
    else:
        checks = {"len32": False}
    return checks

RUNB = [b"A", b"B", b"C", b"D", b"E", b"F", b"G", b"H"]
def runs(spec):
    return b"".join(RUNB[i] * k for i, k in enumerate(spec))

WIT = [
    ("F1", bytes([0x35]) * 10 + bytes([0x0d]) * 10 + bytes([0x45]) * 9, 35, "RAW", True, False),
    ("F2-4x8", runs((8, 8, 8, 8)), 38, "RAW", True, False),
    ("F3", runs((15, 9)), 30, "RAW", True, False),
    ("F4", runs((12, 12, 9)), 39, "RAW", True, False),
    ("F6-keep", runs((9, 12, 12)), 27, "COMP", True, False),
    ("F5-n39", runs((32, 3, 4)), 32, "COMP", True, True),
    ("W-6x6", runs((6, 6, 6, 6, 6, 6)), 42, "RAW", True, False),
]

wrows = []
for cid, data, pin, expect, ie, is_f5 in WIT:
    for sel in ("e01", "e05", "e09"):
        n = len(data)
        prc, pre = run_cli(PRE, "enc", sel, data)
        qrc, post = run_cli(POST, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        qrc2, post2 = run_cli(POST, "enc", sel, data)
        r = {"id": f"{cid}-{sel}", "sel": sel, "n": n, "cls": "merge",
             "pre_tag": tag_of(pre, prc), "ptag": tag_of(post, qrc),
             "otag": tag_of(oenc, orc),
             "pre_len": len(pre) if prc == 0 else -1,
             "plen": len(post) if qrc == 0 else -1,
             "olen": len(oenc) if orc == 0 else -1,
             "pre_bytes_eq": (prc == 0 and qrc == 0 and pre == post),
             "nondet": (post != post2 or qrc != qrc2),
             "pin": pin, "expect": expect}
        r.update(legs(sel, data, post, oenc))
        r["ident"] = (qrc == 0 and orc == 0 and post == oenc)
        r["flip"] = (tag_of(pre, prc) != tag_of(post, qrc))
        r["ident_expect"] = ie
        r["flip_expect"] = is_f5
        wrows.append(r)

# (3b) 32B pin x3, n39 e01/e05/e09
n39 = runs((32, 3, 4))
prows = []
for sel in ("e01", "e05", "e09"):
    orc, oenc = run_cli(ORACLE, "enc", sel, n39)
    qrc, penc = run_cli(POST, "enc", sel, n39)
    r = {"id": f"P32-n39-{sel}", "sel": sel, "n": 39, "cls": "opin",
         "otag": tag_of(oenc, orc), "olen": len(oenc) if orc == 0 else -1,
         "ptag": tag_of(penc, qrc), "plen": len(penc) if qrc == 0 else -1,
         "ohex": oenc.hex() if orc == 0 else "",
         "phex": penc.hex() if qrc == 0 else "",
         "ident": (qrc == 0 and orc == 0 and penc == oenc)}
    if sel == "e05":
        r["ochecks"] = pin32_checks(oenc, orc)
        r["opinok"] = all(r["ochecks"].values())
        r["pchecks"] = pin32_checks(penc, qrc)
        r["ppinok"] = all(r["pchecks"].values())
    r.update(legs(sel, n39, penc, oenc))
    prows.append(r)

# (3c) sweep spots (r0,3,4) e05
srows = []
for r0 in (12, 20, 32, 100, 300):
    data = runs((r0, 3, 4))
    n = len(data)
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    r = {"id": f"sw-{r0}-3-4", "sel": "e05", "n": n, "cls": "sweep",
         "pre_tag": tag_of(pre, prc), "ptag": tag_of(post, qrc),
         "otag": tag_of(oenc, orc),
         "plen": len(post) if qrc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "flip": (tag_of(pre, prc) != tag_of(post, qrc)),
         "ident": (qrc == 0 and orc == 0 and post == oenc)}
    r.update(legs("e05", data, post, oenc))
    srows.append(r)

# (3d) R-sweep (32,3,R) R=3..9 e05
rrows = []
for R in range(3, 10):
    data = runs((32, 3, R))
    n = len(data)
    prc, pre = run_cli(PRE, "enc", "e05", data)
    qrc, post = run_cli(POST, "enc", "e05", data)
    orc, oenc = run_cli(ORACLE, "enc", "e05", data)
    r = {"id": f"rsweep-R{R}", "sel": "e05", "n": n, "R": R, "cls": "rsweep",
         "pre_tag": tag_of(pre, prc), "ptag": tag_of(post, qrc),
         "otag": tag_of(oenc, orc),
         "plen": len(post) if qrc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "flip": (tag_of(pre, prc) != tag_of(post, qrc)),
         "ident": (qrc == 0 and orc == 0 and post == oenc)}
    r.update(legs("e05", data, post, oenc))
    rrows.append(r)

with open(os.path.join(OUT, "e2b_r13.jsonl"), "w") as f:
    for r in wrows + prows + srows + rrows:
        f.write(json.dumps(r) + "\n")

def cnt(rs, pred):
    return sum(1 for r in rs if pred(r))

L = []
for r in wrows:
    L.append(f"CELL {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"flip={r['flip']} (exp={r['flip_expect']}) prebytes={r['pre_bytes_eq']} "
             f"pin={r['pin']} pinok={r['plen'] == r['pin']} self={r['self']} "
             f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} o_self={r['o_self']} "
             f"ident={r['ident']} iexp={r['ident_expect']} nondet={r['nondet']}")
L.append(f"MERGE cells={len(wrows)} flips={cnt(wrows, lambda r: r['flip'])} "
         f"flipmatch={cnt(wrows, lambda r: r['flip'] == r['flip_expect'])}/{len(wrows)} "
         f"prebytes_nonF5={cnt([r for r in wrows if not r['flip_expect']], lambda r: r['pre_bytes_eq'])}/18 "
         f"pinok={cnt(wrows, lambda r: r['plen'] == r['pin'])}/{len(wrows)} "
         f"self={cnt(wrows, lambda r: r['self'] == 'PASS')}/{len(wrows)} "
         f"o_dec_p={cnt(wrows, lambda r: r['o_dec_p'] == 'PASS')}/{len(wrows)} "
         f"p_dec_o={cnt(wrows, lambda r: r['p_dec_o'] == 'PASS')}/{len(wrows)} "
         f"ident={cnt(wrows, lambda r: r['ident'])} "
         f"identmatch={cnt(wrows, lambda r: r['ident'] == r['ident_expect'])}/{len(wrows)} "
         f"nondet={cnt(wrows, lambda r: r['nondet'])}")
for r in prows:
    if r["sel"] == "e05":
        L.append(f"OPIN {r['id']} otag={r['otag']}/{r['olen']} opinok={r['opinok']} "
                 f"ochecks={r['ochecks']} ptag={r['ptag']}/{r['plen']} ppinok={r['ppinok']} "
                 f"pchecks={r['pchecks']} ident={r['ident']} self={r['self']} "
                 f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} o_self={r['o_self']} "
                 f"phex={r['phex']}")
    else:
        L.append(f"OPIN {r['id']} otag={r['otag']}/{r['olen']} ptag={r['ptag']}/{r['plen']} "
                 f"ident={r['ident']} self={r['self']} o_dec_p={r['o_dec_p']} "
                 f"p_dec_o={r['p_dec_o']} o_self={r['o_self']} phex={r['phex']} ohex={r['ohex']}")
for r in srows:
    L.append(f"SWEEP {r['id']} n={r['n']} pre={r['pre_tag']} post={r['ptag']}/{r['plen']} "
             f"ora={r['otag']}/{r['olen']} flip={r['flip']} ident={r['ident']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} o_self={r['o_self']}")
for r in rrows:
    L.append(f"RSWEEP {r['id']} n={r['n']} R={r['R']} pre={r['pre_tag']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} flip={r['flip']} "
             f"ident={r['ident']} self={r['self']} o_dec_p={r['o_dec_p']} "
             f"p_dec_o={r['p_dec_o']} o_self={r['o_self']}")
L.append(f"RSWEEP comp={cnt(rrows, lambda r: r['ptag'] == 'COMP')}/7 "
         f"ident={cnt(rrows, lambda r: r['ident'])}/7 "
         f"legs3={cnt(rrows, lambda r: r['self'] == 'PASS' and r['o_dec_p'] == 'PASS' and r['p_dec_o'] == 'PASS')}/7")
open(os.path.join(OUT, "E2B-R13.txt"), "w").write("\n".join(L) + "\n")
print("\n".join([L[21], L[22], L[23], L[24], L[-1]]))
print(f"wrote {len(wrows) + len(prows) + len(srows) + len(rrows)} rows")
