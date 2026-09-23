#!/usr/bin/env python3
"""probe_init_rep13.py — forge first-token rep1/2/3 to test init {1,1,1,1}."""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
# base: run64 block (ds64, lit41, tok07, len36)
orig=open(os.path.join(G,'t64.lz'),'rb').read()
# t64.lz: COMP (22 bytes) + FF. Byte region: lit41, tok07, len36. Tok offset: block[10]? Header 9 bytes (0..8), bytereg [9:12]=41 07 36. Tok at block offset 10 (file offset 10).
print(f'orig {orig.hex(" ")}')
(ds,)=struct.unpack_from('<I',orig,1)
print(f'ds={ds}')
for name,tok in [("rep0-orig",0x07),("rep1",0x0f),("rep2",0x17),("rep3",0x1f)]:
    # rep1: lit0,new0,rep1,len7 => 00 0 01 111 = 00001111=0x0f. rep2: 00 0 10 111=00010111=0x17. rep3: 00 0 11 111=00011111=0x1f.
    forged=bytearray(orig); forged[10]=tok
    open(os.path.join(G,'_forgerep.lz'),'wb').write(forged)
    p=subprocess.run([os.path.join(G,'mesh_dec'),os.path.join(G,'_forgerep.lz'),'64'],capture_output=True,text=True)
    print(f'{name} tok=0x{tok:02x} :: {p.stdout.strip().replace(chr(10)," | ")}')
    # also dump output to check all-A?
    q=subprocess.run([os.path.join(G,'mesh_dump'),os.path.join(G,'_forgerep.lz'),'64',os.path.join(G,'_forgerep.out')],capture_output=True,text=True)
    if 'dec=64' in q.stdout:
        out=open(os.path.join(G,'_forgerep.out'),'rb').read()
        print(f'  all-A? {all(b==0x41 for b in out)} len={len(out)}')
