import os,subprocess
from mut import parse_file,walk_headers,kraft_sum
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
def setb(buf,base,start,nbits,val):
    for i in range(nbits):
        bit=(val>>i)&1
        ab=base+((start+i)//8); b=(start+i)%8
        if bit: buf[ab]|=(1<<b)
        else: buf[ab]&=~(1<<b)&0xFF
def getb(buf,base,start,nbits):
    v=0
    for i in range(nbits):
        ab=base+((start+i)//8); b=(start+i)%8
        v|=((buf[ab]>>b)&1)<<i
    return v
def test(b,tag):
    mp=os.path.join(d,f"mut_{tag}.lzmesh"); outp=os.path.join(d,f"mut_{tag}.out")
    open(mp,"wb").write(b)
    p=subprocess.run([PROBE,"dec",mp,outp],capture_output=True,text=True)
    try: sz=int(p.stdout.strip().split()[-1])
    except: sz=-1
    return sz
src=os.path.join(d,"a4_5000.lzmesh")
b0,blks=parse_file(src); blk=blks[0]
recs,_=walk_headers(b0,blk)
lane0_base=blk["pos"]+blk["bo"]+blk["starts"][0]
for r in recs:
    sub=r["sub"]; s0=r["lane0_start"]; gb=r["bitmap"]
    pop=bin(gb).count("1")
    print(f"== {sub} bitmap=0x{gb:08x} pop={pop} used={r['used']}")
    # flip bit0 (LSB) and a set bit and an unset bit
    # find one set bit and one unset bit
    setbit=None; unsetbit=None
    for g in range(32):
        if (gb>>g)&1 and setbit is None: setbit=g
        if not((gb>>g)&1) and unsetbit is None: unsetbit=g
    for name,bit in [("clear_set",setbit),("set_unset",unsetbit)]:
        if bit is None: continue
        newgb=gb^(1<<bit)
        newpop=bin(newgb).count("1")
        bb=bytearray(b0)
        # bitmap at s0+33, 32 bits LSB-first: bit g = (word>>g)&1, wire bit g = s0+33+g
        # flip wire bit = s0+33+bit
        ab=lane0_base+((s0+33+bit)//8); b=(s0+33+bit)%8
        orig_byte=bb[ab]
        bb[ab]^=(1<<b)
        # verify
        got=getb(bb,lane0_base,s0+33,32)
        print(f"  {name} g={bit} {pop}->{newpop} used {r['used']}->{8*newpop} got=0x{got:08x} off={ab} 0x{orig_byte:02x}->0x{bb[ab]:02x} bit={b}")
        # our decode
        open(os.path.join(d,"tmp_bmp.bin"),"wb").write(bb)
        bm,blm=parse_file(os.path.join(d,"tmp_bmp.bin"))
        try: recm,_=walk_headers(bm,blm[0])
        except Exception as e:
            print(f"    our walk exc {e}"); sz=test(bb,f"bmpflip_{sub}{bit}"); print(f"    Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}"); continue
        rm=None
        for x in recm:
            if x["sub"]==sub:
                rm=x; break
        if rm is None:
            print(f"    our: no rec (earlier fail)")
        else:
            print(f"    our: meta_msg={rm.get('meta_msg')} main_msg={rm.get('main_msg')} fail={rm.get('fail')} used={rm.get('used')} main_max={rm.get('main_max')}")
        sz=test(bb,f"bmpflip_{sub}{bit}")
        print(f"    Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
