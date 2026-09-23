import os,subprocess
from mut import parse_file,walk_headers,kraft_sum
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
def set_lane_bits(buf,base,start,nbits,val):
    for i in range(nbits):
        bit=(val>>i)&1
        ab=base+((start+i)//8); b=(start+i)%8
        if bit: buf[ab]|=(1<<b)
        else: buf[ab]&=~(1<<b)&0xFF
def get_lane_bits(buf,base,start,nbits):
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
def meta_kraft(meta): return sum(1<<(10-l) for l in meta if l)
for r in recs:
    sub=r["sub"]; s0=r["lane0_start"]; meta=r["meta"]
    print(f"{sub} s0={s0} meta={meta} kraft={meta_kraft(meta)}")
    # OVER: find first 0, set to 1
    for idx,v in enumerate(meta):
        if v==0:
            nm=list(meta); nm[idx]=1
            ks=meta_kraft(nm)
            bb=bytearray(b0)
            # set 3-bit field idx to 1
            set_lane_bits(bb,lane0_base,s0+idx*3,3,1)
            # verify
            got=get_lane_bits(bb,lane0_base,s0+idx*3,3)
            sz=test(bb,f"mover_{sub}{idx}")
            print(f"  OVER meta[{idx}] 0->1 kraft {ks} got={got} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'} orig_byte=0x{b0[lane0_base+(s0+idx*3)//8]:02x} mut_byte=0x{bb[lane0_base+(s0+idx*3)//8]:02x}")
            break
    # UNDER: find first 1, set to 0 (remove)
    for idx,v in enumerate(meta):
        if v==1:
            nm=list(meta); nm[idx]=0
            ks=meta_kraft(nm)
            bb=bytearray(b0)
            set_lane_bits(bb,lane0_base,s0+idx*3,3,0)
            sz=test(bb,f"munder_{sub}{idx}")
            print(f"  UNDER meta[{idx}] 1->0 kraft {ks} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
            break
    # UNDER2: lengthen: first 1->2 (if exists)
    for idx,v in enumerate(meta):
        if v==1:
            nm=list(meta); nm[idx]=2
            ks=meta_kraft(nm)
            bb=bytearray(b0)
            set_lane_bits(bb,lane0_base,s0+idx*3,3,2)
            sz=test(bb,f"munder2_{sub}{idx}")
            print(f"  UNDER2 meta[{idx}] 1->2 kraft {ks} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
            break
