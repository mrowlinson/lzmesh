#!/usr/bin/env python3
"""R20 B2 durability: over-long replicas + twin pairs + floors + B1 trio/edge + P0."""
import sys, os, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *

LOG = []
def log(s): LOG.append(s); print(s, flush=True)

A,B,X,Y = bytes([0x41]),bytes([0x42]),bytes([0x58]),bytes([0x59])

def lane_lens(p):
    m1, m2, m3, m4 = p["modes"]&7, (p["modes"]>>3)&7, (p["modes"]>>6)&7, (p["modes"]>>9)&7
    def ln(mode, cnt):
        if cnt == 0: return 0
        if mode == 0: return cnt
        if mode == 1: return 1
        return None
    ll, tl, nl, dl = ln(m1,p["litc"]), ln(m2,p["tokc"]), ln(m3,p["lenc"]), ln(m4,p["distc"])
    if None in (ll,tl,nl,dl): return None
    return ll, tl, nl, dl

def split_lanes(comp, p):
    """Return (lit, tok, lenb, dist) byte-strings of region [9,bo), or None if Huffman."""
    llens = lane_lens(p)
    if llens is None: return None
    ll, tl, nl, dl = llens
    reg = comp[9:p["bo"]]
    if len(reg) != ll+tl+nl+dl: return None
    lit = reg[:ll]; tok = reg[ll:ll+tl]; ln = reg[ll+tl:ll+tl+nl]; dist = reg[ll+tl+nl:]
    return lit, tok, ln, dist

def rebuild_with_len(comp, p, new_len):
    """Rebuild single COMP with new len-lane bytes (bo/fo shift)."""
    parts = split_lanes(comp, p)
    assert parts is not None
    lit, tok, _, dist = parts
    new_reg = lit + tok + new_len + dist
    delta = len(new_len) - (p["lenc"] if ((p["modes"]>>6)&7)==0 else 1)
    nbo, nfo = p["bo"]+delta, p["fo"]+delta
    footer = comp[p["fo"]:p["fo"]+10]
    out = bytearray()
    out += comp[0:5] + struct.pack("<H", nbo) + struct.pack("<H", nfo)
    out += new_reg + footer + b"\xff"
    return bytes(out)

def overlong(u):
    return b"\xff" + struct.pack("<I", u)

# ---- shapes: our own COMP emissions (distc==0 RAW lanes) ----
SHAPES = {
    "FLIP": A*14+X*2+B*14+Y*1,
    "T0": A*9+B*9+bytes([0x43])*9+Y*1,
    "L2R5": A*12+X*1+B*12+Y*2+bytes([0x43])*12+bytes([0x51])*5,
    "u19n24": A*12+B*12,
}
log("== B2 replicas (native-u over-long, expect ACCEPT byte-exact) ==")
rep_ok = rep_n = 0
for name, raw in SHAPES.items():
    for sel in SELS:
        rc, comp = enc(raw, sel)
        p = parse_single(comp)
        if p["tag"] != 1:
            log(f"  {name} {sel}: native RAW (skip)"); continue
        parts = split_lanes(comp, p)
        if parts is None:
            log(f"  {name} {sel}: Huffman lanes (skip)"); continue
        lit, tok, ln, dist = parts
        if len(ln) == 0:
            log(f"  {name} {sel}: lenc=0 (skip)"); continue
        u = ln[0]
        forge = rebuild_with_len(comp, p, overlong(u) + ln[1:])
        drc, dout = dec(forge, sel)
        rep_n += 1
        if drc == 0 and dout == raw:
            rep_ok += 1
            log(f"  {name} {sel}: u={u:#04x} ACCEPT byte-exact ({len(forge)}B)")
        else:
            log(f"  {name} {sel}: u={u:#04x} FAIL rc={drc} outlen={len(dout)} rawlen={len(raw)} ***")
log(f"REPLICA-VERDICT: {rep_ok}/{rep_n} byte-exact")

# ---- twin pairs on FLIP e05: over-long(u) vs 1B-twin(u), u=0..27+254 ----
log("== B2 twins FLIP-pos0 (over-long vs 1B-twin must AGREE) ==")
raw = SHAPES["FLIP"]
rc, comp = enc(raw, "e05")
p = parse_single(comp)
assert p["tag"] == 1
parts = split_lanes(comp, p)
lit, tok, ln, dist = parts
native_u = ln[0]
log(f"  native first-len u={native_u:#04x}, comp {len(comp)}B")
twin_ok = twin_n = 0
accept_pairs = refuse_pairs = 0
for u in list(range(28)) + [254]:
    twin = rebuild_with_len(comp, p, bytes([u]) + ln[1:])
    ol = rebuild_with_len(comp, p, overlong(u) + ln[1:])
    trc, tout = dec(twin, "e05")
    orc, oout = dec(ol, "e05")
    twin_n += 1
    if trc == 0 and orc == 0 and tout == oout:
        twin_ok += 1; accept_pairs += 1
        flag = "" if tout == raw else " (BOTH-ACCEPT-DIFF-FROM-RAW ***CHECK)"
        log(f"  u={u:3d}: ACCEPT-pair {len(tout)}B rawlen={len(raw)}{flag}")
        if tout != raw:
            log(f"    twin={tout.hex()[:80]} ol={oout.hex()[:80]}")
    elif trc != 0 and orc != 0:
        twin_ok += 1; refuse_pairs += 1
    else:
        log(f"  u={u:3d}: DIVERGE twin_rc={trc} ol_rc={orc} ***")
log(f"TWIN-VERDICT: {twin_ok}/{twin_n} agree ({accept_pairs} accept-pairs + {refuse_pairs} both-refuse)")

# ---- floors u>=255 (INFO: structural, no twin) ----
log("== floors u>=255 ==")
for u in (255, 256, 0x10000, 0xFFFFFFF6):
    ol = rebuild_with_len(comp, p, overlong(u) + ln[1:])
    orc, oout = dec(ol, "e05")
    log(f"  u={u:#010x}: rc={orc} outlen={len(oout)}")

# ---- B1 trio + edge map on single-L0 zeros-100 ----
log("== B1 trio + edge map (single-L0 zeros-100) ==")
z100 = bytes(100)
rc, comp = enc(z100, "e00")
log(f"  zeros-100 e00: rc={rc} size={len(comp)} hex={comp.hex()}")
try:
    p = parse_single(comp)
    log(f"  parse: tag={p['tag']} ds={p['ds']} bo={p['bo']} fo={p['fo']} modes={p['modes']:#06x} "
        f"tok={p['tokc']} len={p['lenc']} lit={p['litc']} dist={p['distc']}")
    if p["tag"] == 1 and p["bo"] == 12 and comp[10] == 0xC0:
        L0 = comp[11]
        log(f"  tok@10=0xc0 confirmed, L@11={L0} (expect 96)")
        base_rc, base_out = dec(comp, "e00")
        log(f"  base L={L0}: rc={base_rc} outlen={len(base_out)} exact={base_out==z100}")
        # trio
        for L, nm in ((96,"L=96"), (95,"L=95 lo-1"), (125,"L=125 hi+1")):
            f = bytearray(comp); f[11] = L
            frc, fout = dec(bytes(f), "e00")
            log(f"  trio {nm}: rc={frc} outlen={len(fout)}" + (f" exact={fout==z100}" if frc==0 else ""))
        # edge map 94..131
        acc = []
        for L in range(94, 132):
            f = bytearray(comp); f[11] = L
            frc, fout = dec(bytes(f), "e00")
            if frc == 0:
                acc.append((L, len(fout), fout == z100))
        log(f"  edge 94..131: accept-Ls={[(L,ln,ex) for L,ln,ex in acc]}")
        # R10-47 context: any L in 94..131 newly accepting vs R19 (ONLY 96)?
        log(f"  R19-M35 port-side: ONLY 96 accepted. M36 port-side: {[L for L,_,_ in acc]}")
    else:
        log("  B1 layout differs from M33 pin (bo/tok) — trio NOT FORGED, layout above")
except ValueError as e:
    log(f"  zeros-100 e00 parse: {e} (multi-block or RAW — trio via other path)")

# ---- P0: trunc / badEND / garbage refuse; spots accept ----
log("== P0 legs ==")
rc, comp = enc(A*22, "e05")
for nm, mut in (("trunc", comp[:-2]), ("badEND", comp[:-1]+b"\x00"), ("garbage", bytes(40))):
    mrc, mout = dec(mut, "e05")
    log(f"  {nm}: rc={mrc} outlen={len(mout)} (expect refuse rc=10)")
for nm, raw in (("run22", A*22), ("u19n24", A*12+B*12), ("flip", SHAPES["FLIP"])):
    rc, comp = enc(raw, "e05")
    good, drc, ln2 = self_exact(raw, comp)
    log(f"  spot {nm}: SELF-exact={good}")

log("B2-DURABLE-DONE")
with open(os.path.join(HERE, "B2-R20.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
