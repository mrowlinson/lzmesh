#!/usr/bin/env python3
"""run3check: 3-runs in downstream + bytes @4470. Explains tok3 splits?"""
import random
TOTAL,P=8192,2000
def gen(seed,S):
    rng=random.Random(seed)
    d=bytearray(rng.getrandbits(8) for _ in range(TOTAL))
    d[P:P+S]=b"A"*S
    return bytes(d)
o=open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw8/RUN3CHECK.log","w")
def w(s): o.write(s+"\n"); print(s)
for seed in [300,301,302]:
    # use S44 input for sea (island far from 4470, sea same all S)
    d=gen(seed,44)
    w(f"seed{seed} bytes4466-4476: {d[4466:4476].hex()} ascii={bytes(b if 32<=b<127 else 46 for b in d[4466:4476])}")
    # all 3-runs (b[i]==b[i+1]==b[i+2]) in [2044:8192) for S44 layout (downstream+island_end)
    runs=[i for i in range(2000,8190) if d[i]==d[i+1]==d[i+2]]
    # filter island self (2000..2044+S?) just show downstream >=2070
    ds=[i for i in runs if i>=2070]
    w(f"  3-runs>=2070: {ds[:20]}")
    # 2-runs? rep0 2-byte match needs data[p:p+2]==data[p-1:p+1] i.e. 3-run at p-1. same.
    # check 4470 specifically
    w(f"  @4469-4472: {d[4469:4473].hex()} run={d[4469]==d[4470]==d[4471]}")
o.close()
