#!/usr/bin/env python3
"""COMP-VERIFY round10 SHAPE-R12B proof (M26/u23). Black-box stdio only.
Merge-7 cells (GAPLOG-u23 Task 4 goldens + veto-adjacent cell, merge-T5
pins 29/27/29/29/30/33/27) x e01/e05/e09 = 21 cells: legs self / o_dec_p
/ p_dec_o / ident / nondet + size pins + hex forensics.
Plus: merge-7 x e00 (L0-excluded, expect RAW), 7 lane vetoes x e05
(expect RAW, triage-vs-oracle if COMP), 6 generalization extras x e05,
4 run22 freeze pins. Exit 0 always; verdict in SHAPER12B.txt."""
import json, os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round14/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

X = b"\x58"
Y = b"\x59"
Z = b"\x5a"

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

def hdr(enc):
    if len(enc) < 9 or enc[0] != 0x01:
        return None
    return (struct.unpack("<I", enc[1:5])[0],
            struct.unpack("<H", enc[5:7])[0],
            struct.unpack("<H", enc[7:9])[0])

def firstdiff(a, b):
    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            return i
    return min(len(a), len(b)) if len(a) != len(b) else -1

def cell(cid, sel, data, cls, pin=None, expect=None):
    n = len(data)
    slack = n + 1024
    prc, penc = run_cli(PORT, "enc", sel, data)
    orc, oenc = run_cli(ORACLE, "enc", sel, data)
    ptag, otag = tag_of(penc, prc), tag_of(oenc, orc)
    prc2, penc2 = run_cli(PORT, "enc", sel, data)
    r = {"id": cid, "sel": sel, "n": n, "cls": cls,
         "ptag": ptag, "otag": otag,
         "plen": len(penc) if prc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "nondet": (penc != penc2 or prc != prc2),
         "pin": pin, "expect": expect}
    if prc == 0:
        drc, dout = run_cli(PORT, "dec", sel, penc, slack)
        r["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
        r["phdr"] = hdr(penc)
        r["phex"] = penc.hex()
        r["plast"] = f"{penc[-1]:02x}"
    else:
        r["self"] = r["o_dec_p"] = "NOENC"
    if orc == 0:
        yrc, yout = run_cli(PORT, "dec", sel, oenc, slack)
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
        r["ohdr"] = hdr(oenc)
        r["ohex"] = oenc.hex()
    else:
        r["p_dec_o"] = "NOENC"
    r["ident"] = (prc == 0 and orc == 0 and penc == oenc)
    if prc == 0 and orc == 0:
        r["fdiff"] = firstdiff(penc, oenc)
    return r

A = lambda k: b"A" * k
B = lambda k: b"B" * k
C = lambda k: b"C" * k

# merge-7: (cid, data, pin-size) — pins GAPLOG-u23 Task 4 + merge-T5
MERGE7 = [
    ("g2a",     A(14) + X * 2 + B(14), 29),
    ("lead11",  X * 1 + Y * 1 + A(13) + B(13), 27),
    ("g2b",     A(9) + X * 2 + B(9) + C(9), 29),
    ("g11",     A(13) + X + Y + B(13), 29),
    ("leadg2",  X * 1 + A(14) + Y * 2 + B(14), 30),
    ("g2esc",   A(300) + X * 2 + B(12), 33),
    ("vetoadj", X * 1 + Y * 1 + A(12) + B(12), 27),
]
VETOES = [  # (cid, data) — lane claims RAW
    ("V-trail",  A(12) + B(12) + X * 1),
    ("V-g3a",    A(12) + X + Y * 2 + B(12)),
    ("V-g3b",    A(12) + X + Y + Z + B(12)),
    ("V-lead3",  X + Y + Z + A(12) + B(12)),
    ("V-tier2",  A(9) + X * 2 + B(9)),
    ("V-tier1",  A(3) + X * 2 + B(3)),
    ("V-lithuf", X + Y + (A(12) + X * 2) * 7 + A(12) + B(12)),
]
EXTRAS = [
    ("E-g2lead2",  X * 2 + A(14) + X * 2 + B(14)),
    ("E-g2multi",  A(12) + X * 2 + B(12) + Y * 2 + C(12)),
    ("E-g11lead",  X + Y + A(12) + X + Z + B(12)),
    ("E-mix",      A(12) + X + B(12) + Y * 2 + C(12)),
    ("E-trailg2",  A(12) + X * 2 + B(12) + Y),
    ("E-g2long",   A(100) + X * 2 + B(100)),
]

rows = []
for cid, data, pin in MERGE7:
    for sel in ("e01", "e05", "e09"):
        rows.append(cell(f"{cid}-{sel}", sel, data, "merge7", pin=pin, expect="COMP"))
for cid, data, pin in MERGE7:
    rows.append(cell(f"{cid}-e00", "e00", data, "e00", expect="RAW"))
for cid, data in VETOES:
    rows.append(cell(f"{cid}-e05", "e05", data, "veto", expect="RAW"))
for cid, data in EXTRAS:
    rows.append(cell(f"{cid}-e05", "e05", data, "extra", expect=None))
for sel in ("e00", "e01", "e05", "e09"):
    rows.append(cell(f"F-run22-{sel}", sel, b"A" * 22, "freeze", pin=23, expect="COMP"))

with open(os.path.join(OUT, "shaper12b.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
for r in rows:
    pinok = "" if r["pin"] is None else f" pin={r['pin']} pinok={r['plen'] == r['pin']}"
    L.append(f"CELL {r['id']} n={r['n']} cls={r['cls']} ptag={r['ptag']} otag={r['otag']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']} nondet={r['nondet']} plen={r['plen']} olen={r['olen']}"
             f"{pinok} phdr={r.get('phdr')} ohdr={r.get('ohdr')} fdiff={r.get('fdiff')} "
             f"plast={r.get('plast')}")

def cnt(rs, pred):
    return sum(1 for r in rs if pred(r))

m7 = [r for r in rows if r["cls"] == "merge7"]
lit3 = [r for r in m7 if r["id"].split("-")[0] in ("g2a", "g2b", "g11", "leadg2", "g2esc")]
lead11 = [r for r in m7 if r["id"].split("-")[0] in ("lead11", "vetoadj")]
L.append(f"MERGE7 cells={len(m7)} port_COMP={cnt(m7, lambda r: r['ptag'] == 'COMP')} "
         f"pinok={cnt(m7, lambda r: r['plen'] == r['pin'])}/{len(m7)} "
         f"self={cnt(m7, lambda r: r['self'] == 'PASS')}/{len(m7)} "
         f"o_dec_p={cnt(m7, lambda r: r['o_dec_p'] == 'PASS')}/{len(m7)} "
         f"p_dec_o={cnt(m7, lambda r: r['p_dec_o'] == 'PASS')}/{len(m7)} "
         f"ident={cnt(m7, lambda r: r['ident'])} nondet={cnt(m7, lambda r: r['nondet'])} "
         f"crash={cnt(m7, lambda r: r['ptag'].startswith('exit') or r['ptag'] == 'EMPTY')}")
L.append(f"LIT3 cells={len(lit3)} port_COMP={cnt(lit3, lambda r: r['ptag'] == 'COMP')} "
         f"self={cnt(lit3, lambda r: r['self'] == 'PASS')}/{len(lit3)} "
         f"o_dec_p={cnt(lit3, lambda r: r['o_dec_p'] == 'PASS')}/{len(lit3)} "
         f"p_dec_o={cnt(lit3, lambda r: r['p_dec_o'] == 'PASS')}/{len(lit3)} "
         f"ident={cnt(lit3, lambda r: r['ident'])}")
L.append(f"LEAD11 cells={len(lead11)} port_COMP={cnt(lead11, lambda r: r['ptag'] == 'COMP')} "
         f"self={cnt(lead11, lambda r: r['self'] == 'PASS')}/{len(lead11)} "
         f"o_dec_p={cnt(lead11, lambda r: r['o_dec_p'] == 'PASS')}/{len(lead11)} "
         f"p_dec_o={cnt(lead11, lambda r: r['p_dec_o'] == 'PASS')}/{len(lead11)} "
         f"ident={cnt(lead11, lambda r: r['ident'])}")
e00 = [r for r in rows if r["cls"] == "e00"]
L.append(f"E00 cells={len(e00)} port_RAW={cnt(e00, lambda r: r['ptag'] == 'RAW')} "
         f"self={cnt(e00, lambda r: r['self'] == 'PASS')}/{len(e00)} "
         f"o_dec_p={cnt(e00, lambda r: r['o_dec_p'] == 'PASS')}/{len(e00)} "
         f"p_dec_o={cnt(e00, lambda r: r['p_dec_o'] == 'PASS')}/{len(e00)}")
veto = [r for r in rows if r["cls"] == "veto"]
L.append(f"VETO cells={len(veto)} port_RAW={cnt(veto, lambda r: r['ptag'] == 'RAW')} "
         f"self={cnt(veto, lambda r: r['self'] == 'PASS')}/{len(veto)} "
         f"o_dec_p={cnt(veto, lambda r: r['o_dec_p'] == 'PASS')}/{len(veto)} "
         f"p_dec_o={cnt(veto, lambda r: r['p_dec_o'] == 'PASS')}/{len(veto)}")
xtra = [r for r in rows if r["cls"] == "extra"]
L.append(f"EXTRA cells={len(xtra)} port_COMP={cnt(xtra, lambda r: r['ptag'] == 'COMP')} "
         f"self={cnt(xtra, lambda r: r['self'] == 'PASS')}/{len(xtra)} "
         f"o_dec_p={cnt(xtra, lambda r: r['o_dec_p'] == 'PASS')}/{len(xtra)} "
         f"p_dec_o={cnt(xtra, lambda r: r['p_dec_o'] == 'PASS')}/{len(xtra)} "
         f"ident={cnt(xtra, lambda r: r['ident'])}")
frz = [r for r in rows if r["cls"] == "freeze"]
L.append(f"FREEZE cells={len(frz)} port_COMP={cnt(frz, lambda r: r['ptag'] == 'COMP')} "
         f"pinok={cnt(frz, lambda r: r['plen'] == r['pin'])}/{len(frz)} "
         f"self={cnt(frz, lambda r: r['self'] == 'PASS')}/{len(frz)} "
         f"o_dec_p={cnt(frz, lambda r: r['o_dec_p'] == 'PASS')}/{len(frz)} "
         f"p_dec_o={cnt(frz, lambda r: r['p_dec_o'] == 'PASS')}/{len(frz)} "
         f"ident={cnt(frz, lambda r: r['ident'])}")
for r in m7 + xtra:
    if not r["ident"] and r["ptag"] == "COMP" and r["otag"] == "COMP":
        L.append(f"HEX {r['id']} p={r['phex']}")
        L.append(f"HEX {r['id']} o={r['ohex']}")
for r in m7 + xtra:
    if not r["ident"] and (r["ptag"] != r["otag"]):
        L.append(f"TAGDELTA {r['id']} ptag={r['ptag']} otag={r['otag']} "
                 f"plen={r['plen']} olen={r['olen']} self={r['self']} "
                 f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']}")
open(os.path.join(OUT, "SHAPER12B.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
