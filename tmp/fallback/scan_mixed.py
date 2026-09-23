#!/usr/bin/env python3
# scan mixed streams: try compressible+random combos, report block walks
import subprocess, os, random, struct
os.chdir('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fallback')
def run_probe(data, lvl='e05', dstcap=None):
    open('_scan.bin','wb').write(data)
    cmd=['./probe',lvl,'_scan.bin']
    if dstcap is not None:
        cmd.append(str(dstcap))
    r=subprocess.run(cmd,capture_output=True,text=True)
    return r.stdout

def blocks_of(out):
    blks=[]
    for line in out.splitlines():
        if 'walk: block#' in line and ('RAW' in line or 'COMP' in line):
            blks.append(line.strip())
    return blks

random.seed(1234)
# test 1: compressible prefix + random suffix, sizes growing
for prefix_len in [50000, 100000]:
    for rand_len in [20000, 50000, 100000]:
        text = (b'The quick brown fox jumps over the lazy dog. '*10000)[:prefix_len]
        rnd = bytes(random.randrange(256) for _ in range(rand_len))
        data = text + rnd
        out = run_probe(data)
        blks = blocks_of(out)
        enclen = [l for l in out.splitlines() if l.startswith('inlen=')][0]
        print(f"--- text{prefix_len}+rand{rand_len}: {enclen}")
        for b in blks: print("   ",b)
        # also footer lines
        for l in out.splitlines():
            if 'footer' in l: print("    footer:",l.strip())

# test 2: text + rand + text sandwich
for mid in [30000, 60000]:
    text1 = (b'Lorem ipsum dolor sit amet, consectetur adipiscing elit. '*5000)[:60000]
    rnd = bytes(random.randrange(256) for _ in range(mid))
    text2 = (b'Pack my box with five dozen liquor jugs. '*5000)[:60000]
    data = text1+rnd+text2
    out = run_probe(data)
    blks = blocks_of(out)
    enclen = [l for l in out.splitlines() if l.startswith('inlen=')][0]
    print(f"--- sandwich text60k+rand{mid}+text60k: {enclen}")
    for b in blks: print("   ",b)
    for l in out.splitlines():
        if 'footer' in l: print("    footer:",l.strip())
