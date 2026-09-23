#!/usr/bin/env python3
"""prefix.py — prefix-causality tests (own file)."""
import subprocess, os, sys
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/budget"
WALK=os.path.join(DIR,"walk")
GEN=os.path.join(DIR,"gen.py")
import struct
def gen(seed,alpha,size,path,mode='bytes'):
    subprocess.run([sys.executable,GEN,'--seed',str(seed),'--alpha',str(alpha),'--size',str(size),'--out',path,'--mode',mode],check=True,capture_output=True)
def encode_dump(inpath,outpath):
    # use walk --dump to get encoded bytes
    subprocess.run([WALK,inpath,"--dump",outpath],capture_output=True)
    return open(outpath,'rb').read()
def walk_blocks(inpath):
    p=subprocess.run([WALK,inpath],capture_output=True,text=True)
    blocks=[]
    for line in p.stdout.splitlines():
        if line and line[0].isdigit() and ',0x' in line:
            parts=line.split(','); blocks.append((parts[1],int(parts[2]),int(parts[3]),int(parts[6])))
    return blocks,p.stdout

def test_prefix_same_seed_diff_total(alpha=4,seed=12345,sizes=[100000,200000,500000]):
    print(f"=== prefix same-seed diff-total alpha={alpha} seed={seed} ===")
    encs={}
    for sz in sizes:
        fn=os.path.join(DIR,f"pref_{alpha}_{sz}.bin")
        gen(seed,alpha,sz,fn)
        enc=encode_dump(fn,fn+".lz")
        encs[sz]=enc
        bl,_=walk_blocks(fn)
        print(f" size={sz} enc_len={len(enc)} nblocks={len(bl)} first3={bl[:3]}")
    # compare leading bytes
    base=min(sizes)
    for sz in sizes:
        if sz==base: continue
        a=encs[base]; b=encs[sz]
        # compare up to len(a)-? a ends with terminator, b continues; leading blocks should match up to last full block of a?
        # Find common prefix length
        n=min(len(a),len(b))
        common=0
        for i in range(n):
            if a[i]!=b[i]: break
            common+=1
        print(f" base={base} vs {sz}: common_prefix_bytes={common} base_len={len(a)} other_len={len(b)}")
        # also compare block-wise: first k blocks identical?
        bl_base,_=walk_blocks(os.path.join(DIR,f"pref_{alpha}_{base}.bin"))
        bl_o,_=walk_blocks(os.path.join(DIR,f"pref_{alpha}_{sz}.bin"))
        # compare first len(bl_base)-1 blocks (exclude last partial of base, which may extend in longer file)
        k=min(len(bl_base),len(bl_o))
        # dump encoded blocks
        for i in range(k):
            tag0,off0,ds0,el0=bl_base[i] if i<len(bl_base) else (None,None,None,None)
            tag1,off1,ds1,el1=bl_o[i] if i<len(bl_o) else (None,None,None,None)
            same=(tag0==tag1 and off0==off1 and ds0==ds1 and el0==el1)
            # byte-identical?
            if same and off0 is not None:
                b0=encs[base][off0:off0+el0]; b1=encs[sz][off1:off1+el1]
                byte_same=(b0==b1)
            else: byte_same=False
            print(f"  blk{i}: base {tag0} off={off0} ds={ds0} el={el0} vs other {tag1} off={off1} ds={ds1} el={el1} meta_same={same} byte_same={byte_same}")

def test_same_prefix_diff_suffix():
    print("=== same prefix, different suffix, same total ===")
    # prefix 100K random alpha4 seed12345, suffixes: zeros vs random different seed
    import random
    pref_fn=os.path.join(DIR,"pref100k.bin")
    gen(12345,4,100000,pref_fn)
    pref=open(pref_fn,'rb').read()
    suf1=b'\x00'*50000
    # random suffix seed 999
    gen(999,4,50000,os.path.join(DIR,"suf_rand.bin"))
    suf2=open(os.path.join(DIR,"suf_rand.bin"),'rb').read()
    open(os.path.join(DIR,"mix1.bin"),'wb').write(pref+suf1)
    open(os.path.join(DIR,"mix2.bin"),'wb').write(pref+suf2)
    for fn in ["mix1.bin","mix2.bin"]:
        bl,_=walk_blocks(os.path.join(DIR,fn))
        print(f" {fn}: {bl[:4]}")
    e1=encode_dump(os.path.join(DIR,"mix1.bin"),os.path.join(DIR,"mix1.lz"))
    e2=encode_dump(os.path.join(DIR,"mix2.lz"),os.path.join(DIR,"mix2.lz")) if False else encode_dump(os.path.join(DIR,"mix2.bin"),os.path.join(DIR,"mix2.lz"))
    n=min(len(e1),len(e2)); common=0
    for i in range(n):
        if e1[i]!=e2[i]: break
        common+=1
    print(f" common_prefix_bytes={common} len1={len(e1)} len2={len(e2)}")
    # block compare
    bl1,_=walk_blocks(os.path.join(DIR,"mix1.bin")); bl2,_=walk_blocks(os.path.join(DIR,"mix2.bin"))
    for i in range(min(len(bl1),len(bl2))):
        t0,o0,d0,l0=bl1[i]; t1,o1,d1,l1=bl2[i]
        bs=(e1[o0:o0+l0]==e2[o1:o1+l1]) if (o0==o1 and l0==l1) else False
        print(f"  blk{i}: {t0} off {o0} vs {o1} ds {d0} vs {d1} el {l0} vs {l1} byte_same={bs}")

def test_hash_steps():
    print("=== hash-table-size steps? small sizes ===")
    # same prefix bytes, different totals crossing powers of two
    # gen large file once, slice prefixes? But gen with same seed different sizes gives same prefix (RNG sequential). Use that.
    for alpha in [4,8,16]:
        print(f"-- alpha {alpha} --")
        sizes=[4096,8192,16384,32768,65536,131072,262144,524288]
        encs={}
        for sz in sizes:
            fn=os.path.join(DIR,f"hash_{alpha}_{sz}.bin")
            gen(12345,alpha,sz,fn)
            enc=encode_dump(fn,fn+".lz")
            encs[sz]=enc
            bl,_=walk_blocks(fn)
            print(f" sz={sz} enc={len(enc)} blocks={bl}")
        # compare blk0 across sizes: should be identical if prefix-causal and no hash effect?
        # blk0 covers first ~9-23K, so for sizes >= blk0 ds, blk0 should be comparable
        print(" blk0 comparison:")
        base_bl=None
        for sz in sizes:
            bl,_=walk_blocks(os.path.join(DIR,f"hash_{alpha}_{sz}.bin"))
            if bl:
                print(f"  sz={sz} blk0={bl[0]}")
if __name__=='__main__':
    test_prefix_same_seed_diff_total(alpha=4,seed=12345,sizes=[100000,200000,500000,1000000])
    test_prefix_same_seed_diff_total(alpha=8,seed=12345,sizes=[100000,200000,500000])
    test_prefix_same_seed_diff_total(alpha=128,seed=12345,sizes=[100000,200000,500000])
    test_same_prefix_diff_suffix()
    test_hash_steps()
