#!/usr/bin/env python3
"""forge_sb1.py — confirm sb1 leading ignored."""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
# D=9 via period9
base=bytes(65+i for i in range(9))
payload=(base*30)[:200]
open(os.path.join(G,'_f9.bin'),'wb').write(payload)
subprocess.run([os.path.join(G,'mesh_enc'),'e05',os.path.join(G,'_f9.bin'),os.path.join(G,'_f9.lz')])
orig=open(os.path.join(G,'_f9.lz'),'rb').read()
(ds,)=struct.unpack_from('<I',orig,1); (bo,)=struct.unpack_from('<H',orig,5); (fo,)=struct.unpack_from('<H',orig,7)
print(f'bitreg={orig[bo:fo].hex(" ")} payload=0x{orig[bo]:02x}')
p=subprocess.run([os.path.join(G,'mesh_dec'),os.path.join(G,'_f9.lz'),'200'],capture_output=True,text=True)
print('baseline',p.stdout.strip().replace('\n',' | '))
for name,new in [("bit1 1->0 (leading)",0x00),("bit0 0->1 (suffix)",0x03),("bit7 0->1 (pad)",0x82)]:
    forged=bytearray(orig); forged[bo]=new
    open(os.path.join(G,'_forge9.lz'),'wb').write(forged)
    q=subprocess.run([os.path.join(G,'mesh_dec'),os.path.join(G,'_forge9.lz'),'200'],capture_output=True,text=True)
    print(f'{name} 0x{orig[bo]:02x}->0x{new:02x} :: {q.stdout.strip().replace(chr(10)," | ")}')
