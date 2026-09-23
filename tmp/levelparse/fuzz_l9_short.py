#!/usr/bin/env python3
"""Fuzz L9 vs L5 with short copies (3-8) to trigger +1 min-length diff."""
import sys, random
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import encode
from parse_raw import replay_stream
from trap_gen import summarize

def fuzz_short(seed, in_len=700, n_copies=6):
    random.seed(seed)
    data=bytearray(random.randrange(256) for _ in range(in_len))
    for _ in range(n_copies):
        l=random.randint(3,10)
        src=random.randint(0,in_len-l-50)
        dst=random.randint(src+l+5, in_len-l)
        data[dst:dst+l]=data[src:src+l]
    return bytes(data)

if __name__=="__main__":
    diffs=[]
    for seed in range(3000,3080):
        data=fuzz_short(seed)
        enc5,_=encode(data,"e05")
        enc9,_=encode(data,"e09")
        if enc5==enc9:
            continue
        print(f"seed={seed} BYTES-DIFF enc5={len(enc5)} enc9={len(enc9)}")
        try:
            i5=replay_stream(enc5, require_bs0=False)
            i9=replay_stream(enc9, require_bs0=False)
            ok5=all(b.get("replay_ok",True) for b in i5["blocks"] if b["type"]=="COMP")
            ok9=all(b.get("replay_ok",True) for b in i9["blocks"] if b["type"]=="COMP")
            if ok5 and ok9 and i5["out"]==data and i9["out"]==data:
                s5=summarize(i5); s9=summarize(i9)
                if s5!=s9:
                    print(f"  DECISION-DIFF!")
                    print(f"  L5={s5}")
                    print(f"  L9={s9}")
                    diffs.append(seed)
                else:
                    print(f"  decisions same")
            else:
                print(f"  parse fail ok5={ok5} ok9={ok9}")
        except Exception as e:
            print(f"  exc {e}")
    print(f"\nDIFFS: {diffs}")
