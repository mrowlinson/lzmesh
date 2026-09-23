import os,subprocess,copy
from mut import parse_file,walk_headers,kraft_sum,build_table,lane_bit_to_file
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
def set_lane_bits(buf,lane_base,start_bit,nbits,value):
    for i in range(nbits):
        bit=(value>>i)&1
        abs_byte=lane_base+((start_bit+i)//8)
        b=(start_bit+i)%8
        if bit: buf[abs_byte]|=(1<<b)
        else: buf[abs_byte]&=~(1<<b)&0xFF
def get_lane_bits(buf,lane_base,start_bit,nbits):
    v=0
    for i in range(nbits):
        abs_byte=lane_base+((start_bit+i)//8); b=(start_bit+i)%8
        v|=((buf[abs_byte]>>b)&1)<<i
    return v
def test(b,tag):
    mp=os.path.join(d,f"mut_{tag}.lzmesh"); outp=os.path.join(d,f"mut_{tag}.out")
    open(mp,"wb").write(b)
    p=subprocess.run([PROBE,"dec",mp,outp],capture_output=True,text=True)
    try: sz=int(p.stdout.strip().split()[-1])
    except: sz=-1
    return sz,p.stderr.strip()
def load(p): return bytearray(open(p,"rb").read())
# target a4_5000, blk0, first HUFFMAN = literals
src=os.path.join(d,"a4_5000.lzmesh")
b0,blks=parse_file(src)
blk=blks[0]
print(blk)
recs,_=walk_headers(b0,blk)
for r in recs: print(r["sub"],r["meta"],hex(r["bitmap"]),r["used"],r["main_max"],r["main_msg"])
pos=blk["pos"]; bo=blk["bo"]
lane0_base=pos+bo+blk["starts"][0]
print("lane0_base",lane0_base)
# baseline
sz,_=test(b0,"base_a4")
print("baseline",sz,"want 5000")
# M1: bitmap=0 for literals (lane0_start=0, bitmap at +33, 32 bits)
for subidx,sub in enumerate(["literals","tokens","distances"]):
    # need lane0_start per substream: from recs
    r=recs[subidx]
    s0=r["lane0_start"]
    print(f"{sub} lane0_start={s0} meta={r['meta']} bitmap=0x{r['bitmap']:08x}")
    # M-bitmap0
    bb=bytearray(b0)
    set_lane_bits(bb,lane0_base,s0+33,32,0)
    # verify our decoder sees bitmap0
    b2,bl2=parse_file.__wrapped__ if hasattr(parse_file,"__wrapped__") else (None,None)
    # just test Apple
    sz,_=test(bb,f"bmp0_{sub}")
    print(f"  MUT bitmap0 {sub}: Apple dec={sz} -> {'REJECT' if sz==0 else 'ACCEPT'}")
    # M-meta0 (all zero)
    bb=bytearray(b0)
    set_lane_bits(bb,lane0_base,s0,33,0)
    sz,_=test(bb,f"meta0_{sub}")
    print(f"  MUT meta0 {sub}: Apple dec={sz} -> {'REJECT' if sz==0 else 'ACCEPT'}")
