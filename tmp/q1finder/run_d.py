#!/usr/bin/env python3
"""run_d.py — timing vs collision density, fixed match count (0 matches)."""
import os, sys, random, subprocess, hashlib
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"
def rand_base(N, seed):
    return bytearray(random.Random(seed).randbytes(N))
def collide_base(N, seed):
    """8B identical word + 1 guard, repeat. Max run 8, zero L9 matches, max 8B collisions."""
    r=random.Random(seed)
    word=r.randbytes(8)
    buf=bytearray(N)
    i=0
    while i<N:
        for k in range(8):
            if i+k<N: buf[i+k]=word[k]
        if i+8<N:
            # guard != word[0] to break run (word repeats every 9? Actually next word starts at i+9, guard at i+8)
            g=r.randbytes(1)[0]
            if g==word[0]: g=(g+1)%256
            buf[i+8]=g
        i+=9
    return buf
def run_ns(name, buf, trials=21):
    in_p=os.path.join(ROOT,"inputs",f"{name}.bin"); out_p=os.path.join(ROOT,"out",f"{name}.lz")
    open(in_p,"wb").write(buf)
    rr=subprocess.run([os.path.join(ROOT,"qh"),hex(0xE05),in_p,out_p,str(trials)],capture_output=True,text=True)
    line=rr.stdout.strip()
    kv=dict(t.split("=",1) for t in line.split() if "=" in t)
    return kv
if __name__=="__main__":
    import build as B
    for N in [8000,64000]:
        for kind,fn in [("rand",rand_base),("collide8",collide_base)]:
            for s in [1,2,3]:
                buf=fn(N,s)
                # verify zero L9? sample: check ties9 at few positions (expensive for 64K, sample)
                # add strong helpers? No — want 0 matches to fix count. But then RAW fallback (both kinds). Timing = hash-miss + RAW.
                # To fix match count >0, add same helpers to both (2x L64 at fixed abs positions)
                for H in [2000,2200]:
                    if H+64<N:
                        for i in range(64):
                            buf[H+i]=buf[H-8+i]
                kv=run_ns(f"D-{kind}-{N}-s{s}",buf)
                print(f"D N={N} kind={kind} s={s} enc={kv.get('out')} min={kv.get('enc_min')} med={kv.get('enc_med')} mean={kv.get('enc_mean')} max={kv.get('enc_max')}",flush=True)
        print(f"CHECKPOINT D N={N} done",flush=True)
