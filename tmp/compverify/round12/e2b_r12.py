#!/usr/bin/env python3
"""COMP-VERIFY round12 E2b/matrix proof (M28 refusal aftermath). Black-box stdio only.
PRE = R11 frozen port_cli (M27), POST = R12 frozen port_cli (M28-reverted), ORACLE live.
(3a) REVERT proof: 7 R11 witnesses x e01/e05/e09 = 21 cells, expect ZERO pre/post flips,
    n39 -> RAW45 x3, F1 -> RAW35, F6 COMP27 kept, ident 18/21 (F5 x3 oracle-COMP32 move).
(3b) ORACLE-32B corroboration: live oracle n39 e05 must match M28-T5b pin byte-exact
    (tag/ds/bo/fo/lit/tok/len/footer/END + full hex) + self + legs both directions.
(3c) M28 sweep spots (r0,3,4) e05 n=19/27/39/107/307: post RAW all (veto), oracle
    RAW/RAW/COMP/COMP/COMP, legs pass all.
Exit 0 always; verdict in E2B-R12.txt."""
import json, os, struct, subprocess

PRE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round11/bin-freeze/port_cli"
POST = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round12/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

# M28 T5b oracle-32B pin, n39=(32,3,4) e05. NOTE: merge probe used run bytes
# 0x23/AA/BB; this lane uses A/B/C (R11 runs() convention) so lit CONTENT is
# remapped but STRUCTURE (R=8, zero overhang) must match exactly.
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

RUNB = [b"A", b"B", b"C", b"D", b"E", b"F", b"G", b"H"]
def runs(spec):
    return b"".join(RUNB[i] * k for i, k in enumerate(spec))

WIT = [
    ("F1", bytes([0x35]) * 10 + bytes([0x0d]) * 10 + bytes([0x45]) * 9, 35, "RAW", True),
    ("F2-4x8", runs((8, 8, 8, 8)), 38, "RAW", True),
    ("F3", runs((15, 9)), 30, "RAW", True),
    ("F4", runs((12, 12, 9)), 39, "RAW", True),
    ("F6-keep", runs((9, 12, 12)), 27, "COMP", True),
    ("F5-n39", runs((32, 3, 4)), 45, "RAW", False),
    ("W-6x6", runs((6, 6, 6, 6, 6, 6)), 42, "RAW", True),
]

wrows = []
for cid, data, pin, expect, ie in WIT:
    for sel in ("e01", "e05", "e09"):
        n = len(data)
        prc, pre = run_cli(PRE, "enc", sel, data)
        qrc, post = run_cli(POST, "enc", sel, data)
        orc, oenc = run_cli(ORACLE, "enc", sel, data)
        qrc2, post2 = run_cli(POST, "enc", sel, data)
        r = {"id": f"{cid}-{sel}", "sel": sel, "n": n, "cls": "revert",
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
        wrows.append(r)

# (3b) oracle-32B pin check, n39 e05
n39 = runs((32, 3, 4))
orc, oenc = run_cli(ORACLE, "enc", "e05", n39)
pin = {"id": "O32-n39-e05", "cls": "opin", "olen": len(oenc) if orc == 0 else -1,
       "otag": tag_of(oenc, orc), "hex": oenc.hex() if orc == 0 else ""}
checks = {}
if orc == 0 and len(oenc) == 32:
    checks["tag"] = (oenc[0] == O32["tag"])
    checks["ds"] = (struct.unpack("<I", oenc[1:5])[0] == O32["ds"])
    checks["bo"] = (struct.unpack("<H", oenc[5:7])[0] == O32["bo"])
    checks["fo"] = (struct.unpack("<H", oenc[7:9])[0] == O32["fo"])
    checks["lit"] = (oenc[9:17] == O32["lit"])
    checks["tok"] = (oenc[17:19] == O32["tok"])
    checks["len"] = (oenc[19:21] == O32["len"])
    checks["footer"] = (oenc[21:31] == O32["footer"])
    checks["end"] = (oenc[31] == O32["end"])
    checks["hex"] = (oenc.hex() == O32_HEX)
    checks["len32"] = True
else:
    checks = {"len32": False}
pin["checks"] = checks
pin["pinok"] = all(checks.values())
qrc, penc = run_cli(POST, "enc", "e05", n39)
pin["plen"] = len(penc) if qrc == 0 else -1
pin["ptag"] = tag_of(penc, qrc)
pin.update(legs("e05", n39, penc, oenc))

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

with open(os.path.join(OUT, "e2b_r12.jsonl"), "w") as f:
    for r in wrows + [pin] + srows:
        f.write(json.dumps(r) + "\n")

def cnt(rs, pred):
    return sum(1 for r in rs if pred(r))

L = []
for r in wrows:
    L.append(f"CELL {r['id']} n={r['n']} pre={r['pre_tag']}/{r['pre_len']} "
             f"post={r['ptag']}/{r['plen']} ora={r['otag']}/{r['olen']} "
             f"flip={r['flip']} prebytes={r['pre_bytes_eq']} pin={r['pin']} "
             f"pinok={r['plen'] == r['pin']} self={r['self']} o_dec_p={r['o_dec_p']} "
             f"p_dec_o={r['p_dec_o']} o_self={r['o_self']} ident={r['ident']} "
             f"iexp={r['ident_expect']} nondet={r['nondet']}")
L.append(f"REVERT cells={len(wrows)} flips={cnt(wrows, lambda r: r['flip'])} "
         f"prebytes={cnt(wrows, lambda r: r['pre_bytes_eq'])}/{len(wrows)} "
         f"pinok={cnt(wrows, lambda r: r['plen'] == r['pin'])}/{len(wrows)} "
         f"self={cnt(wrows, lambda r: r['self'] == 'PASS')}/{len(wrows)} "
         f"o_dec_p={cnt(wrows, lambda r: r['o_dec_p'] == 'PASS')}/{len(wrows)} "
         f"p_dec_o={cnt(wrows, lambda r: r['p_dec_o'] == 'PASS')}/{len(wrows)} "
         f"ident={cnt(wrows, lambda r: r['ident'])} "
         f"identmatch={cnt(wrows, lambda r: r['ident'] == r['ident_expect'])}/{len(wrows)} "
         f"nondet={cnt(wrows, lambda r: r['nondet'])}")
L.append(f"OPIN {pin['id']} otag={pin['otag']}/{pin['olen']} pinok={pin['pinok']} "
         f"checks={pin['checks']} ptag={pin['ptag']}/{pin['plen']} "
         f"self={pin['self']} o_dec_p={pin['o_dec_p']} p_dec_o={pin['p_dec_o']} "
         f"o_self={pin['o_self']} hex={pin['hex']}")
for r in srows:
    L.append(f"SWEEP {r['id']} n={r['n']} pre={r['pre_tag']} post={r['ptag']}/{r['plen']} "
             f"ora={r['otag']}/{r['olen']} flip={r['flip']} ident={r['ident']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} o_self={r['o_self']}")
open(os.path.join(OUT, "E2B-R12.txt"), "w").write("\n".join(L) + "\n")
print("\n".join([L[-8], L[-7], L[-6]]))
print(f"wrote {len(wrows) + 1 + len(srows)} rows")
