#!/usr/bin/env python3
# Q8c: n44 analog + determinism redrive.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_rep import enc, odec, parse1, forge_ol, forge_twin, hx, DECS, Q
FLIP = b"A"*14 + b"X"*2 + b"B"*14 + b"Y"
R = {}
# n44 analog: A18X2B22Y2 e05, native ln0=0x08 (value-preserving ol doubles as M35 match-u8 analog)
raw44 = b"A"*18 + b"X"*2 + b"B"*22 + b"Y"*2
nat44 = enc(raw44, "e05")
P = parse1(nat44)
rcc, outc = odec(nat44, 1068)
ol44 = forge_ol(nat44, 0, P["ln"][0])
rco, outo = odec(ol44, 1068)
R["n44"] = dict(n=len(raw44), nat_len=len(nat44), ln0=P["ln"][0], ln=hx(P["ln"]),
    nat_hex=hx(nat44), ctrl_rc=rcc, ctrl_exact=(rcc == 0 and outc == raw44),
    ol_hex=hx(ol44), ol_rc=rco, ol_exact=(rco == 0 and outo == raw44))
print(f"n44 e05: nat{len(nat44)}B ln0={P['ln'][0]:02x} ctrl={'ACC' if rcc==0 else 'REF'} exact={rcc==0 and outc==raw44} "
      f"| ol(u={P['ln'][0]:02x}): {'ACC' if rco==0 else 'REF'}")
# determinism redrive: FLIP replica e05 + twin18 e05, twice each
nat = enc(FLIP, "e05")
rep = forge_ol(nat, 0, 0x04); tw18 = forge_twin(nat, 0, 18)
rr = [odec(rep, 1055)[0] for _ in range(2)]
tt = [odec(tw18, 1055)[0] for _ in range(2)]
R["redrive"] = dict(rep_rcs=rr, tw18_rcs=tt)
print(f"redrive rep: {rr} tw18: {tt}")
R["decodes"] = DECS[0]
json.dump(R, open(os.path.join(Q, "q8c.json"), "w"), indent=1)
print("decodes:", DECS[0])
