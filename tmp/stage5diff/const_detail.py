C265_START=0x5b160; C265_END=0xd1a21
C270_START=0x25d300310; C270_END=0x25d377141
A265="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib"
A270="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
b265=open(A265,'rb').read()
b270=open(A270,'rb').read()
def load(p):
    rows=[]
    for line in open(p):
        a=line.split()
        if len(a)<3: continue
        rows.append((int(a[0],16),a[1],a[2]))
    rows.sort()
    return rows
r265=load('/Users/mrowlinson/Projects/LZMESH/tmp/re/stage5diff/data-syms-265.txt')
r270=load('/Users/mrowlinson/Projects/LZMESH/tmp/re/stage5diff/data-syms-270.txt')
c265=[r for r in r265 if C265_START<=r[0]<C265_END]
c270=[r for r in r270 if C270_START<=r[0]<C270_END]
def with_sizes(rows, sec_end):
    out=[]
    for i,(a,t,n) in enumerate(rows):
        nxt=rows[i+1][0] if i+1<len(rows) else sec_end
        out.append((a,t,n,nxt-a))
    return out
w265=with_sizes(c265,C265_END)
w270=with_sizes(c270,C270_END)
def norm(n):
    return n.lstrip('_').replace('Pal','Msh').replace('pal_','msh_')
from collections import defaultdict
d265=defaultdict(list)
for a,t,n,sz in w265:
    d265[norm(n)].append((a,n,sz))
d270=defaultdict(list)
for a,t,n,sz in w270:
    d270[norm(n)].append((a,n,sz))
# for each norm, sort by addr (already) and pair by index
total_diff=0
print(f"{'norm':60s} {'265_sizes':20s} {'270_sizes':20s} diff")
for k in sorted(set(d265)|set(d270)):
    l1=d265.get(k,[])
    l2=d270.get(k,[])
    s1=[sz for _,_,sz in l1]
    s2=[sz for _,_,sz in l2]
    if len(l1)!=len(l2):
        print(f"{k:60s} {str(s1):20s} {str(s2):20s} COUNT-DIFF new={sum(s2)-sum(s1) if len(l1)==0 else '?'}")
        if len(l1)==0:
            total_diff+=sum(s2)
        elif len(l2)==0:
            total_diff-=sum(s1)
        else:
            # same norm different count (shouldn't happen except Rav? Actually Rav only in 270, so len1==0. FSE same count 2 each, so not here.)
            # For safety, compare sums
            total_diff+=sum(s2)-sum(s1)
    else:
        # same count, compare each
        diffs=[b-a for (_,_,a),(_,_,b) in zip(l1,l2)]
        sd=sum(diffs)
        if sd!=0 or any(a!=b for a,b in zip(s1,s2)):
            print(f"{k:60s} {str(s1):20s} {str(s2):20s} diff={sd} per={diffs}")
            total_diff+=sd
        # else same, skip
print(f"total __const upper-bound delta (filtered) = {total_diff}")
print(f"check: sum270-sum265 = {sum(sz for _,_,_,sz in w270)-sum(sz for _,_,_,sz in w265)}")
# head gaps
print(f"head265={c265[0][0]-C265_START} head270={c270[0][0]-C270_START} head_delta={(c270[0][0]-C270_START)-(c265[0][0]-C265_START)}")
print(f"section delta=1392, attributed+head should equal that: {total_diff}+{(c270[0][0]-C270_START)-(c265[0][0]-C265_START)}={total_diff+((c270[0][0]-C270_START)-(c265[0][0]-C265_START))}")
# now byte compare for commons with same count
def fo265(vm): return vm  # __TEXT
def fo270(vm): return vm-C270_START+398096- (C270_START-0x25d300310) # C270_START==0x25d300310, so vm-0x25d300310+398096
# Actually C270_START is section start, off 398096
def fo270c(vm): return vm-0x25d300310+398096
print("== byte diffs for same-count norms ==")
for k in sorted(set(d265)&set(d270)):
    l1=d265[k]; l2=d270[k]
    if len(l1)!=len(l2): continue
    for idx,((a1,n1,sz1),(a2,n2,sz2)) in enumerate(zip(l1,l2)):
        f1=fo265(a1); f2=fo270c(a2)
        ln=min(sz1,sz2)
        if ln>200000: continue
        b1=b265[f1:f1+ln]; b2=b270[f2:f2+ln]
        if b1!=b2:
            # find first diff
            for i,(x,y) in enumerate(zip(b1,b2)):
                if x!=y:
                    print(f"DIFF {k}#{idx} sizes {sz1}/{sz2} first+{i} 265={x:02x} 270={y:02x}")
                    break
        else:
            if sz1!=sz2:
                print(f"SAME-PREFIX-DIFF-SIZE {k}#{idx} {sz1}/{sz2}")
