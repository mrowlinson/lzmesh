#!/usr/bin/env python3
"""Large fuzz L9 vs L5, RAW-friendly (random + few copies)."""
import sys, random, subprocess
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import encode, summarize
from parse_raw import replay_stream

def large_input(seed, total_len, n_copies=8, copy_len=40):
    random.seed(seed)
    data=bytearray(random.randrange(256) for _ in range(total_len))
    for _ in range(n_copies):
        l=random.randint(15,copy_len)
        # far copies to stress hash table: src early, dst late (far distance)
        src=random.randint(0, total_len//3)
        dst=random.randint(2*total_len//3, total_len-l)
        if src+l < len(data) and dst+l <= len(data):
            data[dst:dst+l]=data[src:src+l]
    return bytes(data)

def test_size(total_len, seeds=[1,2,3]):
    print(f"\n===== SIZE {total_len} =====")
    for seed in seeds:
        data=large_input(seed, total_len)
        enc5,_=encode(data,"e05")
        enc9,_=encode(data,"e09")
        same=(enc5==enc9)
        print(f"seed={seed} len={total_len} enc5={len(enc5)} enc9={len(enc9)} bytes_same={same}")
        if not same:
            # try parse (may be HUFFMAN for large? but random base => RAW likely)
            try:
                i5=replay_stream(enc5, require_bs0=False)
                i9=replay_stream(enc9, require_bs0=False)
                ok5=all(b.get("replay_ok",True) for b in i5["blocks"] if b["type"]=="COMP")
                ok9=all(b.get("replay_ok",True) for b in i9["blocks"] if b["type"]=="COMP")
                if ok5 and ok9 and i5["out"]==data and i9["out"]==data:
                    s5=summarize(i5); s9=summarize(i9)
                    print(f"  L5 tokens={len(s5)} L9 tokens={len(s9)}")
                    print(f"  L5={s5[:8]}")
                    print(f"  L9={s9[:8]}")
                    if s5!=s9:
                        print(f"  DECISION-DIFF!")
                    else:
                        print(f"  decisions same, bytes differ (Huffman?)")
                else:
                    print(f"  parse fail ok5={ok5} ok9={ok9}")
                    # footer compare
                    for nm,info in [("L5",i5),("L9",i9)]:
                        for b in info["blocks"]:
                            if b["type"]=="COMP":
                                print(f"    {nm} dec={b['dec_size']} tc={b['tc']} dc={b['dc']} m={b['mL']}{b['mT']}{b['mN']}{b['mD']} bs={b['bs_len']}")
            except Exception as e:
                print(f"  exc {e}")
        else:
            # same bytes, check parse ok?
            try:
                i5=replay_stream(enc5, require_bs0=False)
                ok5=all(b.get("replay_ok",True) for b in i5["blocks"] if b["type"]=="COMP")
                print(f"  parse_ok={ok5} blocks={len([b for b in i5['blocks'] if b['type']=='COMP'])}")
            except Exception as e:
                print(f"  parse exc {e}")

if __name__=="__main__":
    for L in [5000, 16000, 17000, 40000, 100000]:
        test_size(L, seeds=[1,2])
