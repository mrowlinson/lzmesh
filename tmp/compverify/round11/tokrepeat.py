#!/usr/bin/env python3
"""COMP-VERIFY round11 TOKREPEAT proof (M27/u24). Black-box stdio only.
u24 merge-7 (GAPLOG-u24 Task 3 goldens + merge-T5a pins) x e01/e05/e09 =
21 cells: legs self / o_dec_p / p_dec_o / ident / nondet + size pins +
modes-byte pins + hex forensics. Expect 21/21 IDENT (12 flips + 9 frozen).
Plus: merge-7 x e00 (L0-excluded, expect RAW), 6 lane vetoes x e05
(expect RAW), 6 generalization extras x e05 (E-long should flip ident).
Exit 0 always; verdict in TOKREPEAT.txt."""
import json, os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round11/bin-freeze/port_cli"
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

def cell(cid, sel, data, cls, pin=None, modepin=None, expect=None):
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
    if modepin is not None and prc == 0:
        off, want = modepin
        r["modepin"] = [off, want]
        r["modeok"] = (len(penc) > off and penc[off] == want)
        r["modegot"] = (f"{penc[off]:02x}" if len(penc) > off else "short")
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
D = lambda k: b"D" * k

# merge-7: (cid, data, NEW pin-size, (modes-offset, modes-byte) or None)
# pins GAPLOG-u24 Task 3 + merge-T5a (= R10 oracle sizes); modes offsets
# from R10 oracle hex (lead1:14, solo:13, len:15, esc:19).
MERGE7 = [
    ("lead1",      X * 1 + A(12) + B(12), 25, (14, 0x48)),
    ("lead2",      X * 2 + A(12) + B(12), 27, None),
    ("litsingle",  A(12) + X * 1 + B(12), 26, None),
    ("lead1solo",  X * 1 + A(24),          24, (13, 0x48)),
    ("lead1len",   X * 1 + A(20) + B(12), 26, (15, 0x08)),
    ("lead1esc",   X * 1 + A(300) + B(12), 30, (19, 0x08)),
    ("singleton3", A(12) + X + B(12) + Y + C(12) + Z + D(12), 32, None),
]
VETOES = [  # (cid, data) — lane claims RAW (GAPLOG-u24 Task 4)
    ("V-trail",  A(12) + B(12) + X * 1),
    ("V-intr2",  A(12) + X * 2 + B(12)),
    ("V-adj",    A(12) + X + Y + B(12)),
    ("V-tier1",  X * 1 + A(12)),
    ("V-tier2",  X * 1 + A(11) + B(12)),
    ("V-lithuf", X * 2 + (A(12) + X) * 9 + B(12)),
]
EXTRAS = [
    ("E-small",    X * 1 + A(3) + B(12)),
    ("E-tiny",     X * 2 + A(3) + B(3)),
    ("E-long",     X * 1 + A(100) + B(100)),
    ("E-tinylit2", A(3) + X + B(3)),
    ("E-lead2big", X * 2 + A(100) + B(100)),
    ("E-midlit2",  A(12) + X + B(100)),
]

rows = []
for cid, data, pin, modepin in MERGE7:
    for sel in ("e01", "e05", "e09"):
        rows.append(cell(f"{cid}-{sel}", sel, data, "merge7", pin=pin,
                         modepin=modepin, expect="COMP"))
for cid, data, pin, modepin in MERGE7:
    rows.append(cell(f"{cid}-e00", "e00", data, "e00", expect="RAW"))
for cid, data in VETOES:
    rows.append(cell(f"{cid}-e05", "e05", data, "veto", expect="RAW"))
for cid, data in EXTRAS:
    rows.append(cell(f"{cid}-e05", "e05", data, "extra", expect=None))

with open(os.path.join(OUT, "tokrepeat.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
for r in rows:
    pinok = "" if r["pin"] is None else f" pin={r['pin']} pinok={r['plen'] == r['pin']}"
    mok = "" if "modeok" not in r else f" modeok={r['modeok']} modegot={r['modegot']}"
    L.append(f"CELL {r['id']} n={r['n']} cls={r['cls']} ptag={r['ptag']} otag={r['otag']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']} nondet={r['nondet']} plen={r['plen']} olen={r['olen']}"
             f"{pinok}{mok} phdr={r.get('phdr')} ohdr={r.get('ohdr')} fdiff={r.get('fdiff')} "
             f"plast={r.get('plast')}")

def cnt(rs, pred):
    return sum(1 for r in rs if pred(r))

m7 = [r for r in rows if r["cls"] == "merge7"]
flips = [r for r in m7 if r["id"].split("-")[0] in ("lead1", "lead1solo", "lead1len", "lead1esc")]
frozen = [r for r in m7 if r["id"].split("-")[0] in ("lead2", "litsingle", "singleton3")]
modecells = [r for r in m7 if "modeok" in r]
L.append(f"MERGE7 cells={len(m7)} port_COMP={cnt(m7, lambda r: r['ptag'] == 'COMP')} "
         f"pinok={cnt(m7, lambda r: r['plen'] == r['pin'])}/{len(m7)} "
         f"modeok={cnt(modecells, lambda r: r['modeok'])}/{len(modecells)} "
         f"self={cnt(m7, lambda r: r['self'] == 'PASS')}/{len(m7)} "
         f"o_dec_p={cnt(m7, lambda r: r['o_dec_p'] == 'PASS')}/{len(m7)} "
         f"p_dec_o={cnt(m7, lambda r: r['p_dec_o'] == 'PASS')}/{len(m7)} "
         f"ident={cnt(m7, lambda r: r['ident'])} nondet={cnt(m7, lambda r: r['nondet'])} "
         f"crash={cnt(m7, lambda r: r['ptag'].startswith('exit') or r['ptag'] == 'EMPTY')}")
L.append(f"FLIPS cells={len(flips)} ident={cnt(flips, lambda r: r['ident'])} "
         f"sizedelta={sorted(set(r['plen'] - r['olen'] for r in flips if r['plen'] > 0 and r['olen'] > 0))} "
         f"fdiffs={sorted(set(r.get('fdiff') for r in flips))}")
L.append(f"FROZEN cells={len(frozen)} ident={cnt(frozen, lambda r: r['ident'])} "
         f"pinok={cnt(frozen, lambda r: r['plen'] == r['pin'])}/{len(frozen)}")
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
for r in m7 + xtra:
    if not r["ident"] and r["ptag"] == "COMP" and r["otag"] == "COMP":
        L.append(f"HEX {r['id']} p={r['phex']}")
        L.append(f"HEX {r['id']} o={r['ohex']}")
for r in m7 + xtra:
    if not r["ident"] and (r["ptag"] != r["otag"]):
        L.append(f"TAGDELTA {r['id']} ptag={r['ptag']} otag={r['otag']} "
                 f"plen={r['plen']} olen={r['olen']} self={r['self']} "
                 f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']}")
open(os.path.join(OUT, "TOKREPEAT.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
