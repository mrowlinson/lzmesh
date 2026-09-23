import struct,sys,os
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def walk(path):
    b=open(path,"rb").read()
    print(f"== {os.path.basename(path)} len={len(b)}")
    pos=0; bi=0; total_dec=0
    while True:
        if pos>=len(b):
            print(f"  END-OF-BUFFER without FF at pos={pos}")
            break
        tag=b[pos]
        if tag==0xFF:
            print(f"  pos={pos}: END, trailing={len(b)-pos-1}, total_dec={total_dec}")
            if len(b)-pos-1!=0: print("  !! trailing bytes")
            break
        elif tag==0x00:
            if pos+5>len(b): print("  trunc raw hdr"); break
            ds=u32(b,pos+1)
            print(f"  blk{bi} pos={pos} RAW dec={ds} totlen={5+ds}")
            total_dec+=ds
            pos+=5+ds; bi+=1
        elif tag==0x01:
            if pos+9>len(b): print("  trunc comp hdr"); break
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            totlen=fo+10
            print(f"  blk{bi} pos={pos} COMP dec={ds} boff={bo} foff={fo} totlen={totlen} remain={len(b)-pos}")
            # constraints
            rem=len(b)-pos
            c=[("C1",rem>=9),("C2",ds!=0),("C3",ds<=0x7fffffff),("C4",bo>=9),("C5",bo<=fo),("C6",fo<ds),("C7",fo+10<rem)]
            bad=[k for k,v in c if not v]
            if bad: print(f"    CONSTRAINT FAIL: {bad}")
            total_dec+=ds
            # footer
            if pos+fo+10>len(b): print("    footer OOB"); break
            fp=pos+fo
            flags=u16(b,fp); tc=u16(b,fp+2); lc=u16(b,fp+4); litc=u16(b,fp+6); dc=u16(b,fp+8)
            ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7; res=(flags>>12)&15
            mn={0:"RAW",1:"REPEAT",2:"HUFF"}
            print(f"    footer@+{fo}: flags=0x{flags:04x} lit:{ml}({mn.get(ml,'?')}) tok:{mt}({mn.get(mt,'?')}) len:{mlen}({mn.get(mlen,'?')}) dist:{md}({mn.get(md,'?')}) res={res} | tc={tc} lc={lc} litc={litc} dc={dc}")
            c2=[("C8",tc!=0),("C9",tc<=ds),("C10",lc<=ds),("C11",litc<=ds),("C12",dc<=tc)]
            bad2=[k for k,v in c2 if not v]
            if bad2: print(f"    COUNT FAIL: {bad2}")
            # bitstream index
            rs=fo-bo
            if rs>0:
                last=b[pos+fo-1]
                ib=last>>3
                isize=max(4,(7*ib+12)//8)
                ps=rs-isize
                print(f"    bitstream region={rs} last=0x{last:02x} index_bits={ib} index_size={isize} payload={ps}")
                if not(1<=ib<=23): print("    !! index_bits OOR")
                if not(rs>isize): print("    !! region<=index")
                else:
                    # parse 7 fields
                    idx_off=pos+bo+ps
                    # need 4-byte loads available: check
                    fields=[]
                    for i in range(7):
                        bitpos=i*ib
                        bytepos=ps+(bitpos//8)
                        # load u32le at payload+bytepos within region? spec: load at payload_size+(i*ib)/8
                        # ensure 4 bytes available within region from that point? plus need look-ahead beyond block?
                        # here just parse if within region+? use region bytes + following bytes (footer+rest) for load
                        lo=pos+bo+bytepos
                        if lo+4>len(b): print(f"    lane{i} load OOB"); break
                        w=u32(b,lo) if lo+4<=len(b) else -1
                        # actually u32le load 4 bytes
                        v=(w>>((bitpos%8)))&((1<<ib)-1) if ib>0 else 0
                        fields.append(v)
                    print(f"    lane_bytes[0..6]={fields} sum07={sum(fields)} payload={ps}")
                    starts=[]; s=0
                    for i in range(7):
                        starts.append(s); s+=fields[i]
                    print(f"    lane_starts[0..6]={starts} lane7_start={s} lane7_len={ps-s}")
                    if any(x>ps for x in starts): print("    !! lane start > payload")
                    if s>ps: print("    !! lane7 start > payload (oversubscribed index)")
            elif rs==0:
                print(f"    bitstream EMPTY")
                if 2 in (ml,mt,mlen,md): print("    !! HUFFMAN with empty bitstream")
            else:
                print("    !! negative region")
            pos+=fo+10; bi+=1
            if bi>50: print("  too many blocks"); break
        else:
            print(f"  pos={pos}: BADTAG 0x{tag:02x} -> reject")
            break
for f in sys.argv[1:]:
    walk(os.path.join(d,f) if "/" not in f else f)
