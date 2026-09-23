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
r=recs[0]
print("orig",r["lens_vals"],r["full"][64:72])
lane_bases=[blk["pos"]+blk["bo"]+blk["starts"][i] for i in range(8)]
# swap positions 0 and 1: 0->2, 2->0
# pos0: lane0 start65, pos1: lane1 start0
bb=bytearray(b0)
for rec in [r["lenrecs"][0],r["lenrecs"][1]]:
    base=lane_bases[rec["lane"]]
    ab=base+(rec["start"]//8); bit=rec["start"]%8
    print(f"flip lane{rec['lane']} start={rec['start']} off={ab} bit={bit} val={rec['val']} byte 0x{bb[ab]:02x}",end="")
    bb[ab]^=(1<<bit)
    print(f"->0x{bb[ab]:02x}")
open(os.path.join(d,"tmp_swap.bin"),"wb").write(bb)
bm,blm=parse_file(os.path.join(d,"tmp_swap.bin"))
recm,_=walk_headers(bm,blm[0])
rm=recm[0]
print("new",rm.get("lens_vals"),rm.get("full",[0]*72)[64:72] if "full" in rm else "nofull","kraft",kraft_sum(rm["full"]) if "full" in rm else "?","msg",rm.get("main_msg"),"fail",rm.get("fail"))
sz=test(bb,"canon_swap01")
print(f"Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
if sz!=0:
    orig=open(os.path.join(d,"a4_5000.bin"),"rb").read()
    dec=open(os.path.join(d,"mut_canon_swap01.out"),"rb").read()
    import os as _os
    # find first diff
    nd=min(len(orig),len(dec))
    diff=-1
    for i in range(nd):
        if orig[i]!=dec[i]:
            diff=i; break
    print(f"orig_len={len(orig)} dec_len={len(dec)} first_diff={diff} dec[:16]={dec[:16] if len(dec)>=16 else dec} orig[:16]={orig[:16]}")
# also try swapping two same-length codes? same-length swap does nothing (both len2). Try swapping positions 1 and 2 (both len2): flipping? No, both 2, swapping does nothing. Instead test: no-op (flip twice same bit) should accept baseline.
# Try another swap: positions 0 (0) and 5 (0)? both 0, no change. Need different values.
# Try positions 1 (2) and 5 (0): swap
bb2=bytearray(b0)
for rec in [r["lenrecs"][1],r["lenrecs"][5]]:
    base=lane_bases[rec["lane"]]
    ab=base+(rec["start"]//8); bit=rec["start"]%8
    bb2[ab]^=(1<<bit)
open(os.path.join(d,"tmp_swap2.bin"),"wb").write(bb2)
bm2,blm2=parse_file(os.path.join(d,"tmp_swap2.bin"))
recm2,_=walk_headers(bm2,blm2[0])
rm2=recm2[0]
print("swap1-5 new",rm2.get("lens_vals"),"kraft",kraft_sum(rm2["full"]) if "full" in rm2 else "?","fail",rm2.get("fail"))
sz2=test(bb2,"canon_swap15")
print(f"Apple2={sz2} {'REJECT' if sz2==0 else 'ACCEPT'}")
if sz2!=0:
    dec2=open(os.path.join(d,"mut_canon_swap15.out"),"rb").read()
    orig=open(os.path.join(d,"a4_5000.bin"),"rb").read()
    diff=-1
    for i in range(min(len(orig),len(dec2))):
        if orig[i]!=dec2[i]:
            diff=i; break
    print(f"first_diff={diff}")
