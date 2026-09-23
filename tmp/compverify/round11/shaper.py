#!/usr/bin/env python3
"""COMP-VERIFY round7 SHAPE-R proof (M22/u19). Black-box stdio vs port_cli + oracle_probe.
Families: A = runs of 0x41+i; B = LCG-offset run bytes. k-run inputs, all runs >= 3.
Legs per cell: port tag, self-exact, oracle-accepts (o_dec_p), p_dec_o,
byte-ident, determinism, header (ds,bo,fo).
Exit 0 always; verdict in SHAPER.txt."""
import json, os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round11/bin-freeze/port_cli"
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
    if len(enc) < 9 or enc[0] != 0x01:
        return None
    ds = struct.unpack("<I", enc[1:5])[0]
    bo = struct.unpack("<H", enc[5:7])[0]
    fo = struct.unpack("<H", enc[7:9])[0]
    return (ds, bo, fo)

def runsA(lengths):
    out = bytearray()
    for i, r in enumerate(lengths):
        out += bytes([0x41 + (i % 26)]) * r
    return bytes(out)

def runsB(lengths):
    out = bytearray()
    for i, r in enumerate(lengths):
        out += bytes([(i * 37 + 11) % 256]) * r
    return bytes(out)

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
        r["phdr"] = hdr(penc)
        r["phex"] = penc.hex()
    if otag == "COMP":
        r["ohdr"] = hdr(oenc)
        r["ohex"] = oenc.hex()
    return r

rows = []
FAMS = (("A", runsA), ("B", runsB))
K2 = [(3,3),(3,12),(12,3),(12,12),(5,5),(4,7),(20,20),(100,100),(300,12),(12,300)]
for fam, fn in FAMS:
    for lens in K2:
        for sel in ("e01", "e05", "e09"):
            rows.append(cell(f"k2-{'+'.join(map(str,lens))}-{sel}-fam{fam}", sel, fn(lens)))
KK = [(12,12,12),(3,5,8),(4,4,4,4),(10,10,10,10,10),(4,)*8,(3,)*10]
for fam, fn in FAMS:
    for lens in KK:
        for sel in ("e01", "e05", "e09"):
            rows.append(cell(f"k{len(lens)}-{'+'.join(map(str,lens))}-{sel}-fam{fam}", sel, fn(lens)))
# e00 exclusion: must stay RAW (Huffman-lit gap, open per lane)
for fam, fn in FAMS:
    for lens in [(12,12),(100,100),(3,3,3)]:
        rows.append(cell(f"e00-{'+'.join(map(str,lens))}-fam{fam}", "e00", fn(lens), "RAW"))
# vetoes (lane fail-safe RAW): TIER-1 n6, TIER-2 n20, D==fo n15, short-run, k>10, boundary n22
VETO = [((3,3),"TIER-1?"),((10,10),"TIER-2?"),((5,5,5),"D==fo?"),
        ((12,2,12),"short-run?"),((5,)*11,"k>10?"),((11,11),"boundary?")]
for fam, fn in FAMS:
    for lens, why in VETO:
        rows.append(cell(f"veto-{'+'.join(map(str,lens))}-e05-fam{fam}", "e05", fn(lens), "RAW?"+why))
for sel in ("e01", "e09"):
    rows.append(cell(f"veto-11+11-{sel}-famA", sel, runsA((11,11)), "RAW?boundary?"))
# harmonic guards: frozen shapes must not move
for n in (22, 64, 100):
    rows.append(cell(f"harm-run{n}-e05", "e05", b"A" * n, "u9"))
for sel in ("e01", "e09"):
    rows.append(cell(f"harm-run100-{sel}", sel, b"A" * 100, "u9"))
rows.append(cell("harm-p2-n100-e05", "e05", (b"AB" * 50)[:100], "u12:fo==bo"))
rows.append(cell("harm-aaba100-e05", "e05", b"AABA" * 25, "u15"))
rows.append(cell("harm-p9-n100-e05", "e05", (bytes(range(9)) * 12)[:100], "u18:fo==bo+5"))

with open(os.path.join(OUT, "shaper.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
def cnt(pred):
    return sum(1 for r in rows if pred(r))
for fam in ("A", "B"):
    sub = [r for r in rows if r["id"].endswith(f"-fam{fam}") and (r["id"].startswith("k2-") or r["id"].startswith("k")) and "-e0" in r["id"] and not r["id"].startswith("veto") and not r["id"].startswith("e00")]
    # k-sweep = k2-* + kN-* cells of this family
    sub = [r for r in rows if r["id"].endswith(f"-fam{fam}") and (r["id"].startswith("k2-") or (r["id"].startswith("k") and r["id"][1].isdigit()))]
    comp = [r for r in sub if r["ptag"] == "COMP"]
    L.append(f"FAM{fam} sweep: cells={len(sub)} port_COMP={len(comp)} "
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
        if not r["ident"]:
            L.append(f"  NONIDENT {r['id']} ptag={r['ptag']} otag={r['otag']} "
                     f"plen={r['plen']} olen={r['olen']} phdr={r.get('phdr')} ohdr={r.get('ohdr')}")
for r in rows:
    if r["id"].startswith("veto") or r["id"].startswith("e00-") or r["id"].startswith("harm"):
        L.append(f"AUX {r['id']} ptag={r['ptag']} otag={r['otag']} self={r['self']} "
                 f"o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} ident={r['ident']} "
                 f"plen={r['plen']} olen={r['olen']} phdr={r.get('phdr')} ohdr={r.get('ohdr')} "
                 f"expect={r['expect']}")
L.append(f"TOTAL cells={len(rows)} nondet={cnt(lambda r: r['nondet'])} "
         f"crash={cnt(lambda r: r['ptag'].startswith('exit') or r['ptag']=='EMPTY')}")
open(os.path.join(OUT, "SHAPER.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
