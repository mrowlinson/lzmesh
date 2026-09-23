#!/usr/bin/env python3
"""budget-fit analysis over sweepA64.txt (own measurement file)."""
import re
rows={}
cur=None
for line in open("sweepA64.txt"):
    m=re.match(r"===== (0x\w+) corp/(\S+) =====",line)
    if m: cur=(m.group(1),m.group(2)); rows[cur]=[]; continue
    m=re.match(r"block\[(\d+)\] COMP pos=(\d+) ds=(\d+) blen=(\d+) boff=(\d+) foff=(\d+) flags=(\S+) tok=(\d+) lenc=(\d+) lit=(\d+) dist=(\d+)",line)
    if m and cur:
        g=m.groups(); rows[cur].append((int(g[0]),int(g[1]),int(g[2]),int(g[3]),int(g[4]),int(g[5]),g[6],int(g[7]),int(g[8]),int(g[9]),int(g[10])))
B=[16384,32768,62448]
print("== spend = tok+lenc+lit+5*dist vs hypothesized budget ==")
for key in sorted(rows):
    sel,f=key
    blks=rows[key]
    print(f"--- {sel} {f} nblocks={len(blks)}")
    for i,(bi,pos,ds,blen,boff,foff,flags,tok,lenc,lit,dist) in enumerate(blks):
        spend=tok+lenc+lit+5*dist
        b = B[i] if i<3 else B[2]
        last = (i==len(blks)-1)
        tag = "LAST" if last else ""
        # residual vs budget (non-last blocks should fill budget)
        print(f"  b{i}: ds={ds} tok={tok} lenc={lenc} lit={lit} dist={dist} spend={spend} budget={b} resid={spend-b} ds-b={ds-b} {tag}")
