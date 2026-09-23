#!/usr/bin/env python3
"""litrun4 forge — 2-token all-RAW, long form. walk-clean rebuilds.
usage: forge.py R out.bin
design (same as LITRUN3): flags 0 RAWx4, tokc2, distc1, litcR+1, lenc5 (extraR-3>=255).
T0 0x00, T1 0xEE, dist 0x07 (d8), lits 0x41, lb ff+u32le(extra).
ds R+19, bo=fo R+18, blen fo+10, slen blen+1.
walk verify: pos0 tag01 -> pos fo+10 == END ff at slen-1. record walk bytes.
FORGE-FAIL if any u16 overflow (litc/bo/fo) or extra<255 (short form unimpl).
"""
import sys, struct
def fail(msg):
    print(f"FORGE-FAIL {msg}")
    sys.exit(2)
def main():
    if len(sys.argv)!=3:
        print("usage: forge.py R out.bin"); sys.exit(2)
    R=int(sys.argv[1]); out=sys.argv[2]
    litc=R+1; tokc=2; distc=1
    extra=R-3
    if extra<255:
        fail(f"R{R} extra{extra}<255 short-form unimpl")
    lenc=5
    for n,v in [("litc",litc),("tokc",tokc),("lenc",lenc),("distc",distc)]:
        if not (0<=v<=0xFFFF):
            fail(f"R{R} {n}{v}>65535")
    byteregion=litc+tokc+lenc+distc
    bo=9+byteregion; fo=bo
    for n,v in [("bo",bo),("fo",fo)]:
        if not (0<=v<=0xFFFF):
            fail(f"R{R} {n}{v}>65535 (litc{litc})")
    ds=R+19
    if not (1<=ds<=0x7FFFFFFF):
        fail(f"R{R} ds{ds} out of range")
    blen=fo+10; slen=blen+1
    # build
    b=bytearray()
    b.append(0x01); b+=struct.pack('<I',ds); b+=struct.pack('<H',bo); b+=struct.pack('<H',fo)
    b+=bytes([0x41])*litc
    b+=bytes([0x00,0xEE])
    b+=bytes([0xFF])+struct.pack('<I',extra)
    b+=bytes([0x07])
    # empty bitstream
    b+=struct.pack('<HHHHH',0x0000,tokc,lenc,litc,distc)
    b.append(0xFF)
    assert len(b)==slen, f"len{len(b)}!=slen{slen}"
    # walk verify
    pos=0; tag=b[pos]
    assert tag==0x01
    rds=struct.unpack_from('<I',b,pos+1)[0]
    rbo=struct.unpack_from('<H',b,pos+5)[0]
    rfo=struct.unpack_from('<H',b,pos+7)[0]
    assert rds==ds and rbo==bo and rfo==fo
    pos2=rfo+10
    assert pos2==blen, f"pos2{pos2}!=blen{blen}"
    assert b[pos2]==0xFF and pos2==len(b)-1, "END not final"
    # C6 C7
    assert rfo<rds, "C6 fail"
    assert rfo+10 < len(b), "C7 fail"
    # counts
    ftok,flen,flit,fdist=struct.unpack_from('<HHHH',b,rfo+2)
    assert (ftok,flen,flit,fdist)==(tokc,lenc,litc,distc)
    hdr=b[0:9].hex(); ftr=b[rfo:rfo+10].hex()
    lbhex=(bytes([0xFF])+struct.pack('<I',extra)).hex()
    with open(out,'wb') as f: f.write(b)
    print(f"FORGED R{R} ds{ds} litc{litc} extra{extra} lb{lbhex} bo{bo} fo{fo} blen{blen} slen{slen}")
    print(f"WALK tag01 ds{rds} bo{rbo} fo{rfo} blen{blen} endpos{pos2} walkOK C6{rfo}<{rds} C7{rfo+10}<{len(b)}")
    print(f"WHDR {hdr} WFTR {ftr} WEND ff")
if __name__=="__main__":
    main()
