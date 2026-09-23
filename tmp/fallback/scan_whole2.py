#!/usr/bin/env python3
import subprocess, os, random
os.chdir('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback')
def enc_info(data, lvl='e05'):
    open('_w.bin','wb').write(data)
    r=subprocess.run(['./probe',lvl,'_w.bin'],capture_output=True,text=True)
    out=r.stdout
    inlen=enclen=None,None
    for l in out.splitlines():
        if l.startswith('inlen='):
            parts=dict(p.split('=') for p in l.split())
            inlen=int(parts['inlen']); enclen=int(parts['enclen'])
    blks=[l.strip() for l in out.splitlines() if 'walk: block#' in l and ('RAW' in l or 'COMP' in l)]
    return inlen,enclen,blks,out

random.seed(4242)
# finer alphabet sweep at 50k to find per-block flip
for alph in [256, 224, 200, 192, 180, 170, 160, 150, 140, 128]:
    data=bytes(random.randrange(alph) for _ in range(50000))
    inlen,enclen,blks,out=enc_info(data)
    tags=''.join('R' if 'RAW' in b else 'C' for b in blks)
    print(f"alph={alph} enclen={enclen} diff={enclen-inlen:+d} ratio={enclen/inlen:.4f} blocks={tags}")
    for b in blks: print("   ",b)
    print()

# mix sweep: 50k random + text tail varying
print("=== mix: 50k rand256 + textN ===")
for textn in [0, 1000, 5000, 10000, 20000, 40000]:
    rnd=bytes(random.randrange(256) for _ in range(50000))
    txt=(b'The quick brown fox jumps over the lazy dog. '*5000)[:textn]
    data=rnd+txt
    inlen,enclen,blks,out=enc_info(data)
    tags=''.join('R' if 'RAW' in b else 'C' for b in blks)
    print(f"textn={textn} inlen={inlen} enclen={enclen} diff={enclen-inlen:+d} blocks={tags}")
    for b in blks: print("   ",b)
    print()
