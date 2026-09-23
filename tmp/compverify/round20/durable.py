#!/usr/bin/env python3
"""R20 durability: freeze + TRAIL + ladder + R12CD/TC1 proxies + CLI + multi-block."""
import sys, os, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *

LOG = []
def log(s): LOG.append(s); print(s, flush=True)
fails = []

A,B,C,X,Y,Z = (bytes([c]) for c in (0x41,0x42,0x43,0x58,0x59,0x5A))

def walk_multi(b):
    """Walk container: returns (blocks, total_ds, end_exact). Raises on framing error."""
    off, blocks, ds_tot = 0, 0, 0
    while True:
        if off >= len(b): raise ValueError("no END")
        tag = b[off]
        if tag == 0xFF:
            if off != len(b)-1: raise ValueError("trailing past END")
            return blocks, ds_tot, True
        if tag == 0x00:
            ds = struct.unpack_from("<I", b, off+1)[0]
            off += 1+4+ds; blocks += 1; ds_tot += ds
        elif tag == 0x01:
            ds = struct.unpack_from("<I", b, off+1)[0]
            bo = struct.unpack_from("<H", b, off+5)[0]
            fo = struct.unpack_from("<H", b, off+7)[0]
            off += fo+10; blocks += 1; ds_tot += ds
        else:
            raise ValueError(f"bad tag {tag:#x} at {off}")

def cell(name, raw, sel, expect_size=None, expect_tag=None, multi=False):
    rc, out = enc(raw, sel)
    if rc != 0:
        log(f"  {name} {sel}: ENC-RC={rc} ***"); fails.append(name+sel); return None
    sz = len(out)
    sok = True
    if expect_size is not None and sz != expect_size:
        log(f"  {name} {sel}: SIZE {sz} want {expect_size} ***"); fails.append(name+sel+"-size"); sok = False
    try:
        if multi:
            nb, ds, ee = walk_multi(out)
            if ds != len(raw):
                log(f"  {name} {sel}: WALK-DS {ds} != n {len(raw)} ***"); fails.append(name+sel); sok=False
            tag = out[0]
        else:
            p = parse_single(out)
            tag = p["tag"]
            if expect_tag is not None and tag != expect_tag:
                log(f"  {name} {sel}: TAG {tag} want {expect_tag} ***"); fails.append(name+sel); sok=False
            if tag == 1 and p["ds"] != len(raw):
                log(f"  {name} {sel}: DS-FLIP ***"); fails.append(name+sel); sok=False
    except ValueError as e:
        log(f"  {name} {sel}: FRAMING-FAIL {e} ***"); fails.append(name+sel); return None
    good, drc, ln = self_exact(raw, out)
    if not good:
        log(f"  {name} {sel}: SELF-FAIL rc={drc} outlen={ln} ***"); fails.append(name+sel+"-self"); sok=False
    # determ
    rc2, out2 = enc(raw, sel)
    if out2 != out:
        log(f"  {name} {sel}: NONDET ***"); fails.append(name+sel+"-nondet"); sok=False
    if sok: log(f"  {name} {sel}: {sz}B tag={tag:#04x} SELF-exact determ OK")
    return out

# ---- freeze battery (R19 sizes) ----
log("== freeze battery ==")
FREEZE = [
    ("run22", A*22, "e05", 23, 1),
    ("run22-e01", A*22, "e01", 23, 1),
    ("run22-e09", A*22, "e09", 23, 1),
    ("altAB23", (A+B)*11+A, "e05", 24, None),
    ("u19n24", A*12+B*12, "e05", 25, 1),
    ("u19n24-e01", A*12+B*12, "e01", 25, 1),
    ("u28n39", bytes([0x23]*32+[0xAA]*3+[0xBB]*4), "e05", 32, 1),
    ("AABA100", (A+A+B+A)*25, "e05", 28, 1),
    ("p9n100", bytes(list(range(9))*11+list(range(1))), "e05", 38, 1),
    ("p9n100-e01", bytes(list(range(9))*11+list(range(1))), "e01", 38, 1),
]
for nm, raw, sel, sz, tag in FREEZE:
    cell(nm, raw, sel, sz, tag)
log("== multi-block freeze (walk + SELF) ==")
cell("o53", bytes(22027), "e00", 53, None, multi=True)
cell("o79", bytes(62880), "e00", 79, None, multi=True)
cell("sliver16394", bytes(16394), "e00", 41, None, multi=True)
# multi-block header sanity on o79
rc, o79 = enc(bytes(62880), "e00")
if rc == 0:
    ds1 = struct.unpack_from("<I", o79, 1)[0]
    log(f"  o79 blk1 ds={ds1} (expect 16385)")

# ---- enc0/enc1 ----
log("== enc0/enc1 ==")
for nm, raw, sel, sz in (("enc0", b"", "e05", 1), ("enc1", b"A", "e05", 7), ("enc1-e01", b"A", "e01", 7)):
    cell(nm, raw, sel, sz, 0 if raw else None)

# ---- CLI invalid 5/5 ----
log("== CLI invalid ==")
for args in (["enc","e02"],["enc","e0f"],["enc","1"],["enc","0"],["dec","e02"]):
    rc, out = run(args, b"")
    ok = (rc == 10)
    log(f"  {' '.join(args)}: rc={rc} {'OK' if ok else '***'}")
    if not ok: fails.append("cli-"+"-".join(args))

# ---- TRAIL: T0 certain + ladder + TIER ----
log("== TRAIL T0 + ladder ==")
T0 = A*9+B*9+C*9+Y*1
outs = {}
for sel in SELS:
    o = cell(f"T0", T0, sel, 28, 1)
    outs[sel] = o
if outs["e01"] == outs["e05"] == outs["e09"]:
    log("  T0 PINSEL-ident OK")
else:
    log("  T0 PINSEL-DIFF ***"); fails.append("T0-pinsel")
LADDER_WANT = {1:25,2:26,3:28,4:29,5:30,6:31,7:32,8:33,9:34}
for R in range(1,10):
    raw = A*30 + B*R
    cell(f"A30+R{R}", raw, "e05", LADDER_WANT[R], 1)
cell("RUN22+R1", A*22+B*1, "e05", 23+6, 0)
cell("N24+R1", A*12+B*12+C*1, "e05", 25+6, 0)

# ---- R12CD proxies (wide-gap exact-end; directions INFO) ----
log("== R12CD proxies ==")
for nm, raw in (("A30G5", A*30+X*5+B*10), ("lead3", X*3+A*30+B*5),
                ("REM9-r8", A*20+X*8+B*20), ("REM9-r9", A*20+X*9+B*20)):
    for sel in SELS:
        cell(f"{nm}", raw, sel)

# ---- TC1 proxy (short-live + trail; u30-path live check) ----
log("== TC1 proxy ==")
for nm, raw in (("TC1a", X*1+A*20+Y*1+B*20+Z*2), ("TC1b", X*2+A*15+Y*1+B*15+Z*5)):
    for sel in SELS:
        cell(nm, raw, sel)

log(f"DURABLE-VERDICT: {'0-flip' if not fails else 'FAILURES: '+str(fails)}")
log("DURABLE-DONE")
with open(os.path.join(HERE, "DURABLE-R20.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
