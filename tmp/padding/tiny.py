#!/usr/bin/env python3
# tiny suffix-only blocks: parse byte region, dist sym, suffix_bits vs k. own code.
import os
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def u16le(b,o): return b[o]|(b[o+1]<<8)
tinies=["vec_12_per16_SE05.enc","vec_13_per64_SE05.enc","vec_27_match5k_SE05.enc","vec_30_incr51k_SE05.enc"]
for fn in tinies:
    enc=open(D+"/"+fn,"rb").read()
    # single comp block at 0 + FF
    assert enc[0]==0x01
    ds=u32le(enc,1); bo=u16le(enc,5); fo=u16le(enc,7)
    fp=fo; flags=u16le(enc,fp); tc=u16le(enc,fp+2); lc=u16le(enc,fp+4); litc=u16le(enc,fp+6); dc=u16le(enc,fp+8)
    print(f"{fn} ds={ds} bo={bo} fo={fo} flags={flags:04x} tc={tc} lc={lc} litc={litc} dc={dc}")
    # byte region 9..bo
    br=enc[9:bo]
    print(f"  br({len(br)}): {br.hex(' ')}")
    # consume in order lit,tok,len,dist
    modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    counts=[litc,tc,lc,dc]
    print(f"  modes={modes} counts={counts}")
    cur=0
    for i,nm in enumerate(["lit","tok","len","dist"]):
        m=modes[i]; c=counts[i]
        if m==0: # RAW
            payload=br[cur:cur+c]; cur+=c
            print(f"  {nm} RAW c={c} payload={payload.hex(' ') if len(payload)<64 else payload[:32].hex(' ')+'...'}")
        elif m==1: # REPEAT
            v=br[cur] if c>0 else None; cur+=1 if c>0 else 0
            print(f"  {nm} REPEAT c={c} byte={v:02x}={v} chr={chr(v) if 32<=v<127 else '.'}" if v is not None else f"  {nm} REPEAT c=0")
            if nm=="tok" and v is not None:
                lit_short=(v>>6)&3; new_dist=(v>>5)&1
                if new_dist==0:
                    rep=(v>>3)&3; lens=v&7; lim=7
                else:
                    rep=None; lens=v&0x1F; lim=31
                print(f"    tok decode: lit_short={lit_short} new_dist={new_dist} rep={rep} len_short={lens} lim={lim}")
            if nm=="dist" and v is not None:
                sbits=v>>3; low3=v&7
                print(f"    dist sym: suffix_bits={sbits} low3={low3}")
                # expected suffix total bits in lane0? 1 distance, suffix to lane0 (i=0)
                print(f"    expected lane0 bit_count = {sbits} (single suffix to lane0)")
        elif m==2:
            print(f"  {nm} HUFFMAN c={c} (lanes)")
    print(f"  cursor={cur} brlen={len(br)} match={cur==len(br)}")
    # lanes
    rs=fo-bo; fb=enc[fo-1]; ib=fb>>3
    idx=max(4,(7*ib+12)//8); pay=rs-idx
    print(f"  rs={rs} fb={fb:02x} ib={ib} idx={idx} pay={pay}")
    # parse lanes
    idx_off=bo+pay
    L=[]
    for i in range(7):
        boff=i*ib; byte_off=boff//8; bit_in=boff%8
        v=u32le(enc,idx_off+byte_off); L.append((v>>bit_in)&((1<<ib)-1))
    s=sum(L); l7=pay-s; L.append(l7)
    print(f"  lanes={L}")
    # lane0 final byte
    if L[0]>0:
        off=bo+L[0]-1; orig=enc[off]
        print(f"  lane0 final off={off} orig={orig:02x}")
    # index bytes
    print(f"  index bytes: {enc[idx_off:idx_off+idx].hex(' ')}")
    print()
