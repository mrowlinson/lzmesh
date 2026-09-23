#!/usr/bin/env python3
"""Generate crafted inputs for C14 adjudication (own design)."""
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

# --- singles: period D repeated ---
singles = [2, 3, 9, 16, 25, 57, 100, 200, 600, 1000, 2000, 3000, 5000, 9000]
for D in singles:
    base = rand_bytes(D, seed=D)
    if D <= 100:
        reps = max(4, 240 // D + 1)
        data = base * reps
    else:
        # keep total <16000 for single-block attempt
        if 2 * D <= 16000:
            data = base * 2
        else:
            data = base + base[:16000 - D]
    write(f"in_single_D{D}.bin", data)

# --- multi A: 8 segs all sb3 (D 57..113 step8) ---
def seg_period(D, reps=4, seed=None):
    b = rand_bytes(D, seed=seed if seed is not None else D)
    return b * reps

Ds_sb3 = [57, 65, 73, 81, 89, 97, 105, 113]
data = b"".join(seg_period(D, reps=4, seed=1000+D) for D in Ds_sb3)
write("in_multi_A_8xSb3.bin", data)

# --- multi B: 12 segs sb3 (8 + first4 repeat) ---
dataB = b"".join(seg_period(D, reps=4, seed=2000+i) for i, D in enumerate(Ds_sb3 + Ds_sb3[:4]))
write("in_multi_B_12xSb3.bin", dataB)

# --- multi C: 16 segs sb3 (2 cycles) ---
dataC = b"".join(seg_period(D, reps=4, seed=3000+i) for i, D in enumerate(Ds_sb3 + Ds_sb3))
write("in_multi_C_16xSb3.bin", dataC)

# --- multi D: 8 varied small/medium (sb 2,3,3,4,6,6,7,3?) keep single-block ---
# D: 25(sb2),57(sb3),100(sb3),200(sb4),600(sb6),1000(sb6),2000(sb7),113(sb3)
Ds_var8 = [25, 57, 100, 200, 600, 1000, 2000, 113]
dataD = b"".join(seg_period(D, reps=2 if D > 500 else 4, seed=4000+D) for D in Ds_var8)
write("in_multi_D_var8.bin", dataD)

# --- multi E: 16 varied (2 cycles of 8 small sb2-4 for sum=8 discriminator) ---
# use Ds 25(sb2),57(sb3),100(sb3),200(sb4) x4? Actually need 16 segs, each lane 2 suffixes.
# design: 8 distinct small [25,57,65,73,81,89,100,200] then same 8 again -> per-lane sums 4,6,6,6,6,6,6,8
Ds_small8 = [25, 57, 65, 73, 81, 89, 100, 200]
dataE = b"".join(seg_period(D, reps=4, seed=5000+i) for i, D in enumerate(Ds_small8 + Ds_small8))
write("in_multi_E_16xSmall.bin", dataE)

# --- controls: pure runs / incompressible ---
write("in_ctrl_A100.bin", b"A" * 100)
write("in_ctrl_empty.bin", b"")
write("in_ctrl_A1.bin", b"A")
r = random.Random(999)
write("in_ctrl_rand256_1k.bin", bytes(r.getrandbits(8) for _ in range(1000)))
