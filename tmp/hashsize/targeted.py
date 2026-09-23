#!/usr/bin/env python3
"""targeted.py — determinism, outlen steps, tail-merge + fallback boundaries."""
import subprocess, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk

def enc(sel, inp, out):
    p = subprocess.run(["./enc", sel, inp, out], capture_output=True, text=True)
    return p.stdout.strip()

# 1. determinism: encode F_text 200k L9 twice, compare sha
print("== determinism ==")
for (f, sel) in [("F_text_200000.bin","e09"), ("F_mut_200000.bin","e05"), ("sweep_tokenheavy.bin","e01")]:
    enc(sel, f, "det1.lzmesh"); enc(sel, f, "det2.lzmesh")
    d1 = open("det1.lzmesh",'rb').read(); d2 = open("det2.lzmesh",'rb').read()
    print(f"{f} {sel} len1={len(d1)} len2={len(d2)} identical={int(d1==d2)} sha1={hashlib.sha256(d1).hexdigest()[:16]}")

# 2. outlen steps at thresholds for L9 COMP files (from prefix_whole.log already, but re-extract fine)
print("\n== outlen around thresholds (L9) ==")
# encode prefixes around 32767 and 65535 for text/tokenheavy/sparsemu, report outlen
import gen as G
text200 = open("F_text_200000.bin",'rb').read()
tok200 = open("sweep_tokenheavy.bin",'rb').read()
sparse200 = open("sweep_sparsemu.bin",'rb').read()
for (name, data) in [("text",text200),("tok",tok200),("sparse",sparse200)]:
    for thr in (32767, 65535):
        for n in (thr-2, thr-1, thr, thr+1, thr+2):
            open("targ_in.bin",'wb').write(data[:n])
            enc("e09", "targ_in.bin", "targ_out.lzmesh")
            out = open("targ_out.lzmesh",'rb').read()
            blocks, ok, _ = walk(out)
            ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
            print(f"{name} L9 n={n} out={len(out)} ds={ds}")

# 3. tail-merge boundary for text L5: D0=31973, sweep n=31974..32010
print("\n== tail-merge text L5 D0=31973 ==")
for n in list(range(31973,31985)) + [31990,32000,32010]:
    open("targ_in.bin",'wb').write(text200[:n])
    enc("e05", "targ_in.bin", "targ_out.lzmesh")
    out = open("targ_out.lzmesh",'rb').read()
    blocks, ok, _ = walk(out)
    ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
    print(f"n={n} ds={ds} out={len(out)}")

# 4. tail-merge for mut L9 second block: D0+D1=76359
print("\n== tail-merge mut L9 D0+D1=76359 ==")
mut200 = open("F_mut_200000.bin",'rb').read()
for n in list(range(76359,76375)) + [76390,76400,76500]:
    open("targ_in.bin",'wb').write(mut200[:n])
    enc("e09", "targ_in.bin", "targ_out.lzmesh")
    out = open("targ_out.lzmesh",'rb').read()
    blocks, ok, _ = walk(out)
    ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
    print(f"n={n} ds={ds} out={len(out)}")

# 5. fallback boundary for mut L9: single vs multi between 35000 and 40000
print("\n== fallback mut L9 35000..40000 ==")
for n in [35000,36000,37000,38000,39000,39500,39600,39700,39800,39900,40000]:
    open("targ_in.bin",'wb').write(mut200[:n])
    enc("e09", "targ_in.bin", "targ_out.lzmesh")
    out = open("targ_out.lzmesh",'rb').read()
    blocks, ok, _ = walk(out)
    ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
    ty = [b["type"] for b in blocks if b["type"]!="END"]
    print(f"n={n} ds={ds} types={ty} out={len(out)} fallback={int(len(ds)==1 and ty==['RAW'])}")
# bisect finer around transition
print("== fallback bisect mut L9 ==")
# find transition: assume between 35000 and 40000, binary search for first multi
lo, hi = 35000, 40000
# ensure lo single, hi multi (from above)
while hi - lo > 1:
    mid = (lo+hi)//2
    open("targ_in.bin",'wb').write(mut200[:mid])
    enc("e09", "targ_in.bin", "targ_out.lzmesh")
    out = open("targ_out.lzmesh",'rb').read()
    blocks, ok, _ = walk(out)
    ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
    ty = [b["type"] for b in blocks if b["type"]!="END"]
    single_raw = (len(ds)==1 and ty==['RAW'])
    if single_raw:
        lo = mid
    else:
        hi = mid
print(f"fallback transition: last single n={lo}, first multi n={hi}")
for n in (lo, hi):
    open("targ_in.bin",'wb').write(mut200[:n])
    enc("e09", "targ_in.bin", "targ_out.lzmesh")
    out = open("targ_out.lzmesh",'rb').read()
    blocks, ok, _ = walk(out)
    ds = [b.get("decoded_size") for b in blocks if b["type"]!="END"]
    print(f"n={n} ds={ds} out={len(out)}")
