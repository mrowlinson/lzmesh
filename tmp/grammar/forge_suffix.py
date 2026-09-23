#!/usr/bin/env python3
"""forge_suffix.py — flip lane bits to test sb vs sb+1."""
import os, subprocess, struct
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
orig=open(os.path.join(G,'_f40.lz'),'rb').read()
(ds,)=struct.unpack_from('<I',orig,1); (bo,)=struct.unpack_from('<H',orig,5); (fo,)=struct.unpack_from('<H',orig,7)
print(f'bo={bo} fo={fo} bitreg={orig[bo:fo].hex(" ")} payload_byte=0x{orig[bo]:02x}')
baseline_hash="b65283600783ef9b"
def test(name, new_byte):
    forged=bytearray(orig)
    forged[bo]=new_byte
    path=os.path.join(G,'_forge.lz')
    open(path,'wb').write(forged)
    p=subprocess.run([os.path.join(G,'mesh_dec'),path,'80'],capture_output=True,text=True)
    out=p.stdout.strip().replace('\n',' | ')
    print(f'{name} byte 0x{orig[bo]:02x}->0x{new_byte:02x} ({orig[bo]:08b}->{new_byte:08b}) :: {out}')
# orig 05=00000101 (bits0,2 set). sb2: data bits0-1=01 (suffix1), bit2=1 (leading? or padding?), bits3-7=0.
test("flip bit2 1->0 (leading/padding)", 0x01)  # 00000001
test("flip bit7 0->1 (high padding)", 0x85)  # 10000101
test("flip bit0 1->0 (suffix LSB)", 0x04)  # 00000100
test("flip bit1 0->1 (suffix MSB)", 0x07)  # 00000111
test("zero byte", 0x00)
# also flip bit3 (padding, 0->1)
test("flip bit3 0->1 (padding)", 0x0d)  # 00001101
