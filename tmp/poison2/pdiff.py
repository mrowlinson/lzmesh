#!/usr/bin/env python3
"""poison2 diff — own analysis, three poisons.
computes per-poison changed extent + runs, cross-poison gap verdict.
"""
import hashlib, os
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/poison2"
poisons = {"A5": 0xA5, "5A": 0x5A, "00": 0x00}
pres, posts = {}, {}
for k, pv in poisons.items():
    pre = open(f"{D}/pre_{k}.bin","rb").read()
    post = open(f"{D}/post_{k}.bin","rb").read()
    assert len(pre)==65536 and len(post)==65536, k
    pres[k], posts[k] = pre, post
    # pre check: all poison?
    npre_bad = sum(1 for b in pre if b != pv)
    print(f"{k} pre md5={hashlib.md5(pre).hexdigest()} bad={npre_bad} post md5={hashlib.md5(post).hexdigest()}")

def runs(mask):
    out=[]; i=0; n=len(mask)
    while i<n:
        if mask[i]:
            j=i
            while j<n and mask[j]: j+=1
            out.append((i,j-1,j-i)); i=j
        else: i+=1
    return out

per={}
for k,pv in poisons.items():
    post=posts[k]
    ch=[1 if b!=pv else 0 for b in post]
    nch=sum(ch)
    idx=[i for i,c in enumerate(ch) if c]
    lo,hi=idx[0],idx[-1]
    cruns=runs(ch)
    # unchanged runs inside [lo..hi] = gaps
    gaps=[]
    i=lo
    while i<=hi:
        if post[i]==pv:
            j=i
            while j<=hi and posts[k][j]==pv: j+=1
            gaps.append((i,j-1,j-i)); i=j
        else: i+=1
    per[k]=(nch,lo,hi,cruns,gaps)
    print(f"\n== {k} poison=0x{pv:02X} nchanged={nch} extent=[{lo}..{hi}] span={hi-lo+1} nruns={len(cruns)} ngaps={len(gaps)}")
    print("changed runs:")
    for s,e,l in cruns: print(f"  [{s}..{e}] len={l}")
    print("gap runs (unchanged inside extent):")
    for s,e,l in gaps: print(f"  [{s}..{e}] len={l} val=0x{pv:02X}")

# VERDICT3 reference ranges
V_gap=(17452,18491); V_tail=(18492,19003); V_blkend=17451
print(f"\n== VERDICT3 ranges on OUR posts: gap=[{V_gap[0]}..{V_gap[1]}] tail=[{V_tail[0]}..{V_tail[1]}] blkend={V_blkend}")
for k,pv in poisons.items():
    post=posts[k]
    g=post[V_gap[0]:V_gap[1]+1]
    npois=sum(1 for b in g if b==pv)
    uniq=sorted(set(g))
    print(f"{k} gap {len(g)}B nPoison={npois}/{len(g)} nunique={len(uniq)} uniq[:16]={uniq[:16]} head={g[:32].hex()}")

# cross-poison verdict per offset
A,B,C=posts["A5"],posts["5A"],posts["00"]
def cls(i):
    a,b,c=A[i],B[i],C[i]
    if a==0xA5 and b==0x5A and c==0x00: return "UNTOUCHED"
    if a==b==c: return f"WRITTEN const=0x{a:02X}"
    return f"MIXED A5=0x{a:02X} 5A=0x{b:02X} 00=0x{c:02X}"

# full-65536 tallies
from collections import Counter
ct=Counter()
for i in range(65536): ct[cls(i).split()[0]]+=1
print("\n== full-65536 cross-poison tallies (by class head):", dict(ct))

# gap [17452..18491] verdict
print(f"\n== gap [{V_gap[0]}..{V_gap[1]}] cross-poison (1040B):")
touch=const=mixed=0
mixed_ex=[]; const_vals=Counter()
for i in range(V_gap[0],V_gap[1]+1):
    c=cls(i)
    if c=="UNTOUCHED": touch+=1
    elif c.startswith("WRITTEN"): const+=1; const_vals[c]+=1
    else: mixed+=1; mixed_ex.append((i,c))
print(f"UNTOUCHED={touch} WRITTEN-const={const} MIXED={mixed}")
if const_vals: print("const histogram:", dict(const_vals.most_common(8)))
if mixed_ex:
    print(f"mixed examples ({len(mixed_ex)}):")
    for i,c in mixed_ex[:20]: print(f"  {i}: {c}")

# tail [18492..19003] verdict (expect WRITTEN const — lengths/perms/ramps)
print(f"\n== tail [{V_tail[0]}..{V_tail[1]}] cross-poison (512B):")
touch=const=mixed=0; mixed_ex=[]
for i in range(V_tail[0],V_tail[1]+1):
    c=cls(i)
    if c=="UNTOUCHED": touch+=1
    elif c.startswith("WRITTEN"): const+=1
    else: mixed+=1; mixed_ex.append((i,c))
print(f"UNTOUCHED={touch} WRITTEN-const={const} MIXED={mixed}")
if mixed_ex:
    for i,c in mixed_ex[:20]: print(f"  {i}: {c}")

# [0..11] + [20480..) checks
print("\n== edge checks:")
for s,e in [(0,11),(20480,65535)]:
    t=c2=m=0
    for i in range(s,e+1):
        cl=cls(i)
        if cl=="UNTOUCHED": t+=1
        elif cl.startswith("WRITTEN"): c2+=1
        else: m+=1
    print(f"[{s}..{e}] UNTOUCHED={t} WRITTEN={c2} MIXED={m}")

# own largest gap (from A5 gaps) cross-poison
_,_,_,_,gapsA5=per["A5"]
gapsA5s=sorted(gapsA5,key=lambda x:-x[2])
print("\n== own top-5 gaps (A5) cross-poison:")
for s,e,l in gapsA5s[:5]:
    t=c2=m=0; ex=[]
    for i in range(s,e+1):
        cl=cls(i)
        if cl=="UNTOUCHED": t+=1
        elif cl.startswith("WRITTEN"): c2+=1
        else: m+=1; ex.append((i,cl))
    print(f"[{s}..{e}] len={l}: UNTOUCHED={t} WRITTEN={c2} MIXED={m}")
    for i,cl in ex[:8]: print(f"   {i}: {cl}")

# byte-exact check: are changed bytes identical across poisons? (should be — deterministic decode)
diffs=[i for i in range(65536) if not (A[i]==B[i]==C[i] or (A[i]==0xA5 and B[i]==0x5A and C[i]==0x00))]
print(f"\n== non-(const-or-poison) offsets total={len(diffs)}")
if diffs:
    for i in diffs[:30]: print(f"  {i}: {cls(i)}")
