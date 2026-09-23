#!/usr/bin/env python3
"""Gen round2: sb8 singles + sum8 multis (pure-suffix targets)."""
import random, os
OUT = os.path.dirname(os.path.abspath(__file__))
def rand_bytes(n, seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))
def write(name, data):
    p = os.path.join(OUT, name)
    open(p, "wb").write(data)
    print(f"{name}: {len(data)}B")
    return p
def seg_period(D, reps=4, seed=None):
    b = rand_bytes(D, seed=seed if seed is not None else D)
    return b * reps

# sb8 singles: D in 2041..4088 all sb8. Pick 2500,3500,4000,2041,4088
for D in [2500, 3500, 4000, 2041, 4088]:
    base = rand_bytes(D, seed=D+100)
    if 2*D <= 16000:
        data = base*2
    else:
        data = base + base[:16000-D]
    write(f"in_single2_D{D}.bin", data)

# multi F: 12 segs all sb4 (D 121..248). Ds: 121,133,145,157,169,181,193,205,217,229,241,121+? need 12 distinct? use step ~11
Ds_sb4 = [121,133,145,157,169,181,193,205,217,229,241,248]
dataF = b"".join(seg_period(D, reps=4, seed=6000+i) for i,D in enumerate(Ds_sb4))
write("in_multi_F_12xSb4.bin", dataF)

# multi G: 12 segs mixed sb3+sb5 per lane sum8 (first8 sb3, next4 sb5)
# sb3 Ds: 57,65,73,81,89,97,105,113 (suffixes 0..7). sb5 Ds: 249..504, e.g. 249,300,400,500
Ds_G_first8 = [57,65,73,81,89,97,105,113]
Ds_G_next4 = [249,300,400,500]
dataG = b"".join(seg_period(D, reps=4 if D<500 else 2, seed=7000+i) for i,D in enumerate(Ds_G_first8+Ds_G_next4))
write("in_multi_G_8xSb3_4xSb5.bin", dataG)

# multi H: 8 segs sb4 (single-per-lane sb4, control)
Ds_H = [121,145,169,193,217,241,133,157]
dataH = b"".join(seg_period(D, reps=4, seed=8000+i) for i,D in enumerate(Ds_H))
write("in_multi_H_8xSb4.bin", dataH)
