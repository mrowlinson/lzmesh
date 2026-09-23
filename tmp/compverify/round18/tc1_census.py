#!/usr/bin/env python3
"""R18 TC1 census on M34: 6 goldens x3 + vetoes x3 + 216 sweep.
Predictions from GAPLOG-u30 (sizes/modes/counts) + H5 identities.
Any COMP failing SELF or framing = REFUTE + name."""
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, dec, runs, alt, parse_comp, is_raw_n6, BYTES

SELS = ["e01", "e05", "e09"]
X, Y, Z, W, V, A, B, C = "X", "Y", "Z", "W", "V", "A", "B", "C"

# name -> (runs-spec, n, size, R, modes, tokc, litc)
GOLDENS = {
    "C1": ([(X,1),(A,30),(Y,1)], 32, 26, 1, 0x40, 2, 3),
    "C2": ([(A,20),(X,1),(B,20),(Y,1),(Z,1)], 43, 29, 2, 0x40, 3, 5),
    "C3": ([(X,2),(A,30),(Y,1),(Z,1),(W,1)], 35, 30, 3, 0x00, 2, 6),
    "C4": ([(A,20),(X,1),(B,20),(Y,1)], 42, 28, 1, 0x40, 3, 4),
    "C5": ([(X,1),(A,300),(Y,1)], 302, 30, 1, 0x00, 2, 3),
}
# C6 trailing XY*4
GOLDENS["C6"] = ([(Y,1),(A,30)] + [(X if i % 2 == 0 else Y,1) for i in range(8)],
                39, 34, 8, 0x00, 2, 10)

TERMM = {1: 0x40, 2: 0x80}  # R>=3 -> 0xC0

def term_tok_byte(comp, litc, tokc):
    toks = comp[9+litc:9+litc+tokc]
    return toks[-1] if toks else None

out = {"pins": [], "refutes": [], "pinmiss": []}
log = []

def check(cond, msg):
    log.append(("PASS" if cond else "FAIL") + " " + msg)
    return cond

# ---- 1. goldens ----
for name, (spec, n, size, R, modes, tokc, litc) in GOLDENS.items():
    data = runs(spec)
    assert len(data) == n, (name, len(data), n)
    expect_term = TERMM.get(R, 0xC0)
    per_sel_bytes = {}
    for sel in SELS:
        rc, comp = enc(data, sel)
        tag = f"{name}/{sel}"
        if not check(rc == 0 and len(comp) == size, f"{tag} size {len(comp)}=={size}"):
            out["pinmiss"].append(f"{tag} size {len(comp)}!={size}")
            continue
        p = parse_comp(comp, n)
        if not check(p.get("ok"), f"{tag} framing {p.get('err','ok')}"):
            out["refutes"].append(f"{tag} framing-{p.get('err')}"); continue
        ok = True
        ok &= check(p["modes"] == modes, f"{tag} modes {p['modes']:#x}=={modes:#x}")
        ok &= check(p["tokc"] == tokc, f"{tag} tokc {p['tokc']}=={tokc}")
        ok &= check(p["litc"] == litc, f"{tag} litc {p['litc']}=={litc}")
        ok &= check(p["distc"] == 0, f"{tag} distc 0")
        ok &= check(p["bo"] == p["fo"], f"{tag} bo==fo {p['bo']}")
        tt = term_tok_byte(comp, p["litc"], p["tokc"])
        ok &= check(tt == expect_term, f"{tag} termtok {tt:#x}=={expect_term:#x}" if tt is not None else f"{tag} termtok MISSING")
        if not ok:
            out["pinmiss"].append(tag); continue
        per_sel_bytes[sel] = comp
        rc2, back = dec(comp)
        if not check(rc2 == 0 and back == data, f"{tag} SELF-exact"):
            out["refutes"].append(f"{tag} SELF-FAIL"); continue
        rc3, comp2 = enc(data, sel)
        check(rc3 == 0 and comp2 == comp, f"{tag} determinism")
        rc4, back4 = dec(comp, cap=n + 1024)
        check(rc4 == 0 and back4 == data, f"{tag} SELF-envcap")
        out["pins"].append(tag)
    if len(per_sel_bytes) == 3:
        b = list(per_sel_bytes.values())
        check(b[0] == b[1] == b[2], f"{name} PINSEL e01==e05==e09")
    # e00 RAW
    rc0, raw0 = enc(data, "e00")
    check(rc0 == 0 and is_raw_n6(raw0, n), f"{name}/e00 RAW n+6")
    rcd, backd = dec(raw0)
    check(rcd == 0 and backd == data, f"{name}/e00 SELF")

# ---- 2. vetoes ----
def trail_seq(letters, r):
    return [(letters[i % len(letters)], 1) for i in range(r)]

VETOES = {
    # name -> (spec, n, expect, note)
    "V-tier2": ([(A,12),(X,1),(B,12),(Y,1)], 26, "RAW", "TIER 27>26"),
    "V-R10": ([(X,1),(A,30)] + trail_seq([Y,Z,W,V], 10), 41, "RAW", "HUF litc12"),
    "V-interior2": ([(A,20),(X,2),(B,20),(Y,1)], 43, "RAW", "r==2"),
    "V-adj": ([(A,20),(X,1),(Y,1),(B,20),(Z,1)], 43, "RAW", "adjacent"),
    "V-blocked": ([(X,1),(A,9),(Y,1)], 11, "RAW", "rem8<9"),
    "V-exact-u21": ([(X,1),(A,30),(B,30)], 61, "COMP-u21", "u21-owned"),
    "V-u29": ([(A,30),(B,30),(Y,1)], 61, "COMP-u29", "u29-owned"),
    "V-allshort": ([(A if i % 2 == 0 else B,1) for i in range(40)], 40, "ANY-u12", "u12-branch"),
}
for name, (spec, n, expect, note) in VETOES.items():
    data = runs(spec)
    assert len(data) == n, (name, len(data), n)
    for sel in SELS:
        tag = f"{name}/{sel}"
        rc, outb = enc(data, sel)
        if not check(rc == 0, f"{tag} enc-rc0"):
            out["refutes"].append(f"{tag} ENC-FAIL"); continue
        iscomp = len(outb) > 0 and outb[0] == 0x01
        if expect == "RAW":
            if not check(not iscomp and is_raw_n6(outb, n), f"{tag} RAW n+6 ({note})"):
                out["pinmiss"].append(f"{tag} expected-RAW got-COMP?")
        elif expect in ("COMP-u21", "COMP-u29"):
            if not check(iscomp, f"{tag} COMP ({note})"):
                out["pinmiss"].append(f"{tag} expected-COMP got-RAW")
                continue
            p = parse_comp(outb, n)
            if not check(p.get("ok"), f"{tag} framing"):
                out["refutes"].append(f"{tag} framing-{p.get('err')}"); continue
        else:
            log.append(f"INFO {tag} tag={outb[0]:#x} len={len(outb)} ({note})")
            if iscomp:
                p = parse_comp(outb, n)
                if not check(p.get("ok"), f"{tag} framing"):
                    out["refutes"].append(f"{tag} framing-{p.get('err')}"); continue
        rcd, backd = dec(outb)
        if not check(rcd == 0 and backd == data, f"{tag} SELF-exact"):
            out["refutes"].append(f"{tag} SELF-FAIL")

# ---- 3. sweep: 4 live-cfg x R1..9 x 2 patterns x 3 sels = 216 ----
LC = {
    "LC1": ([(X,1),(A,30)], 31, 2),    # live runs, live-n, liveLits
    "LC2": ([(A,20),(X,1),(B,20)], 41, 3),
    "LC3": ([(X,2),(A,30)], 32, 3),
    "LC4": ([(X,1),(A,12),(B,12)], 25, 3),
}
DIST = [Y, Z, W, V]
def mk_trail(pat, R):
    if pat == "distinct":
        seq, i = [], 0
        while len(seq) < R:
            seq.append(DIST[i % 4]); i += 1
        return [(L,1) for L in seq]
    return [(X if i % 2 == 0 else Y, 1) for i in range(R)]

sw = {"flip": 0, "raw": 0, "hufveto": 0, "tierveto": 0, "pinsel_ok": 0,
      "pinsel_cells": 0}
for lcname, (livespec, liven, liveLits) in LC.items():
    for R in range(1, 10):
        litc_exp = liveLits + R
        for pat in ("distinct", "altern"):
            comps = {}
            raws = 0
            for sel in SELS:
                spec = livespec + mk_trail(pat, R)
                data = runs(spec)
                n = len(data)
                assert n == liven + R
                # maximality: trailing runs differ from last live (A/B) and alternate
                rc, outb = enc(data, sel)
                tag = f"{lcname}/R{R}/{pat}/{sel}"
                if rc != 0:
                    log.append(f"FAIL {tag} enc-rc{rc}")
                    out["refutes"].append(f"{tag} ENC-FAIL"); continue
                if outb[0:1] == b"\x01":
                    sw["flip"] += 1
                    p = parse_comp(outb, n)
                    if not p.get("ok"):
                        log.append(f"FAIL {tag} framing-{p.get('err')}")
                        out["refutes"].append(f"{tag} framing-{p.get('err')}")
                        continue
                    if not (p["distc"] == 0 and p["bo"] == p["fo"] and
                            p["litc"] == litc_exp):
                        log.append(f"FAIL {tag} counts litc{p['litc']}/{litc_exp} dc{p['distc']} bo{p['bo']}fo{p['fo']}")
                        out["pinmiss"].append(tag); continue
                    rcd, backd = dec(outb)
                    if not (rcd == 0 and backd == data):
                        log.append(f"FAIL {tag} SELF-FAIL")
                        out["refutes"].append(f"{tag} SELF-FAIL"); continue
                    comps[sel] = outb
                else:
                    sw["raw"] += 1
                    raws += 1
                    if not is_raw_n6(outb, n):
                        log.append(f"FAIL {tag} bad-RAW len{len(outb)}")
                        out["pinmiss"].append(tag); continue
                    rcd, backd = dec(outb)
                    if not (rcd == 0 and backd == data):
                        log.append(f"FAIL {tag} RAW-SELF-FAIL")
                        out["refutes"].append(f"{tag} RAW-SELF-FAIL"); continue
                    if litc_exp > 10:
                        sw["hufveto"] += 1
                    else:
                        sw["tierveto"] += 1
            if len(comps) == 3:
                sw["pinsel_cells"] += 1
                b = list(comps.values())
                if b[0] == b[1] == b[2]:
                    sw["pinsel_ok"] += 1
                else:
                    log.append(f"INFO {lcname}/R{R}/{pat} PINSEL-SPLIT sizes {[len(x) for x in b]}")
            elif comps:
                log.append(f"INFO {lcname}/R{R}/{pat} MIXED {[s for s in comps]}COMP")
                out["pinmiss"].append(f"{lcname}/R{R}/{pat} mixed-tag")

fails = [l for l in log if l.startswith("FAIL")]
passes = [l for l in log if l.startswith("PASS")]
infos = [l for l in log if l.startswith("INFO")]
with open("TC1-CENSUS.txt", "w") as f:
    f.write(f"TC1 census M34: pins {len(out['pins'])}/18 SELF-exact, "
            f"sweep flip={sw['flip']} raw={sw['raw']} "
            f"(hufveto={sw['hufveto']} tierveto={sw['tierveto']}) "
            f"pinsel={sw['pinsel_ok']}/{sw['pinsel_cells']} "
            f"refutes={len(out['refutes'])} pinmiss={len(out['pinmiss'])} "
            f"logpass={len(passes)} logfail={len(fails)}\n")
    f.write("REFUTES: " + json.dumps(out["refutes"]) + "\n")
    f.write("PINMISS: " + json.dumps(out["pinmiss"]) + "\n")
    for l in log:
        f.write(l + "\n")
print(f"pins={len(out['pins'])}/18 sweep_flip={sw['flip']} raw={sw['raw']} "
      f"huf={sw['hufveto']} tier={sw['tierveto']} "
      f"pinsel={sw['pinsel_ok']}/{sw['pinsel_cells']} "
      f"refutes={len(out['refutes'])} pinmiss={len(out['pinmiss'])} "
      f"logfail={len(fails)}")
for l in fails[:40] + infos[:40]:
    print(l)
