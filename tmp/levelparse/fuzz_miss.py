#!/usr/bin/env python3
"""Fuzz for L1-miss cases: L5 finds match where L1 emits literals."""
import sys, random
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import encode, parse_all_raw, summarize

def fuzz_one(seed, in_len=800, n_copies=3, copy_len=25):
    random.seed(seed)
    # base random
    data=bytearray(random.randrange(256) for _ in range(in_len))
    # embed copies: pick src, dst, len
    for _ in range(n_copies):
        l=random.randint(9,copy_len)
        # ensure src+dst fit
        src=random.randint(0,in_len-l-100)
        dst=random.randint(src+l+10, in_len-l)
        data[dst:dst+l]=data[src:src+l]
    return bytes(data)

def compare_miss(data):
    enc1,_=encode(data,"e01")
    enc5,_=encode(data,"e05")
    from parse_raw import replay_stream
    try:
        i1=replay_stream(enc1, require_bs0=False)
        i5=replay_stream(enc5, require_bs0=False)
    except Exception as e:
        return None, f"parse exc {e}"
    # check replay ok
    for info,nm in [(i1,"L1"),(i5,"L5")]:
        for b in info["blocks"]:
            if b["type"]=="COMP" and not b.get("replay_ok"):
                return None, f"{nm} {b.get('replay_msg')}"
        if info["out"]!=data:
            return None, f"{nm} mismatch"
    return (i1,i5), "ok"

if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,default=1000)
    ap.add_argument("--count",type=int,default=50)
    a=ap.parse_args()
    misses=[]
    for seed in range(a.start,a.start+a.count):
        data=fuzz_one(seed)
        r,msg=compare_miss(data)
        if r is None:
            print(f"seed={seed} SKIP {msg}")
            continue
        i1,i5=r
        s1=summarize(i1); s5=summarize(i5)
        # quick diff: total match bytes? sum mlen
        m1=sum(ml for (_,ml,_,_,_,_,_) in s1)
        m5=sum(ml for (_,ml,_,_,_,_,_) in s5)
        # L1 miss if m5 > m1 significantly and L1 has more lits?
        if s1!=s5:
            # find first differing token
            print(f"seed={seed} DIFF m1={m1} m5={m5} enc1={len(encode(data,'e01')[0])} enc5={len(encode(data,'e05')[0])}")
            print(f"  L1={s1}")
            print(f"  L5={s5}")
            # check if L1 has fewer matches (miss)
            if len(s1)<len(s5) or m1<m5:
                misses.append(seed)
        else:
            print(f"seed={seed} SAME m={m1}")
    print(f"\nMISSES (L1 fewer): {misses}")
