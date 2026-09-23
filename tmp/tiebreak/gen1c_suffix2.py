#!/usr/bin/env python3
"""gen1c — suffix width probe: s=2,3. Predict leading-1 hypothesis."""
import subprocess, struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def enc_bytes(name, data):
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"0","0"],capture_output=True,text=True)
    for line in r.stdout.splitlines():
        if line.startswith("ENC bytes:"):
            return bytes(int(x,16) for x in line.split(":",1)[1].strip().split())
    # fallback: need file encode; for now print head
    print(r.stdout[:2000])
    return None

def parse(name, enc):
    assert enc[0]==0x01, f"{name} not COMP: {enc[:16].hex()}"
    ds=struct.unpack_from('<I',enc,1)[0]
    bso=struct.unpack_from('<H',enc,5)[0]
    fo=struct.unpack_from('<H',enc,7)[0]
    br=enc[9:bso]; bs=enc[bso:fo]; footer=enc[fo:fo+10]
    flags=struct.unpack_from('<H',footer,0)[0]
    tc,lc,lic,dc=struct.unpack_from('<HHHH',footer,2)
    print(f"{name}: ds={ds} bso={bso} fo={fo} flags=0x{flags:04x} tok={tc} len={lc} lit={lic} dis={dc}")
    print(f"  br[{len(br)}]={br.hex(' ')}")
    print(f"  bs[{len(bs)}]={bs.hex(' ')}")
    if len(bs)>0:
        ib=bs[-1]>>3; iz=max(4,(7*ib+12)//8); pay=len(bs)-iz
        print(f"  ib={ib} iz={iz} pay={pay} payload={bs[:pay].hex(' ')} index={bs[pay:].hex(' ')}")
        val=int.from_bytes(bs[pay:],'little')
        fl=[(val>>(i*ib))&((1<<ib)-1) for i in range(7)] if ib>0 else [0]*7
        print(f"  lanes={fl} sum={sum(fl)} lane7={pay-sum(fl)}")
    # distance sym
    # byte cursor: lit RAW lic bytes, tok 1, len 2?, dis 1 — parse roughly: last byte of br is dis sym
    if dc>0:
        sym=br[-1]
        print(f"  dis_sym=0x{sym:02x} sb={sym>>3} low={sym&7}")
    print()

# s=2: d=25..56. Use periods 25,32,40,56
for p in [25,32,40,56]:
    pat=bytes([0x41+(i%26) for i in range(p)])
    enc=enc_bytes(f"s2p{p}", pat*6)
    if enc: parse(f"s2p{p} n={len(pat*6)}", enc)

# s=3: d=57..120. periods 57,64,100
for p in [57,64,100]:
    pat=bytes([0x41+(i%26) for i in range(p)])
    enc=enc_bytes(f"s3p{p}", pat*4)
    if enc:
        if enc[0]==0x01: parse(f"s3p{p} n={len(pat*4)}", enc)
        else: print(f"s3p{p}: tag 0x{enc[0]:02x} enclen={len(enc)} (RAW? n={len(pat*4)})")
