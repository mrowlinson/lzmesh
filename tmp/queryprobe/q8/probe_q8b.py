#!/usr/bin/env python3
# Q8b: agree-twin spots, lit-pos ol, L2R5-analog hunt, extra-value hunt.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_rep import enc, odec, parse1, forge_ol, forge_twin, hx, DECS, Q
FLIP = b"A"*14 + b"X"*2 + b"B"*14 + b"Y"
R = {}
# (b) agree-twin spots e05: u in {0,1,5,27,254} (R20: both-refuse agree)
nat = enc(FLIP, "e05")
R["agree_spots"] = {}
for u in [0, 1, 5, 27, 254]:
    tw = forge_twin(nat, 0, u); ol = forge_ol(nat, 0, u)
    rct, outt = odec(tw, 1055); rco, outo = odec(ol, 1055)
    R["agree_spots"][u] = dict(twin_rc=rct, twin_exact=(rct == 0 and outt == FLIP),
        twin_len=len(outt) if rct == 0 else 0, ol_rc=rco,
        ol_exact=(rco == 0 and outo == FLIP), ol_len=len(outo) if rco == 0 else 0)
    print(f"spot u={u:3d}: twin={'ACC' if rct==0 else 'REF'}({R['agree_spots'][u]['twin_len']}) "
          f"ol={'ACC' if rco==0 else 'REF'}")
# (c) lit-position value-preserving ol: FLIP len-pos1 native 0x00 -> FF+u32le(0)
P = parse1(nat)
print("FLIP len lane:", hx(P["ln"]), "modes:", hex(P["modes"]))
ol_lit = forge_ol(nat, 1, P["ln"][1])
rco, outo = odec(ol_lit, 1055)
R["litpos_ol"] = dict(hex=hx(ol_lit), rc=rco, exact=(rco == 0 and outo == FLIP))
print(f"lit-pos ol(u={P['ln'][1]:02x}): {'ACC' if rco==0 else 'REF'} exact={rco==0 and outo==FLIP}")
# (a) L2R5-analog hunt: n44 raws -> want COMP + first-len 0x02
R["l2r5_hunt"] = []
cands = {
    "A20X2B20Y2": b"A"*20 + b"X"*2 + b"B"*20 + b"Y"*2,
    "A22B22": b"A"*22 + b"B"*22,
    "A18X2B22Y2": b"A"*18 + b"X"*2 + b"B"*22 + b"Y"*2,
    "FLIP44": b"A"*16 + b"X"*2 + b"B"*16 + b"Y"*10,
}
for nm, raw in cands.items():
    assert len(raw) == 44
    for sel in ["e05"]:
        c = enc(raw, sel)
        if c[0] == 0x01 and c[-1] == 0xFF:
            try:
                P2 = parse1(c)
                R["l2r5_hunt"].append(dict(nm=nm, len=len(c), ds=P2["ds"], bo=P2["bo"],
                    fo=P2["fo"], modes=hex(P2["modes"]), counts=[P2["tc"], P2["lc"], P2["lic"], P2["dc"]],
                    ln0=hx(P2["ln"][:1]) if P2["ln"] else None, ln=hx(P2["ln"]),
                    hex=hx(c)))
                print(nm, "COMP", len(c), "ln0=", hx(P2["ln"][:1]) if P2["ln"] else None, hx(P2["ln"]))
            except AssertionError as e:
                print(nm, "parse-fail", e)
        else:
            print(nm, "RAW", len(c))
# (d) extra-value hunt for T5 value coverage (want extras 8/16/254 @ match or lit pos)
R["value_hunt"] = []
shapes = {"zeros64": b"\x00"*64, "AABA100": (b"AABA"*25)[:100],
          "AB50": b"AB"*50, "ABC100": (b"ABCDEFG"*15)[:100],
          "run22": b"A"*22, "altAB35": (b"AB"*18)[:35]}
for nm, raw in shapes.items():
    c = enc(raw, "e05")
    if c[0] == 0x01 and c[-1] == 0xFF:
        try:
            P3 = parse1(c)
            R["value_hunt"].append(dict(nm=nm, n=len(raw), len=len(c), modes=hex(P3["modes"]),
                tok=hx(P3["tok"]), ln=hx(P3["ln"])))
            print(f"vh {nm}: n={len(raw)} comp={len(c)} tok={hx(P3['tok'])} ln={hx(P3['ln'])}")
        except AssertionError as e:
            print(f"vh {nm}: parse-fail {e}")
    else:
        print(f"vh {nm}: RAW {len(c)}")
R["decodes"] = DECS[0]
json.dump(R, open(os.path.join(Q, "q8b.json"), "w"), indent=1)
print("decodes:", DECS[0])
