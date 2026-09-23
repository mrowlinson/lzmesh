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
print(r["lens_vals"])
lane_bases=[blk["pos"]+blk["bo"]+blk["starts"][i] for i in range(8)]
# empty main: flip all 2->0 (lanes 1-4 first bits)
bb=bytearray(b0)
flips=[]
for rec in r["lenrecs"]:
    if rec["val"]==2:
        base=lane_bases[rec["lane"]]
        ab=base+(rec["start"]//8); bit=rec["start"]%8
        orig=bb[ab]
        bb[ab]^=(1<<bit)
        flips.append((rec["lane"],ab,bit,orig,bb[ab]))
print("flips",flips)
open(os.path.join(d,"tmp_empty.bin"),"wb").write(bb)
bm,blm=parse_file(os.path.join(d,"tmp_empty.bin"))
recm,_=walk_headers(bm,blm[0])
rm=recm[0]
print("our lens",rm.get("lens_vals"),"kraft",kraft_sum(rm.get("full",[0]*256)) if "full" in rm else "nofull","msg",rm.get("main_msg"),"fail",rm.get("fail"))
sz=test(bb,"main_empty_lit")
print("Apple",sz,"REJECT" if sz==0 else "ACCEPT")
# also test tokens main over/under via 1-bit flips with cascade analysis
# For tokens, need to search flips that give clean over/under with small Hamming
# Brute force: for each lenrec bit, flip, re-decode, compute kraft + hamming
import copy
rt=recs[1]
print("tokens lens",rt["lens_vals"][:20],"... used",rt["used"],"nz",rt["main_nz"],"max",rt["main_max"])
# To brute force, need to re-decode mutated used symbols. Simplest: flip bit, write temp, walk.
# Try first 20 bits in length region (each symbol's first bit)
found_over=None; found_under=None
for rec in rt["lenrecs"][:40]:
    base=lane_bases[rec["lane"]]
    # flip first bit of code (start)
    bb2=bytearray(b0)
    ab=base+(rec["start"]//8); bit=rec["start"]%8
    bb2[ab]^=(1<<bit)
    open(os.path.join(d,"tmp_search.bin"),"wb").write(bb2)
    bm2,blm2=parse_file(os.path.join(d,"tmp_search.bin"))
    try:
        recm2,_=walk_headers(bm2,blm2[0])
    except Exception as e:
        continue
    # recm2[1] is tokens (since literals unaffected? Actually literals header same, but tokens header same meta/bitmap, only lens changed? Wait flip in tokens lens region affects tokens lens only, literals unaffected. Good.)
    if len(recm2)<2: continue
    rm2=recm2[1]
    if "full" not in rm2: continue
    ks=kraft_sum(rm2["full"])
    # hamming vs orig
    orig_full=rt["full"]; new_full=rm2["full"]
    ham=sum(1 for a,b in zip(orig_full,new_full) if a!=b)
    msg=rm2.get("main_msg"); fail=rm2.get("fail")
    #print(f"flip tok i={rec['i']} lane{rec['lane']} start={rec['start']} val={rec['val']} -> ks={ks} ham={ham} {msg}")
    if ks>1024 and found_over is None:
        found_over=(rec,ab,bit,ks,ham,msg)
    if ks<1024 and ks>0 and found_under is None:
        found_under=(rec,ab,bit,ks,ham,msg)
    if found_over and found_under: break
print("found_over",found_over)
print("found_under",found_under)
for name,found in [("tok_over",found_over),("tok_under",found_under)]:
    if not found: continue
    rec,ab,bit,ks,ham,msg=found
    bb2=bytearray(b0); bb2[ab]^=(1<<bit)
    sz=test(bb2,f"main_{name}")
    print(f"{name} i={rec['i']} lane{rec['lane']} start={rec['start']} ks={ks} ham={ham} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'} byte 0x{b0[ab]:02x}->0x{bb2[ab]:02x} off={ab}")
