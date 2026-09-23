#!/usr/bin/env python3
"""R20 TC2 durability: FLIP pin + 216 proxy sweep + veto proxies + term legs."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *

LOG = []
def log(s): LOG.append(s); print(s, flush=True)

A,B,C,D,E,X,Y,Z,Q,W = (bytes([c]) for c in
    (0x41,0x42,0x43,0x44,0x45,0x58,0x59,0x5A,0x51,0x57))

def run_cell(name, raw, expect_size=None, expect_tag=None):
    """Emit x3 sels + framing + SELF + PINSEL + determ + e00. Returns (comp?, ok)."""
    em = emit_all(raw)
    rcs = {s: em[s][0] for s in SELS}
    outs = {s: em[s][1] for s in SELS}
    sizes = {s: len(outs[s]) for s in SELS}
    tags = {}
    ok = True
    if not all(v == 0 for v in rcs.values()):
        log(f"  {name}: ENC-RC-FAIL {rcs}"); return None, False
    for s in SELS:
        try:
            p = parse_single(outs[s]); tags[s] = p["tag"]
        except ValueError as e:
            log(f"  {name}: FRAMING-FAIL {s}: {e}"); return None, False
    if len(set(tags.values())) != 1:
        log(f"  {name}: MIXED-TAG {tags} sizes {sizes}"); ok = False
    tag = tags["e05"]
    if expect_tag is not None and tag != expect_tag:
        log(f"  {name}: TAG-FLIP got {tag} want {expect_tag} sizes {sizes}"); ok = False
    if expect_size is not None:
        for s in SELS:
            if sizes[s] != expect_size:
                log(f"  {name}: SIZE-FLIP {s} got {sizes[s]} want {expect_size}"); ok = False
    if tag == 1:
        for s in SELS:
            p = parse_single(outs[s])
            if p["ds"] != len(raw): log(f"  {name}: DS-FLIP {s}"); ok = False
    else:
        for s in SELS:
            if sizes[s] != len(raw) + 6: log(f"  {name}: RAW-SIZE-FLIP {s}"); ok = False
    for s in SELS:
        good, rc, ln = self_exact(raw, outs[s])
        if not good: log(f"  {name}: SELF-FAIL {s} rc={rc} ln={ln}"); ok = False
    # PINSEL + determ
    pi = pinsel_ident(em)
    em2 = emit_all(raw)
    det = all(em[s][1] == em2[s][1] for s in SELS)
    # e00 leg
    rc0, out0 = enc(raw, "e00")
    e00ok = rc0 == 0
    try:
        p0 = parse_single(out0)
        e00ok = e00ok and p0["tag"] == 0 and len(out0) == len(raw) + 6
    except ValueError:
        e00ok = False
    if e00ok:
        good0, _, _ = self_exact(raw, out0)
        e00ok = good0
    return (tag, sizes, pi, det, e00ok), ok

# ---- 1. FLIP pin (certain input, R19/M35 size 31B tag01 x3) ----
log("== FLIP n31 [A14,X2,B14,Y1] ==")
flip = A*14 + X*2 + B*14 + Y*1
assert len(flip) == 31
res, ok = run_cell("FLIP", flip, expect_size=31, expect_tag=1)
flip_ok = ok
if res and res[0] == 1:
    em = emit_all(flip)
    for s in SELS:
        p = parse_single(em[s][1])
        log(f"  FLIP {s}: size={p['total']} tag=01 ds={p['ds']} bo={p['bo']} fo={p['fo']} "
            f"modes={p['modes']:#06x} tok={p['tokc']} len={p['lenc']} lit={p['litc']} dist={p['distc']}")
    log(f"  FLIP PINSEL-ident={res[2]} determ={res[3]} e00-RAW-SELF={res[4]}")
log(f"FLIP-VERDICT: {'PASS' if flip_ok else 'FAIL'}")

# ---- 2. Proxy sweep 216: L1-4 x R1..9 x 2 trail-bytes x 3 sels ----
log("== proxy sweep 216 ==")
LIVES = {
    "L1": A*14 + X*2 + B*14,
    "L2": A*12 + X*1 + B*12 + Y*2 + C*12,
    "L3": A*10 + X*1 + B*10 + Y*1 + C*10 + Z*2 + D*10,
    "L4": A*8 + X*1 + B*8 + Y*1 + C*8 + Z*1 + D*8 + W*2 + E*8,
}
TRAILS = {"Tq": Q, "Ty": Y}
comp = veto = 0
bad = 0
pinsel_mix = 0
matrix = {}
for ln, live in LIVES.items():
    for R in range(1, 10):
        for tn, tb in TRAILS.items():
            raw = live + tb*R
            em = emit_all(raw)
            if not all(em[s][0] == 0 for s in SELS):
                log(f"  SWEEP {ln} R{R} {tn}: ENC-RC-FAIL"); bad += 1; continue
            try:
                tags = {s: parse_single(em[s][1])["tag"] for s in SELS}
            except ValueError as e:
                log(f"  SWEEP {ln} R{R} {tn}: FRAMING-FAIL {e}"); bad += 1; continue
            if len(set(tags.values())) != 1:
                pinsel_mix += 1; log(f"  SWEEP {ln} R{R} {tn}: MIXED-TAG {tags}")
            t = tags["e05"]
            matrix.setdefault((ln, R), {})[tn] = t
            if t == 1: comp += 1
            else:
                veto += 1
                for s in SELS:
                    if len(em[s][1]) != len(raw) + 6:
                        log(f"  SWEEP {ln} R{R} {tn}: RAW-SIZE-FLIP {s}"); bad += 1
            for s in SELS:
                good, rc, ln2 = self_exact(raw, em[s][1])
                if not good: log(f"  SWEEP {ln} R{R} {tn}: SELF-FAIL {s}"); bad += 1
            if not pinsel_ident(em):
                # sizes may still match; record non-ident (INFO, R19 goldens were ident)
                pass
log(f"sweep: COMP={comp} RAW={veto} (of 72 families x3 sels = 216 emissions; "
    f"families COMP={sum(1 for k,v in matrix.items() if v['Tq']==1)} Tq / "
    f"{sum(1 for k,v in matrix.items() if v['Ty']==1)} Ty)")
for ln in sorted(LIVES):
    row = " ".join(f"R{R}:{'C' if matrix[(ln,R)]['Tq']==1 else 'R'}{'C' if matrix[(ln,R)]['Ty']==1 else 'R'}"
                   for R in range(1, 10))
    log(f"  {ln}: {row}")
log(f"sweep mixed-tag families={pinsel_mix} self/framing failures={bad}")
# litc boundary probe on one COMP per family
for ln, live in LIVES.items():
    for R in (1, 5, 9):
        raw = live + Q*R
        rc, out = enc(raw, "e05")
        try:
            p = parse_single(out)
            if p["tag"] == 1:
                log(f"  boundary {ln} R{R}: COMP size={p['total']} litc={p['litc']} tokc={p['tokc']} modes={p['modes']:#06x}")
            else:
                log(f"  boundary {ln} R{R}: RAW n+6={len(out)}")
        except ValueError as e:
            log(f"  boundary {ln} R{R}: PARSE-FAIL {e}")

# ---- 3. veto proxies (expect RAW n+6 + SELF; directions INFO) ----
log("== veto proxies ==")
VETOES = {
    "V-multi": A*10 + X*2 + B*10 + Y*2 + C*10 + Z*1,   # two r2
    "V-adj": A*12 + X*1 + Y*1 + B*12 + Z*2 + C*12 + Q*1, # adjacent shorts
    "V-R10": A*14 + X*2 + B*14 + Y*10,                  # R=10 trailing
    "V-tier2": A*5 + X*2 + B*5 + Y*1,                   # tiny
    "V-blocked": A*30 + X*2 + B*2 + Y*1,                # short rem
}
veto_ok = True
for vn, raw in VETOES.items():
    res, ok = run_cell(vn, raw)
    if res is None: veto_ok = False; continue
    t = res[0]
    log(f"  {vn} n={len(raw)}: {'COMP' if t==1 else 'RAW'} sizes={res[1]} pinsel={res[2]} det={res[3]} e00={res[4]} ok={ok}")
    if not ok: veto_ok = False
log(f"VETO-VERDICT: {'PASS' if veto_ok else 'FAIL'} (directions INFO, proxies not R19-byte-replay)")

# ---- 4. term legs on FLIP-family R-sweep (tok tail + len tail) ----
log("== term legs (FLIP-live + Y*R) ==")
live = A*14 + X*2 + B*14
for R in (1, 2, 3, 5, 9):
    raw = live + Y*R
    rc, out = enc(raw, "e05")
    try:
        p = parse_single(out)
    except ValueError as e:
        log(f"  R{R}: PARSE-FAIL {e}"); continue
    if p["tag"] != 1:
        log(f"  R{R}: RAW (veto side)"); continue
    fo, bo = p["fo"], p["bo"]
    # lanes region [bo, fo); tok/len lanes RAW: layout lit|tok|len; find tok tail via footer counts is
    # lane-internal; black-box: report last bytes before footer + footer
    tail = out[bo:fo]
    log(f"  R{R}: COMP size={p['total']} litc={p['litc']} tokc={p['tokc']} lenc={p['lenc']} "
        f"modes={p['modes']:#06x} tail(hex)={tail.hex()}")

log("TC2-DURABLE-DONE")
with open(os.path.join(HERE, "TC2-R20.txt"), "w") as f:
    f.write("\n".join(LOG) + "\n")
