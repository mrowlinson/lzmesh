#!/usr/bin/env python3
"""Prefix-size dependence: encode prefix alone vs as part of larger file."""
import sys, random
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import encode
from parse_raw import walk_stream

def prefix_test(prefix_len, total_len, seed=1000, level="e09"):
    random.seed(seed)
    full=bytes(random.randrange(256) for _ in range(total_len))
    # embed some matches in prefix to make it compressible + decisions
    # copy 5x30 within prefix
    full_b=bytearray(full)
    for _ in range(5):
        src=random.randint(0, prefix_len-100)
        dst=random.randint(src+40, prefix_len-30)
        l=30
        full_b[dst:dst+l]=full_b[src:src+l]
    full=bytes(full_b)
    prefix=full[:prefix_len]
    enc_pre,_=encode(prefix, level)
    enc_full,_=encode(full, level)
    # walk both, compare first blocks covering prefix
    bp=walk_stream(enc_pre)
    bf=walk_stream(enc_full)
    print(f"\nlevel={level} prefix={prefix_len} total={total_len} enc_pre={len(enc_pre)} enc_full={len(enc_full)}")
    print(f"  prefix blocks: {[(b['type'],b.get('raw_size',b.get('dec_size'))) for b in bp]}")
    print(f"  full blocks: {[(b['type'],b.get('raw_size',b.get('dec_size'))) for b in bf[:5]]} ... total {len(bf)}")
    # compare first block bytes
    # first block of prefix vs first block of full: extract bytes
    def first_block_bytes(enc, blks):
        b0=blks[0]
        if b0["type"]=="END":
            return bytes([0xFF])
        end=b0["end"]
        return enc[:end]
    fb_pre=first_block_bytes(enc_pre,bp)
    fb_full=first_block_bytes(enc_full,bf)
    same=(fb_pre==fb_full)
    print(f"  first_block same={same} len_pre={len(fb_pre)} len_full={len(fb_full)}")
    if not same:
        print(f"    pre[:32]={fb_pre[:32].hex(' ')}")
        print(f"    full[:32]={fb_full[:32].hex(' ')}")
        # find first diff
        for i,(x,y) in enumerate(zip(fb_pre,fb_full)):
            if x!=y:
                print(f"    first diff at {i}: pre {x:02x} vs full {y:02x}")
                break
    return same

if __name__=="__main__":
    # test around hash_bits steps: 8191/8192, 16382/16383, 32766/32767
    # prefix 8000, totals 8191 vs 8192 (hash_bits 18? compute: size 8191: floor(log2(8192))=13? 8192=2^13, log2=13, +5=18. size 8192: floor(log2(8193))=13, +5=18. Same. Need 16382 vs 16383: 16382+1=16383, log2=13 (8192), +5=18. 16383+1=16384=2^14, log2=14,+5=19. Different! L5 clamps 18 (same), L9 18 vs 19 (different).
    for level in ["e05","e09"]:
        print(f"\n######## LEVEL {level} ########")
        # same prefix 8000, totals straddling 16383
        prefix_test(8000, 16382, seed=2000, level=level)
        prefix_test(8000, 16383, seed=2000, level=level)
        # compare full encodings of 16382 vs 16383 first blocks? Actually need same prefix, different totals: compare first blocks of total=16382 vs total=16383 (both contain same 8000 prefix + same next bytes? Our full random differs after prefix? No, same seed, same full bytes up to min(total)? For total 16382 vs 16383 with same seed, first 16382 bytes same (since random sequence same), plus 1 byte. Good. First 8000 prefix same. Compare first blocks.
        # To directly compare hash-size effect, compare enc_full(16382) first block vs enc_full(16383) first block (same 8000 prefix, different totals).
        # Our prefix_test compares prefix-alone vs full. Better to compare full vs full with different totals.
    # direct full-vs-full
    print("\n######## FULL vs FULL (same prefix, different totals) ########")
    for level in ["e05","e09"]:
        random.seed(2000)
        full16382=bytes(random.randrange(256) for _ in range(16382))
        random.seed(2000)
        full16383=bytes(random.randrange(256) for _ in range(16383))
        assert full16383[:16382]==full16382
        encA,_=encode(full16382, level)
        encB,_=encode(full16383, level)
        from parse_raw import walk_stream
        bA=walk_stream(encA); bB=walk_stream(encB)
        # first blocks
        def fb(enc,blks):
            b0=blks[0]
            return enc[:b0["end"]] if b0["type"]!="END" else bytes([0xFF])
        fA=fb(encA,bA); fB=fb(encB,bB)
        print(f"level={level} total16382 vs 16383 first_block same={fA==fB} lenA={len(fA)} lenB={len(fB)} encA={len(encA)} encB={len(encB)}")
        if fA!=fB:
            for i,(x,y) in enumerate(zip(fA,fB)):
                if x!=y:
                    print(f"  first diff at {i}: {x:02x} vs {y:02x}")
                    break
