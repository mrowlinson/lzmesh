#!/usr/bin/env python3
"""COMP-VERIFY round6 SHAPE-P-SUF proof. Black-box stdio vs port_cli + oracle_probe.
Families: A = merge family tile(bytes(range(p))); B = independent LCG-offset family.
Legs per cell: port tag, self-exact, oracle-accepts, byte-ident, determinism.
Plus: boundaries, len-esc, L0-exclusion, G4-short, harmonic-guard, p31/e01 delta pin.
Exit 0 always; verdict in SHAPESUF.txt."""
import json, os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round10/bin-freeze/port_cli"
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

def hdr(enc):
    """Parse COMP header: tag(1) ds u32LE bo u16LE fo u16LE. Returns (ds,bo,fo) or None."""
    if len(enc) < 9 or enc[0] != 0x01:
        return None
    ds = struct.unpack("<I", enc[1:5])[0]
    bo = struct.unpack("<H", enc[5:7])[0]
    fo = struct.unpack("<H", enc[7:9])[0]
    return (ds, bo, fo)

def tileA(p, n):
    pat = bytes(range(p))
    q, r = divmod(n, p)
    return pat * q + pat[:r]

def tileB(p, n):
    pat = bytes([(i * 37 + 11) % 256 for i in range(p)])
    q, r = divmod(n, p)
    return pat * q + pat[:r]

def cell(cid, sel, data, expect=None):
    n = len(data)
    slack = n + 1024
    prc, penc = run_cli(PORT, "enc", sel, data)
    orc, oenc = run_cli(ORACLE, "enc", sel, data)
    ptag, otag = tag_of(penc, prc), tag_of(oenc, orc)
    prc2, penc2 = run_cli(PORT, "enc", sel, data)
    nondet = (penc != penc2 or prc != prc2)
    r = {"id": cid, "sel": sel, "n": n, "ptag": ptag, "otag": otag,
         "plen": len(penc) if prc == 0 else -1,
         "olen": len(oenc) if orc == 0 else -1,
         "nondet": nondet, "expect": expect}
    if prc == 0:
        drc, dout = run_cli(PORT, "dec", sel, penc, slack)
        r["self"] = "PASS" if (drc == 0 and dout == data) else f"exit-{drc}"
        xrc, xout = run_cli(ORACLE, "dec", sel, penc, slack)
        r["o_dec_p"] = "PASS" if (xrc == 0 and xout == data) else f"exit-{xrc}"
    else:
        r["self"] = r["o_dec_p"] = "NOENC"
    if orc == 0:
        yrc, yout = run_cli(PORT, "dec", sel, oenc, slack)
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
    else:
        r["p_dec_o"] = "NOENC"
    r["ident"] = (prc == 0 and orc == 0 and penc == oenc)
    if ptag == "COMP":
        h = hdr(penc)
        r["phdr"] = h
    if otag == "COMP":
        h = hdr(oenc)
        r["ohdr"] = h
    return r

rows = []
# main sweeps: p9..32 x n100 x e01/e05/e09, both families
for fam, fn in (("A", tileA), ("B", tileB)):
    for p in range(9, 33):
        for sel in ("e01", "e05", "e09"):
            rows.append(cell(f"p{p}-n100-{sel}-fam{fam}", sel, fn(p, 100)))
# boundaries (both families, e05 + full-sel p9 edge)
for fam, fn in (("A", tileA), ("B", tileB)):
    rows.append(cell(f"p9-n35-e05-fam{fam}", "e05", fn(9, 35), "RAW?"))
    rows.append(cell(f"p9-n36-e05-fam{fam}", "e05", fn(9, 36), "COMP?"))
    rows.append(cell(f"p32-n58-e05-fam{fam}", "e05", fn(32, 58), "RAW?"))
    rows.append(cell(f"p32-n59-e05-fam{fam}", "e05", fn(32, 59), "input-dep"))
    for sel in ("e01", "e09"):
        rows.append(cell(f"p9-n35-{sel}-fam{fam}", sel, fn(9, 35), "RAW?"))
        rows.append(cell(f"p9-n36-{sel}-fam{fam}", sel, fn(9, 36), "COMP?"))
# len-esc (both families, e05)
for fam, fn in (("A", tileA), ("B", tileB)):
    rows.append(cell(f"p12-n200-e05-fam{fam}", "e05", fn(12, 200), "COMP-lc2?"))
    rows.append(cell(f"p9-n400-e05-fam{fam}", "e05", fn(9, 400), "COMP-lc6?"))
# L0 exclusion: p-periodic at e00 must stay RAW
for fam, fn in (("A", tileA), ("B", tileB)):
    rows.append(cell(f"p9-n100-e00-fam{fam}", "e00", fn(9, 100), "RAW"))
    rows.append(cell(f"p32-n100-e00-fam{fam}", "e00", fn(32, 100), "RAW"))
# G4 short: period-9 short (ml<=38) stays RAW by design
g4 = (b"AABCDEFGA" * 5)[:40]
rows.append(cell("g4short-p9-n40-e05", "e05", g4, "RAW"))
rows.append(cell("g4short-p9-n40-e01", "e01", g4, "RAW"))
# harmonic guard: p2/p4/p6 stay u12 shape (fo==bo); p12 is u18 shape (fo==bo+5)
for p in (2, 4, 6, 12):
    pat = bytes(range(p))
    d = (pat * ((100 // p) + 1))[:100]
    rows.append(cell(f"harm-p{p}-n100-e05", "e05", d,
                     "u12:fo==bo" if p <= 8 else "u18:fo==bo+5"))
# p31/e01 delta pin (merge's single non-ident)
rows.append(cell("pin-p31-n100-e01-famA", "e01", tileA(31, 100)))

with open(os.path.join(OUT, "shapesuf.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
def cnt(pred):
    return sum(1 for r in rows if pred(r))
for fam in ("A", "B"):
    sub = [r for r in rows if r["id"].endswith(f"-fam{fam}") and "-n100-" in r["id"]
           and r["sel"] in ("e01", "e05", "e09") and r["id"][1:3].isdigit()
           and 9 <= int(r["id"].split("-")[0][1:]) <= 32]
    comp = [r for r in sub if r["ptag"] == "COMP"]
    L.append(f"FAM{fam} sweep72: cells={len(sub)} port_COMP={len(comp)} "
             f"self={sum(1 for r in comp if r['self']=='PASS')}/{len(comp)} "
             f"o_dec_p={sum(1 for r in comp if r['o_dec_p']=='PASS')}/{len(comp)} "
             f"p_dec_o={sum(1 for r in sub if r['p_dec_o']=='PASS')}/{len(sub)} "
             f"ident={sum(1 for r in sub if r['ident'])}/{len(sub)} "
             f"nondet={sum(1 for r in sub if r['nondet'])}")
    for r in sorted(sub, key=lambda r: r["id"]):
        if r["ptag"] != "COMP":
            L.append(f"  RAW {r['id']} otag={r['otag']} self={r['self']} "
                     f"o_dec_p={r['o_dec_p']} plen={r['plen']} olen={r['olen']}")
    for r in sorted(sub, key=lambda r: r["id"]):
        if r["ptag"] == "COMP" and (r["self"] != "PASS" or r["o_dec_p"] != "PASS"):
            L.append(f"  MISS {r['id']} self={r['self']} o_dec_p={r['o_dec_p']}")
    for r in sorted(sub, key=lambda r: r["id"]):
        if not r["ident"] and r["n"] > 0:
            L.append(f"  NONIDENT {r['id']} ptag={r['ptag']} otag={r['otag']} "
                     f"plen={r['plen']} olen={r['olen']} phdr={r.get('phdr')} ohdr={r.get('ohdr')}")
for r in rows:
    if "-n35-" in r["id"] or "-n36-" in r["id"] or "-n58-" in r["id"] or "-n59-" in r["id"] \
       or "-n200-" in r["id"] or "-n400-" in r["id"] or "-e00-" in r["id"] \
       or r["id"].startswith("g4short") or r["id"].startswith("harm") or r["id"].startswith("pin-"):
        L.append(f"AUX {r['id']} ptag={r['ptag']} otag={r['otag']} self={r['self']} "
                 f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} ident={r['ident']} "
                 f"plen={r['plen']} olen={r['olen']} phdr={r.get('phdr')} ohdr={r.get('ohdr')} "
                 f"expect={r['expect']}")
L.append(f"TOTAL cells={len(rows)} nondet={cnt(lambda r: r['nondet'])} "
         f"crash={cnt(lambda r: r['ptag'].startswith('exit') or r['ptag']=='EMPTY')}")
open(os.path.join(OUT, "SHAPESUF.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
