#!/usr/bin/env python3
# gen.py — deterministic input corpus. writes *.bin in cwd.
import random, os
R = random.Random(0xC405)
master = R.randbytes(100*1024)
def w(name, b):
    open(name,'wb').write(b); print(f"{name} {len(b)}")
# (a) random slices (prefix-causal: smaller prefix of larger)
for kb, tag in [(60,'60k'),(62,'62k'),(64,'64k'),(70,'70k'),(100,'100k')]:
    n = kb*1024
    w(f"a_rand_{tag}.bin", master[:n])
# (b) long-match
w("b_zeros_100k.bin", b"\x00"*(100*1024))
w("b_per8_100k.bin", b"ABCDEFGH"*(100*1024//8))
# (c) adversarial: rand[N] + rand[0:16] (L16 tail match)
# R=N-1 if single-token parse; N=litc. edges: new_dist 62816/62817 litc, rep0 62880/62881 litc.
R2 = random.Random(0xAD1)
randbig = R2.randbytes(80000)
def adv(n, l=16):
    pre = randbig[:n]
    tail = randbig[:l]  # match to offset 0 distance n
    w(f"c_adv_N{n}_L{l}.bin", pre+tail)
for n in [62816,62817,62880,62881,64000,70000]:
    adv(n,16)
adv(62816,9)
adv(62816,100)
adv(70000,100)
print("done")
