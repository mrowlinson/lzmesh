import os,subprocess,copy
from mut import parse_file,walk_headers,kraft_sum,build_table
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
# analyze literals in a4_5000: meta 1-bit codes, used=8
src=os.path.join(d,"a4_5000.lzmesh")
b0,blks=parse_file(src); blk=blks[0]
recs,_=walk_headers(b0,blk)
r=recs[0]  # literals
print("lit",r["meta"],r["lens_vals"],r["full"][0x40:0x48] if len(r["full"])>0x48 else r["full"])
# full lengths for groups: bitmap 0x100 = group 8 => symbols 64..71 (0x40..0x47)
# lens_vals 8 values -> full[64..71]
print("full64-71",r["full"][64:72])
print("lenrecs",r["lenrecs"])
# meta table: symbols 0->code0, 2->code1 (both len1). Check canonical:
# lengths [1,0,1,...]: count1=2, first_code[1]=0, sym0->0, sym2->1. rev1: 0->0,1->1. So bit0=>sym0(len0), bit1=>sym2(len2).
# Flipping any length bit flips 0<->2, single change, no cascade.
# Current lens_vals? need exact
# Compute kraft for each single flip (0->2 or 2->0)
from collections import Counter
print(Counter(r["lens_vals"]))
# main full: 4 nonzero (len2), 4 zeros? Let's see: 8 vals, 4x2,4x0? nonzero 4.
# Kraft main: 4 symbols len2: 4*256=1024 ok.
# Flip one 0->2: 5x len2 => 5*256=1280 over. Flip one 2->0: 3x len2 =>768 under.
# Perfect over/under with 1-bit flips.
# Find which lenrec corresponds to 0 vs 2
for rec in r["lenrecs"]:
    print(rec)
# test one over (0->2) and one under (2->0)
# need lane bases
lane_bases=[blk["pos"]+blk["bo"]+blk["starts"][i] for i in range(8)]
print("bases",lane_bases)
# pick first 0 and first 2
for rec in r["lenrecs"]:
    if rec["val"]==0:
        first0=rec; break
for rec in r["lenrecs"]:
    if rec["val"]==2:
        first2=rec; break
print("first0",first0,"first2",first2)
for name,rec in [("over0to2",first0),("under2to0",first2)]:
    bb=bytearray(b0)
    base=lane_bases[rec["lane"]]
    ab=base+(rec["start"]//8); b=rec["start"]%8
    orig_bit=(bb[ab]>>b)&1
    print(f"{name} lane{rec['lane']} start={rec['start']} file_off={ab} bit={b} orig_bit={orig_bit} orig_val={rec['val']} orig_byte=0x{bb[ab]:02x}")
    bb[ab]^=(1<<b)
    print(f"  mut_byte=0x{bb[ab]:02x}")
    # verify our decode: walk mutated
    bmut,_=parse_file.__code__,None
    # re-parse mutated bytes directly (need to bypass file read): write temp then parse
    open(os.path.join(d,"tmp_mut.bin"),"wb").write(bb)
    bm,blm=parse_file(os.path.join(d,"tmp_mut.bin"))
    recm,_=walk_headers(bm,blm[0])
    rm=recm[0]
    print(f"  our decode: lens={rm.get('lens_vals')} kraft={kraft_sum(rm.get('full',[0]*256)) if 'full' in rm else 'fail'} msg={rm.get('main_msg')} fail={rm.get('fail')}")
    sz=test(bb,f"main_{name}")
    print(f"  Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
