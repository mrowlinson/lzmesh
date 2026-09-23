#!/usr/bin/env python3
"""COMP-VERIFY round7 E2a split proof (M22/u20). Black-box stdio vs port_cli + oracle_probe.
L0 runs at e00 across the u20 budget schedule + sliver/absorb edges + o53/o79 pins
+ L1/5/9 no-split guards + small-single freeze pins.
Legs per cell: port tag, self-exact, oracle-accepts (o_dec_p), p_dec_o,
byte-ident, determinism, block-shape (header ds chain at asserted offsets).
Exit 0 always; verdict in E2A.txt."""
import json, os, struct, subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compverify/round7/bin-freeze/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
OUT = os.path.dirname(os.path.abspath(__file__))

def run_cli(cli, op, sel, data, dec_size=None, timeout=120):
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

def blocks(enc):
    """Parse L0-run multi-block shape. Returns ds list or None if layout differs."""
    if not enc or enc[0] != 0x01:
        return None
    n = len(enc)
    if n == 27:
        return [struct.unpack("<I", enc[1:5])[0]]
    if n == 53:
        if enc[27] != 0x01:
            return None
        return [struct.unpack("<I", enc[1:5])[0], struct.unpack("<I", enc[28:32])[0]]
    if n == 79:
        if enc[27] != 0x01 or enc[53] != 0x01:
            return None
        return [struct.unpack("<I", enc[1:5])[0], struct.unpack("<I", enc[28:32])[0],
                struct.unpack("<I", enc[54:58])[0]]
    return None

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
        if ptag == "COMP":
            r["pblocks"] = blocks(penc)
    else:
        r["self"] = r["o_dec_p"] = "NOENC"
    if orc == 0:
        yrc, yout = run_cli(PORT, "dec", sel, oenc, slack)
        r["p_dec_o"] = "PASS" if (yrc == 0 and yout == data) else f"exit-{yrc}"
        if otag == "COMP":
            r["oblocks"] = blocks(oenc)
    else:
        r["p_dec_o"] = "NOENC"
    r["ident"] = (prc == 0 and orc == 0 and penc == oenc)
    return r

rows = []
# schedule edges (0x41 texture)
for n, exp in [(22,"1x27"),(258,"1x27"),(259,"1x27"),(16384,"1x27"),(16385,"1x27"),
               (16393,"1x27-absorb"),(16394,"1x27-sliver"),(16395,"1x27-sliver"),
               (16396,"1x27-sliver"),(16397,"1x27-sliver"),(16398,"2blk-onset"),
               (16400,"2blk"),(22027,"o53-pin"),(32768,"2blk"),(32780,"2blk"),
               (49153,"2blk"),(49154,"2blk-absorb"),(49165,"2blk-absorb-max"),
               (49166,"3blk-onset"),(49170,"3blk"),(62880,"3blk"),(62881,"o79"),
               (65535,"3blk"),(65536,"RAW"),(100000,"RAW")]:
    rows.append(cell(f"L0-n{n}-e00", "e00", b"A" * n, exp))
# texture spread (zeros) on key schedule points
for n, exp in [(16398,"2blk-onset"),(22027,"o53-pin"),(49166,"3blk-onset"),
               (62881,"o79"),(65535,"3blk")]:
    rows.append(cell(f"L0-n{n}-e00-zeros", "e00", b"\x00" * n, exp))
# L1/5/9 no-split guards (R4 shows no split there; must stay single-27B ident)
for sel in ("e01", "e05", "e09"):
    for n in (22027, 62881):
        rows.append(cell(f"run{n}-{sel}-nosplit", sel, b"A" * n, "1x27-ident"))

with open(os.path.join(OUT, "e2a.jsonl"), "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")

L = []
for r in rows:
    L.append(f"CELL {r['id']} n={r['n']} ptag={r['ptag']} otag={r['otag']} "
             f"self={r['self']} o_dec_p={r['o_dec_p']} p_dec_o={r['p_dec_o']} "
             f"ident={r['ident']} plen={r['plen']} olen={r['olen']} "
             f"pblocks={r.get('pblocks')} oblocks={r.get('oblocks')} expect={r['expect']}")
def cnt(pred):
    return sum(1 for r in rows if pred(r))
comp = [r for r in rows if r["ptag"] == "COMP"]
L.append(f"TOTAL cells={len(rows)} port_COMP={len(comp)} "
         f"self={sum(1 for r in comp if r['self']=='PASS')}/{len(comp)} "
         f"o_dec_p={sum(1 for r in comp if r['o_dec_p']=='PASS')}/{len(comp)} "
         f"p_dec_o={cnt(lambda r: r['p_dec_o']=='PASS')} "
         f"ident={cnt(lambda r: r['ident'])} nondet={cnt(lambda r: r['nondet'])} "
         f"crash={cnt(lambda r: r['ptag'].startswith('exit') or r['ptag']=='EMPTY')}")
# shape-match rollup on 2-block + 3-block cells
for cls, pred in (("2blk", lambda r: r["plen"] == 53), ("3blk", lambda r: r["plen"] == 79)):
    sub = [r for r in rows if pred(r)]
    L.append(f"{cls}: cells={len(sub)} ident={sum(1 for r in sub if r['ident'])} "
             f"shape_match={sum(1 for r in sub if r.get('pblocks') is not None and r.get('pblocks') == r.get('oblocks'))} "
             f"o_dec_p={sum(1 for r in sub if r['o_dec_p']=='PASS')}")
open(os.path.join(OUT, "E2A.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
