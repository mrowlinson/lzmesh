#!/usr/bin/env python3
"""deep2: permutation test for footer count order + first-ds vs total + comp ds min. reads saved inputs/outputs."""
import os, struct, collections, itertools
ROOT=os.path.dirname(os.path.abspath(__file__))
IN_DIR=os.path.join(ROOT,"inputs"); OUT_DIR=os.path.join(ROOT,"outputs")
def r_u32le(b,o): return struct.unpack_from('<I',b,o)[0]
def r_u16le(b,o): return struct.unpack_from('<H',b,o)[0]
def walk(s):
    n=len(s); pos=0; blocks=[]; ssum=0
    while True:
        if pos>=n: return (False,blocks,ssum,f"overrun")
        tag=s[pos]
        if tag==0xFF:
            if pos!=n-1: return (False,blocks,ssum,"trail")
            return (True,blocks,ssum,"")
        elif tag==0x00:
            if pos+5>n: return (False,blocks,ssum,"rhdr")
            ds=r_u32le(s,pos+1)
            if ds==0: return (False,blocks,ssum,"rds0")
            end=pos+5+ds
            if end>n: return (False,blocks,ssum,"rov")
            blocks.append(("raw",pos,end,ds,None,None)); ssum+=ds; pos=end
        elif tag==0x01:
            if pos+9>n: return (False,blocks,ssum,"chdr")
            ds=r_u32le(s,pos+1); bo=r_u16le(s,pos+5); fo=r_u16le(s,pos+7)
            end=pos+fo+10
            if end>n: return (False,blocks,ssum,"cov")
            blocks.append(("comp",pos,end,ds,bo,fo)); ssum+=ds; pos=end
        else: return (False,blocks,ssum,f"badtag{tag}")
files=sorted(f for f in os.listdir(OUT_DIR) if f.endswith(".bin"))
print(f"files={len(files)}")
# collect comp footers: list of (ds, slots[4], name)
footers=[]
first_ds_vs_total=[]  # (name, first_ds, total_in, nblocks)
comp_ds=[]
for fn in files:
    with open(os.path.join(OUT_DIR,fn),"rb") as f: enc=f.read()
    with open(os.path.join(IN_DIR,fn),"rb") as f: inp=f.read()
    ok,blocks,ssum,err=walk(enc)
    if not ok:
        print(f"WALKFAIL {fn} {err}"); continue
    if blocks:
        first_ds_vs_total.append((fn,blocks[0][3],len(inp),len(blocks)))
    for typ,s,e,ds,bo,fo in blocks:
        if typ=="comp":
            comp_ds.append(ds)
            fpos=s+fo
            slots=[r_u16le(enc,fpos+2+i*2) for i in range(4)]  # [s0,s1,s2,s3] = file order tok,len,lit,dist per hypothesis
            footers.append((ds,slots,fn))
print(f"footers={len(footers)} comp_ds_min={min(comp_ds) if comp_ds else None} comp_ds_max={max(comp_ds) if comp_ds else None}")
# first-ds vs total for multi
multi=[t for t in first_ds_vs_total if t[3]>1]
print(f"multi_n={len(multi)}")
for fn,fds,tot,nb in sorted(multi,key=lambda x:x[2])[:12]:
    print(f"  multi {fn} first_ds={fds} total={tot} first_eq_total={fds==tot}")
print(f"multi_first_eq_total={sum(1 for _,fds,tot,_ in multi if fds==tot)}/{len(multi)}")
# single: first_ds==total?
single=[t for t in first_ds_vs_total if t[3]==1]
print(f"single_first_eq_total={sum(1 for _,fds,tot,_ in single if fds==tot)}/{len(single)}")
# permutation test: slots are [a,b,c,d] in file order. Hypothesis H: tok=a,len=b,lit=c,dist=d.
# For each perm p of (tok,len,lit,dist) <- slots indices, count C8-C12 violations across all footers.
# C8 tok!=0; C9 tok<=ds; C10 len<=ds; C11 lit<=ds; C12 dist<=tok
labels=["tok","len","lit","dist"]
perms=list(itertools.permutations([0,1,2,3]))
print(f"perms={len(perms)}")
viol_by_perm={}
for p in perms:
    # p = (slot_for_tok, slot_for_len, slot_for_lit, slot_for_dist)
    v8=v9=v10=v11=v12=0
    for ds,slots,fn in footers:
        tok=slots[p[0]]; lenc=slots[p[1]]; litc=slots[p[2]]; distc=slots[p[3]]
        if not (tok!=0): v8+=1
        if not (tok<=ds): v9+=1
        if not (lenc<=ds): v10+=1
        if not (litc<=ds): v11+=1
        if not (distc<=tok): v12+=1
    tot=v8+v9+v10+v11+v12
    viol_by_perm[p]=tot
    print(f"perm tok=s{p[0]} len=s{p[1]} lit=s{p[2]} dist=s{p[3]} viol={tot} (C8={v8} C9={v9} C10={v10} C11={v11} C12={v12})")
zero_perms=[p for p,t in viol_by_perm.items() if t==0]
print(f"zero_violation_perms={len(zero_perms)} {zero_perms}")
# hypothesis is (0,1,2,3)
print(f"hypothesis_(0,1,2,3)_viol={viol_by_perm[(0,1,2,3)]}")
# distinct (tag,first_ds) vs distinct first4
first4_c=collections.Counter()
tagds_c=collections.Counter()
for fn in files:
    with open(os.path.join(OUT_DIR,fn),"rb") as f: enc=f.read()
    first4_c[enc[:4]]+=1
    tag=enc[0]
    if tag in (0x00,0x01) and len(enc)>=5:
        ds=r_u32le(enc,1)
        tagds_c[(tag,ds)]+=1
    elif tag==0xFF:
        tagds_c[(tag,None)]+=1
print(f"distinct_first4={len(first4_c)} distinct_tag_firstds={len(tagds_c)}")
# check: for ds<2^24, first4 should equal tag + low3(ds); verify collisions match
mismatch=0
for fn in files:
    with open(os.path.join(OUT_DIR,fn),"rb") as f: enc=f.read()
    if enc[0] in (0,1) and len(enc)>=5:
        ds=r_u32le(enc,1)
        if ds < (1<<24):
            # first4 = tag + ds_low3
            expect = bytes([enc[0]])+struct.pack('<I',ds)[:3]
            if enc[:4]!=expect:
                mismatch+=1
print(f"first4_vs_tagds_mismatch={mismatch}")
# footer flags full range check: max flags value (should be <0x1000 if hinib always 0)
# also check reserved mode values 3-7 per position: already 0, but confirm max mode per pos
