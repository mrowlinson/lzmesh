#!/usr/bin/env python3
"""Own framing+footer+lane-index parser (hypotheses under test, not assumed truth).
Parses per S2.3/S2.5/S3.3 hypotheses and reports consistency checks.
Usage: parse.py <encoded.lz> [label]
"""
import sys, struct

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

MODENAME={0:"RAW",1:"REPEAT",2:"HUFFMAN"}

def parse_lane_index(region):
    """Hypothesis S3.3: index_bits=top5 of last byte, index_size=max(4,(7*ib+12)//8),
    7 fields LSB-first contiguous, lane7 implicit."""
    rs=len(region)
    if rs==0: return None
    last=region[-1]
    ib=last>>3
    idx_size=max(4,(7*ib+12)//8)
    out={"region_size":rs,"last_byte":last,"index_bits":ib,"index_size":idx_size,
         "payload_size":rs-idx_size if rs>idx_size else None}
    if rs<=idx_size:
        out["ok"]=False; out["why"]="region<=index_size"
        return out
    ps=rs-idx_size
    # read 7 fields LSB-first contiguous across index bytes
    # index bytes = region[ps:]
    # bit k of index = bit (k%8) of byte ps+k//8
    fields=[]
    for i in range(7):
        val=0
        for b in range(ib):
            bitpos=i*ib+b
            bytepos=ps+bitpos//8
            if bytepos>=rs:
                val=None; break
            bit=(region[bytepos]>>(bitpos%8))&1
            val|=(bit<<b)
        fields.append(val)
    out["fields"]=fields
    if any(v is None for v in fields):
        out["ok"]=False; out["why"]="field overrun"; return out
    s=sum(fields)
    out["sum07"]=s
    out["lane7"]=ps-s
    # u32le-load check S3.3.f: load at ps+(i*ib)//8 must have 4 bytes available within region?
    # hypothesis says "MUST have 4 bytes available" — test against region end
    loads=[]
    for i in range(7):
        off=ps+(i*ib)//8
        loads.append((off, off+4<=rs))
    out["loads"]=loads
    # spare bits check: total index bits capacity = idx_size*8; used = 7*ib; spare = cap-used
    # hypothesis S3.3.e: at least 5 spare bits in final byte
    out["spare_total"]=idx_size*8-7*ib
    # top5 of last byte = ib; low3 of last byte = leftover index payload bits (if any)
    out["last_low3"]=last&7
    # validity per S3.3.a/b/d: ib in 1..23, rs>idx, all lane starts<=ps, lane7>=0
    starts=[]; acc=0
    for v in fields:
        starts.append(acc); acc+=v
    starts.append(acc)  # lane7 start
    out["starts"]=starts
    out["ok"]= (1<=ib<=23) and (rs>idx_size) and (out["lane7"]>=0) and all(x<=ps for x in starts)
    return out

def main():
    path=sys.argv[1]; label=sys.argv[2] if len(sys.argv)>2 else path
    b=open(path,'rb').read()
    e=len(b)
    print(f"== {label}: total={e}")
    pos=0; blk=0
    while True:
        if pos>=e:
            print("WALK-FAIL: no terminator"); return 1
        tag=b[pos]
        if tag==0xFF:
            print(f"END pos={pos} trailing={e-pos-1}")
            break
        elif tag==0x00:
            rs=u32le(b,pos+1)
            print(f"blk{blk} RAW pos={pos} raw_size={rs} blen={5+rs}")
            pos+=5+rs; blk+=1
        elif tag==0x01:
            ds=u32le(b,pos+1); bo=u16le(b,pos+5); fo=u16le(b,pos+7)
            print(f"blk{blk} COMP pos={pos} decoded={ds} bo={bo} fo={fo} blen={fo+10}")
            # constraints C1..C7
            rem=e-pos
            c=[("C1 rem>=9",rem>=9),("C2 ds!=0",ds!=0),("C3 ds<=0x7fffffff",ds<=0x7fffffff),
               ("C4 bo>=9",bo>=9),("C5 bo<=fo",bo<=fo),("C6 fo<ds",fo<ds),
               ("C7 fo+10<rem",fo+10<rem)]
            bad=[n for n,v in c if not v]
            if bad: print(f"  CONSTRAINT-FAIL: {bad}")
            # footer
            fpos=pos+fo
            flags=u16le(b,fpos); tc=u16le(b,fpos+2); lc=u16le(b,fpos+4); litc=u16le(b,fpos+6); dc=u16le(b,fpos+8)
            ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7; rsv=(flags>>12)&15
            print(f"  footer@{fpos}: flags=0x{flags:04x} modes L={ml}({MODENAME.get(ml,'?')}) T={mt}({MODENAME.get(mt,'?')}) N={mlen}({MODENAME.get(mlen,'?')}) D={md}({MODENAME.get(md,'?')}) rsv={rsv} counts tok={tc} len={lc} lit={litc} dist={dc}")
            c2=[("C8 tc!=0",tc!=0),("C9 tc<=ds",tc<=ds),("C10 lc<=ds",lc<=ds),("C11 litc<=ds",litc<=ds),("C12 dc<=tc",dc<=tc)]
            bad2=[n for n,v in c2 if not v]
            if bad2: print(f"  COUNT-FAIL: {bad2}")
            # byte region consumption hypothesis S3.2.a: RAW consumes count, REPEAT consumes 1 (if count>0 else 0)
            modes=[ml,mt,mlen,md]; counts=[litc,tc,lc,dc]
            expect=0
            for m,cnt in zip(modes,counts):
                if m==0: expect+=cnt
                elif m==1: expect+=(1 if cnt>0 else 0)
                elif m==2: pass
                else: expect=None; break
            byteregion_len=bo-9
            print(f"  byte_region len={byteregion_len} expect_consume={expect} {'OK' if expect==byteregion_len else 'MISMATCH' if expect is not None else 'RESVMODE'}")
            # bitstream region
            region=b[pos+bo:pos+fo]
            print(f"  bitstream region_size={len(region)}")
            n_huff=sum(1 for m in modes if m==2)
            if len(region)==0:
                print(f"  bitstream EMPTY n_huff={n_huff} {'FAIL:S3.2.c' if n_huff>0 else 'ok-empty'}")
            else:
                li=parse_lane_index(region)
                print(f"  laneidx: ib={li['index_bits']} idx_size={li['index_size']} payload={li['payload_size']} fields={li.get('fields')} lane7={li.get('lane7')} starts={li.get('starts')} spare_total={li.get('spare_total')} last=0x{li['last_byte']:02x} ok={li.get('ok')}")
                if "loads" in li:
                    badloads=[i for i,(off,ok4) in enumerate(li["loads"]) if not ok4]
                    if badloads: print(f"  load4-FAIL lanes {badloads} {li['loads']}")
                # S3.3.e encoder rule check: ib == floor(log2(max_lane))+1 ?
                if li.get('payload_size') is not None and li.get('fields') is not None:
                    import math
                    lanes=list(li['fields'])+[li['lane7']]
                    mx=max(lanes)
                    if mx>0:
                        pred=mx.bit_length()
                        print(f"  lane_bytes={lanes} max={mx} pred_ib={pred} match={pred==li['index_bits']}")
            pos+=fo+10; blk+=1
        else:
            print(f"BADTAG 0x{tag:02x} at {pos}"); return 1
    return 0

sys.exit(main())
