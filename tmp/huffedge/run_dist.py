import os,subprocess
from mut import parse_file,walk_headers,kraft_sum
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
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
lane_bases=[blk["pos"]+blk["bo"]+blk["starts"][i] for i in range(8)]
rd=recs[2]
print(f"dist used={rd['used']} nz={rd['main_nz']} max={rd['main_max']} lens[:10]={rd['lens_vals'][:10]}")
found_o=None; found_u=None
for rec in rd["lenrecs"][:30]:
    base=lane_bases[rec["lane"]]
    ab=base+(rec["start"]//8); bit=rec["start"]%8
    bb2=bytearray(b0); bb2[ab]^=(1<<bit)
    open(os.path.join(d,"tmp_d.bin"),"wb").write(bb2)
    bm,blm=parse_file(os.path.join(d,"tmp_d.bin"))
    try: recm,_=walk_headers(bm,blm[0])
    except: continue
    if len(recm)<3: continue
    rm=recm[2]
    if "full" not in rm: continue
    ks=kraft_sum(rm["full"])
    ham=sum(1 for a,b in zip(rd["full"],rm["full"]) if a!=b)
    if ks>1024 and not found_o:
        found_o=(rec,ab,bit,ks,ham,rm.get("main_msg"))
    if ks<1024 and ks>0 and not found_u:
        found_u=(rec,ab,bit,ks,ham,rm.get("main_msg"))
    if found_o and found_u: break
print("over",found_o)
print("under",found_u)
for name,f in [("dist_over",found_o),("dist_under",found_u)]:
    if not f: continue
    rec,ab,bit,ks,ham,msg=f
    bb2=bytearray(b0); bb2[ab]^=(1<<bit)
    sz=test(bb2,f"main_{name}")
    print(f"{name} i={rec['i']} lane{rec['lane']} start={rec['start']} val={rec['val']} len={rec['len']} ks={ks} ham={ham} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'} off={ab} 0x{b0[ab]:02x}->0x{bb2[ab]:02x}")
# bitmap0 for a16_5000 all 4
src2=os.path.join(d,"a16_5000.lzmesh")
b02,blks2=parse_file(src2); blk2=blks2[0]
recs2,_=walk_headers(b02,blk2)
lb2=blk2["pos"]+blk2["bo"]+blk2["starts"][0]
def setb(buf,base,start,nbits,val):
    for i in range(nbits):
        bit=(val>>i)&1
        ab=base+((start+i)//8); b=(start+i)%8
        if bit: buf[ab]|=(1<<b)
        else: buf[ab]&=~(1<<b)&0xFF
for r in recs2:
    bb=bytearray(b02)
    setb(bb,lb2,r["lane0_start"]+33,32,0)
    sz=test(bb,f"bmp0_a16_{r['sub']}")
    print(f"a16 bmp0 {r['sub']} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
