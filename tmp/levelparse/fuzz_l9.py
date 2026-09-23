#!/usr/bin/env python3
"""Fuzz L9 vs L5 differences."""
import sys, random
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import encode
from parse_raw import replay_stream
from trap_gen import summarize

def fuzz_one(seed, in_len=800, n_copies=4, copy_len=30):
    random.seed(seed)
    data=bytearray(random.randrange(256) for _ in range(in_len))
    for _ in range(n_copies):
        l=random.randint(9,copy_len)
        src=random.randint(0,in_len-l-100)
        dst=random.randint(src+l+10, in_len-l)
        data[dst:dst+l]=data[src:src+l]
    return bytes(data)

if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--start",type=int,default=2000)
    ap.add_argument("--count",type=int,default=100)
    a=ap.parse_args()
    diffs=[]
    for seed in range(a.start,a.start+a.count):
        data=fuzz_one(seed)
        enc5,_=encode(data,"e05")
        enc9,_=encode(data,"e09")
        if enc5==enc9:
            print(f"seed={seed} SAME bytes enc={len(enc5)}")
            continue
        # bytes differ, parse to see decisions
        try:
            i5=replay_stream(enc5, require_bs0=False)
            i9=replay_stream(enc9, require_bs0=False)
        except Exception as e:
            print(f"seed={seed} BYTES-DIFF parse-exc {e} enc5={len(enc5)} enc9={len(enc9)}")
            diffs.append(seed)
            continue
        ok5=all(b.get("replay_ok",True) for b in i5["blocks"] if b["type"]=="COMP")
        ok9=all(b.get("replay_ok",True) for b in i9["blocks"] if b["type"]=="COMP")
        if not ok5 or not ok9:
            print(f"seed={seed} BYTES-DIFF parse-fail enc5={len(enc5)} enc9={len(enc9)}")
            diffs.append(seed)
            continue
        s5=summarize(i5); s9=summarize(i9)
        if s5!=s9:
            print(f"seed={seed} DECISION-DIFF enc5={len(enc5)} enc9={len(enc9)}")
            print(f"  L5={s5}")
            print(f"  L9={s9}")
            diffs.append(seed)
        else:
            print(f"seed={seed} BYTES-DIFF decisions-same? enc5={len(enc5)} enc9={len(enc9)} (Huffman/encoding diff?)")
            diffs.append(seed)
    print(f"\nDIFFS: {diffs} ({len(diffs)}/{a.count})")
