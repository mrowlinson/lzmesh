#!/usr/bin/env python3
# hunt fo=ds-k boundary + dstcap tests
import subprocess, os, random, re
os.chdir('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback')
def enc(data, dstcap=None):
    open('_p.bin','wb').write(data)
    cmd=['./probe','e05','_p.bin']
    if dstcap is not None: cmd.append(str(dstcap))
    r=subprocess.run(cmd,capture_output=True,text=True)
    return r.stdout

def parse(out):
    m=re.search(r'inlen=(\d+) dstcap=(\d+) enclen=(\d+)',out)
    inlen, dstcap, enclen=int(m.group(1)),int(m.group(2)),int(m.group(3))
    blks=[]
    for line in out.splitlines():
        mm=re.search(r'block#(\d+) (RAW|COMP) pos=(\d+) decoded_size=(\d+)(?: bitstream_off=(\d+) footer_off=(\d+))? totlen=(\d+)',line)
        if mm: blks.append(mm.groups())
    return inlen,dstcap,enclen,blks

# 1) brute force small tail blocks to get fo close to ds
# tail size 847 pattern: use 50k prefix to fix block0,1 then vary tail
random.seed(999)
# first, get stable prefix that gives 16385+32768 blocks (alph170-like random)
# simpler: brute force random tails of size ~800-1000 with varying alph, single-block? No, single-block tails alone give single block, not tail.
# Instead brute force full 50k with many seeds, collect fo-ds for last COMP block
print("=== hunting fo-ds in [-4,-1] ===")
hits={}
for seed in range(200):
    rnd=random.Random(seed)
    # use alph 168-175 where marginal
    alph=rnd.choice([168,169,170,171,172])
    data=bytes(rnd.randrange(alph) for _ in range(50000))
    out=enc(data)
    inlen,dstcap,enclen,blks=parse(out)
    for b in blks:
        if b[1]=='COMP':
            ds=int(b[3]); fo=int(b[5]); tot=int(b[6])
            d=fo-ds
            if d in (-1,-2,-3,-4):
                key=d
                if key not in hits:
                    hits[key]=(seed,alph,ds,fo,tot,enclen,inlen)
                    print(f"FOUND fo-ds={d} seed={seed} alph={alph} ds={ds} fo={fo} tot={tot} raw_tot={ds+5} over={tot-(ds+5):+d} enclen={enclen} inlen={inlen}")
print("hits:",hits)

# 2) dstcap tests: compressible 10k text, dstcap varying around enclen
print("\n=== dstcap tests ===")
text=(b'The quick brown fox jumps over the lazy dog. '*500)[:10000]
# first get normal enclen
out0=enc(text)
_,_,normal_en,_=parse(out0)
print(f"normal enclen for 10k text: {normal_en}")
for cap in [normal_en, normal_en-1, normal_en-10, 100, 50, 20, 10, 6, 5, 10000, 10006, 5000]:
    out=enc(text,dstcap=cap)
    _,_,e,blks=parse(out)
    print(f"dstcap={cap} -> enclen={e} nblocks={len(blks)} {[b[1]+':'+b[3] for b in blks][:4]}")
    # dump head if small
    for l in out.splitlines():
        if l.startswith('enc_head'): print("   ",l[:120])
        if 'END at' in l: print("   ",l.strip())
