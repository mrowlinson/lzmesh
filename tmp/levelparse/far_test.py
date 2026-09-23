#!/usr/bin/env python3
"""Far-match hash-table test: src at 0, filler high-entropy, dst copy far."""
import sys, random, subprocess
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import encode
from parse_raw import replay_stream, walk_stream

def far_test(filler_len, pat_len=100, seed=900):
    random.seed(seed)
    pat=bytes(random.randrange(256) for _ in range(pat_len))
    filler=bytes(random.randrange(256) for _ in range(filler_len))
    # Anchor? No anchor, to keep filler high-entropy and table filling. But need compressible block for dst?
    # Data = pat + filler + pat_copy + suffix. Src at 0, dst at pat_len+filler_len.
    suffix=bytes(random.randrange(256) for _ in range(2000))
    data=pat+filler+pat+suffix
    print(f"\n=== filler={filler_len} pat={pat_len} total={len(data)} src=0 dst={pat_len+filler_len} dist={pat_len+filler_len} ===")
    enc5,_=encode(data,"e05")
    enc9,_=encode(data,"e09")
    print(f"enc5={len(enc5)} enc9={len(enc9)} same={enc5==enc9}")
    # walk blocks
    for nm,enc in [("L5",enc5),("L9",enc9)]:
        try:
            blks=walk_stream(enc)
            nraw=len([b for b in blks if b["type"]=="RAW"])
            ncomp=len([b for b in blks if b["type"]=="COMP"])
            print(f"  {nm}: raw={nraw} comp={ncomp} blocks:")
            for b in blks:
                if b["type"]=="COMP":
                    # parse footer quickly via replay_stream? Just print dec_size via walk (need footer parse)
                    pass
            # full parse attempt
            info=replay_stream(enc, require_bs0=False)
            ok=all(b.get("replay_ok",True) for b in info["blocks"] if b["type"]=="COMP")
            print(f"    parse_ok={ok} out_ok={info['out']==data if info['out'] else False}")
            if not ok:
                for b in info["blocks"]:
                    if b["type"]=="COMP" and not b.get("replay_ok"):
                        print(f"    COMP dec={b['dec_size']} tc={b['tc']} dc={b['dc']} m={b['mL']}{b['mT']}{b['mN']}{b['mD']} bs={b['bs_len']} msg={b.get('replay_msg')}")
            else:
                # check for pat match: look for mlen>=pat_len at dist≈filler_len+pat_len?
                from trap_gen import summarize
                s=summarize(info)
                print(f"    tokens={len(s)} {s[:6]}")
                # find long match
                longs=[(ml,d) for (_,ml,d,_,_,_,_) in s if ml>=pat_len-5]
                print(f"    longs>={pat_len-5}: {longs}")
        except Exception as e:
            print(f"  {nm} exc {e} ")
    return enc5==enc9

if __name__=="__main__":
    for fl in [50000, 150000, 300000, 600000]:
        far_test(fl, pat_len=120, seed=900)
