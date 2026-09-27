#!/usr/bin/env python3
"""M1Y b2: Q1263 schedule-vs-finder + DIV bytes-collapse arm (s07-n4095)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, ko_enc, lcp_at, atlas, ndivs, firstdivs
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
VDIR = R + "/tmp/verify-x/m8-full/vectors/"
d = open(VDIR + "s07-n4095-alphabet-0xe09.bin", "rb").read()

# 1. oracle onset of o-shape (1263,0,3,70)
def onset(cli, Q, S, ml, env=None):
    full, _ = mb_takes(enc(cli, d, "e09", env))
    if has_take(full, Q, S, ml) is None: return None
    lo, hi = Q + ml, len(d)
    while lo < hi:
        mid = (lo + hi) // 2
        tk, _ = mb_takes(enc(cli, d[:mid], "e09", env))
        if has_take(tk, Q, S, ml) is not None: hi = mid
        else: lo = mid + 1
    return lo
no = onset(OP, 1263, 1193, 3)
nt = onset(TB, 1263, 1193, 3)
print(f"onset o-shape@oracle={no} o-shape@trial={nt}")
# port prefix takes at oracle onset: what does trial emit around 1263 at n=no?
for n in (no - 1, no, no + 3):
    tk, _ = mb_takes(enc(TB, d[:n], "e09", None))
    near = [(M, run, ml, dd) for (M, run, ml, dd, *_x) in tk if 1240 <= M <= 1300]
    print(f"trial n={n}: takes[1240,1300]={near}")
ok, _ = mb_takes(enc(OP, d[:no], "e09"))
print(f"oracle n={no}: takes[1240,1300]=", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ok if 1240 <= M <= 1300])

# 2. S1193 visibility census both sides (takes FROM S1193 at any Q)
ot, _ = mb_takes(enc(OP, d, "e09")); tt, _ = mb_takes(enc(TB, d, "e09", None))
print("oracle from-S1193:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ot if M - dd == 1193])
print("trial from-S1193:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in tt if M - dd == 1193])

# 3. KO value-independence at Q1263/S1193 (3 vals), both sides
for pos in (1263, 1193):
    for cli, nm in ((OP, "o"), (TB, "t")):
        arms = ko_enc(cli, d, "e09", pos, nval=3)
        res = []
        for v, b in arms.items():
            t, _ = mb_takes(b)
            res.append((v, has_take(t, 1263, 1193, 3) is not None))
        print(f"KO@{pos}({nm}): {res}")

# 4. DIV bytes-collapse: TR-L5 S-side edit (extend match at S1193 to len5, Q intact)
# find S-side: bytes [1193:1196]==[1263:1266]; extend by copying Q[1196..] pattern? Use lane recipe:
# set d[1196]=d[1266], d[1197]=d[1267] to make lcp(S1193,Q1263)=5
print(f"lcp(S1193,Q1263)={lcp_at(d,1193,1263)} Q[1263:1271]={d[1263:1271].hex()} S[1193:1201]={d[1193:1201].hex()}")
dd = bytearray(d); dd[1196] = d[1266]; dd[1197] = d[1267]
d5 = bytes(dd)
print(f"TR-L5 lcp={lcp_at(d5,1193,1263)}")
ob5 = enc(OP, d5, "e09"); tb5 = enc(TB, d5, "e09", None)
ot5, _ = mb_takes(ob5); tt5, _ = mb_takes(tb5)
print(f"TR-L5: o-shape@o={has_take(ot5,1263,1193,5) is not None} o-shape@sametrial={has_take(tt5,1263,1193,5) is not None}")
print(f"TR-L5 bytes o={len(ob5)} t={len(tb5)} gap={abs(len(ob5)-len(tb5))} (base gap 4)")
print(f"TR-L5 takes o={len(ot5)} t={len(tt5)} tdiv={ndivs(ot5,tt5)} tfd={firstdivs(ot5,tt5)}")
# TR-L4 (extend by 1 only): port still declines?
dd4 = bytearray(d); dd4[1196] = d[1266]
d4 = bytes(dd4)
print(f"TR-L4 lcp={lcp_at(d4,1193,1263)}")
tb4 = enc(TB, d4, "e09", None); tt4, _ = mb_takes(tb4)
ob4 = enc(OP, d4, "e09"); ot4, _ = mb_takes(ob4)
print(f"TR-L4: take@1263 trial={has_take(tt4,1263)} take@1263 oracle={has_take(ot4,1263)}")
print(f"TR-L4 bytes o={len(ob4)} t={len(tb4)} gap={abs(len(ob4)-len(tb4))}")
print("done")
