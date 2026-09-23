#!/usr/bin/env python3
import subprocess, os, sys

D = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(D, 'dropend')

def dec(stream, srclen, cap, orig=None):
    cmd = [BIN, 'dec', os.path.join(D, stream), str(srclen), str(cap)]
    if orig:
        cmd.append(os.path.join(D, orig))
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return f"ERR:{p.stderr.strip()}"
    return p.stdout.strip()

def info(stream):
    return os.path.getsize(os.path.join(D, stream))

STREAMS = {
    # name: (stream, orig, ds, fb, lastblock_off)
    'S1-single-comp': ('s_s100.bin', 'in_s100.bin', 100, 100, None),
    'S2-single-raw':  ('s_s5k.bin', 'in_s5k.bin', 5000, 5000, None),
    'M1-multi6-a4':   ('s_m300k_a4.bin', 'in_m300k_a4.bin', 307200, 16536, 85479),
    'M2-multi10-a16': ('s_m300k_a16.bin', 'in_m300k_a16.bin', 307200, 9920, 174838),
}

def caps_for(ds, fb, multi):
    caps = [('ds-1', ds-1), ('ds', ds), ('ds+1', ds+1), ('2ds', 2*ds), ('huge', ds+1048576)]
    if multi:
        caps += [('fb-1', fb-1), ('fb', fb), ('fb+1', fb+1)]
    return caps

for name, (stream, orig, ds, fb, lastoff) in STREAMS.items():
    slen = info(stream)
    multi = name.startswith('M')
    print(f"===== {name}: stream_len={slen} ds={ds} fb={fb} =====")
    # 3. valid control
    print("--- valid (srclen=len) ---")
    for clab, cap in caps_for(ds, fb, multi):
        print(f"valid cap={clab}({cap}): {dec(stream, slen, cap, orig)}")
    # 1. trunc-at-ff
    print("--- trunc-at-ff (srclen=len-1) ---")
    for clab, cap in caps_for(ds, fb, multi):
        print(f"notail cap={clab}({cap}): {dec(stream, slen-1, cap, orig)}")
    # 2. trunc-inside-last-block k=1..10
    print("--- trunc-inside (srclen=len-1-k) ---")
    for k in range(1, 11):
        cells = []
        for clab, cap in caps_for(ds, fb, multi):
            r = dec(stream, slen-1-k, cap)
            cells.append(f"{clab}={r}")
        print(f"k={k} srclen={slen-1-k}: " + " ".join(cells))
    print()
