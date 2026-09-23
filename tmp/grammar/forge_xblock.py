#!/usr/bin/env python3
"""forge_xblock.py — test recent persistence via forged two-COMP stream.
BlockA: D=40 new (from _f40.lz, ds80, recent->[40,1,1,1]).
BlockB: manual 2nd-valid COMP (lit1 Z, tok 0x47 lit1/rep0/esc7, len 0x5a, ds100).
Forged: BlockA + BlockB + FF. Decode len 180.
If persist: BlockB rep0->d40, tail = Z + dist40-copy (NOT Z*100).
If re-init: rep0->d1, tail = Z*100.
"""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
blockA_full=open(os.path.join(G,'_f40.lz'),'rb').read()
# strip END
assert blockA_full[-1]==0xFF
blockA=blockA_full[:-1]
(dsA,)=struct.unpack_from('<I',blockA,1)
print(f'BlockA len={len(blockA)} dsA={dsA}')
# BlockB manual: tag 01, ds100, bo12, fo12, bytereg [5a? order lit,tok,len: lit Z=0x5a? No Z=0x5a? Z=90=0x5a. Yes. tok 0x47, len 0x5a (90). Wait Z=0x5a and len extra=0x5a (90) same byte value, confusing but ok. Use Z=0x5a ('Z'), len=0x5a (90). Byte region: 5a 47 5a.
# Footer: flags 0x0048, tok1, len1, lit1, dist0.
import struct as S
blockB=S.pack('<B I H H',0x01,100,12,12)+bytes([0x5a,0x47,0x5a])+S.pack('<HHHHH',0x0048,1,1,1,0)
print(f'BlockB len={len(blockB)} hex={blockB.hex(" ")}')
forged=blockA+blockB+bytes([0xFF])
open(os.path.join(G,'_forgex.lz'),'wb').write(forged)
print(f'forged len={len(forged)}')
# decode
p=subprocess.run([os.path.join(G,'mesh_dec'),os.path.join(G,'_forgex.lz'),str(dsA+100)],capture_output=True,text=True)
print(p.stdout.strip())
# also decode with full output to inspect tail: use python to call? mesh_dec only prints hash/first16. Need tail. Write small C? Or use python ctypes? Simpler: write C dump.
