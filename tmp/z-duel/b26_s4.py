#!/usr/bin/env python3
"""z-duel b26: R748/R760/U32 S4-beds vs ship (L9-backext collision check)."""
import sys, random
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, ndivs
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
RST = {"LZMESH_ZDUEL_J4LIT1": "0", "LZMESH_U3_IMM": "3"}
_r = random.Random(999)
U = bytes(_r.randrange(256) for _ in range(16))
def bed(R_, gap, seed):
    rng = random.Random(seed)
    pre = bytes(rng.randrange(256) for _ in range(R_))
    assert U not in pre
    g = bytes(rng.randrange(256) for _ in range(gap))
    while U in g:
        g = bytes(rng.randrange(256) for _ in range(gap))
    return pre + U + g + U + bytes(3000)
rng = random.Random(11)
pre = bytes(rng.randrange(256) for _ in range(740))
U32 = bytes(random.Random(4242).randrange(256) for _ in range(32))
g = bytes(rng.randrange(256) for _ in range(80))
d3 = pre + U32 + g + U32 + bytes(3000)
for tag, data in (("R748", bed(748, 80, 11)), ("R760", bed(760, 80, 11)), ("U32R740", d3)):
    for sel in ("e01", "e05", "e09"):
        try:
            ot, _ = mb_takes(enc(OP, data, sel))
        except Exception as e:
            print(f"{tag} {sel}: oracle-FAIL {e}")
            continue
        st, _ = mb_takes(enc(PB, data, sel, RST))
        zt, _ = mb_takes(enc(PB, data, sel))
        print(f"{tag} {sel}: stock-ndiv={ndivs(ot,st)} ship-ndiv={ndivs(ot,zt)} ntakes={len(ot)},{len(st)},{len(zt)}")
print("done")
