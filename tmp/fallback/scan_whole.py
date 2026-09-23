#!/usr/bin/env python3
# whole-output fallback threshold hunt
import subprocess, os, random
os.chdir('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback')
def enc_info(data, lvl='e05'):
    open('_w.bin','wb').write(data)
    r=subprocess.run(['./probe',lvl,'_w.bin'],capture_output=True,text=True)
    out=r.stdout
    # parse
    inlen=None; enclen=None
    for l in out.splitlines():
        if l.startswith('inlen='):
            # inlen=... dstcap=... enclen=...
            parts=dict(p.split('=') for p in l.split())
            inlen=int(parts['inlen']); enclen=int(parts['enclen'])
    blks=[l.strip() for l in out.splitlines() if 'walk: block#' in l and ('RAW' in l or 'COMP' in l)]
    return inlen,enclen,blks,out

random.seed(99)
# Strategy: tune compressibility via alphabet size / mix ratio so total ~= input
# Use random bytes over alphabet size k: k=256 incompressible, k smaller more compressible
# Try sizes 20k..100k, alphabets 32..256
for size in [20000, 50000, 100000]:
    for alph in [256, 128, 64, 48, 32, 24, 16]:
        data=bytes(random.randrange(alph) for _ in range(size))
        inlen,enclen,blks,out=enc_info(data)
        # classify
        tags=[]
        for b in blks:
            if 'RAW' in b: tags.append('R')
            else: tags.append('C')
        print(f"size={size} alph={alph} enclen={enclen} diff={enclen-inlen:+d} ratio={enclen/inlen:.4f} blocks={''.join(tags)} n={len(blks)}")
        if len(blks)<=3:
            for b in blks: print("   ",b)
        else:
            for b in blks[:5]: print("   ",b)
            print("    ...")
