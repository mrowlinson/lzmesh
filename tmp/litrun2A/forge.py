#!/usr/bin/env python3
# litrun2A forge: 2-token all-RAW, T0=(lit0,rep0 L2), T1=(litR,new L16 d8)
import struct,sys,os
OUT=os.path.dirname(os.path.abspath(__file__))
RS=[41,64,100,200,252,253,254,255,256,257,258,259,260]
def forge(R):
  litc=R+1
  tokc=2
  # length bytes
  extra=R-3
  if extra<255:
    lb=struct.pack('B',extra)
  else:
    lb=b'\xff'+struct.pack('<I',extra)
  lenc=len(lb)
  distc=1
  flags=0x0000
  toks=bytes([0x00,0xEE])
  lits=b'\x41'*litc
  dists=bytes([0x07])  # sb0 low3=7 => d8
  byte_region=lits+toks+lb+dists
  bo=9+len(byte_region)
  fo=bo
  ds=R+19
  hdr=struct.pack('B',0x01)+struct.pack('<I',ds)+struct.pack('<H',bo)+struct.pack('<H',fo)
  footer=struct.pack('<HHHHH',flags,tokc,lenc,litc,distc)
  blob=hdr+byte_region+footer+bytes([0xFF])
  assert len(blob)==fo+10+1
  return blob,dict(R=R,ds=ds,litc=litc,lenc=lenc,bo=bo,fo=fo,blen=fo+10,slen=len(blob),extra=extra)
if __name__=='__main__':
  for R in RS:
    blob,m=forge(R)
    p=os.path.join(OUT,f'r{R:03d}.bin')
    open(p,'wb').write(blob)
    print(f"R={R} ds={m['ds']} litc={m['litc']} lenc={m['lenc']} extra={m['extra']} bo={m['bo']} fo={m['fo']} blen={m['blen']} slen={m['slen']}")
