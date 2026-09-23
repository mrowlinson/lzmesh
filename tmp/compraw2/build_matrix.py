"""build MATRIX.tsv + stats from all logs/*.log (compraw2_enc runs)."""
import os, glob, re, hashlib, struct, sys
sys.path.insert(0,"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2")
from c2lib import parse_stream, ROOT
L=os.path.join(ROOT,"logs")
rows=[]
n_match_fail=n_walk_fail=n_zero=0
for log in sorted(glob.glob(os.path.join(L,"*.log"))):
    base=os.path.basename(log)[:-4]
    # skip meta logs without .bin/.lz pair
    binp=os.path.join(L,base+".bin"); lzp=os.path.join(L,base+".lz")
    if not (os.path.exists(binp) and os.path.exists(lzp)): continue
    txt=open(log).read()
    enc=open(lzp,"rb").read()
    info=parse_stream(enc)
    m=re.search(r"match=(\d)",txt); match=int(m.group(1)) if m else -1
    m2=re.search(r"algo=(0x[0-9a-fA-F]+)",txt); algo=m2.group(1) if m2 else "?"
    if match!=1: n_match_fail+=1
    if not info["exact"]: n_walk_fail+=1
    if info["elen"]==0: n_zero+=1
    # block-type bytes: head16 + walk tags
    rows.append((base, algo, info["elen"], info["verdict"], info["tags"], info["foot"], info["head"], hashlib.sha256(enc).hexdigest()[:16], match, "exact" if info["exact"] else "NONEXACT"))
out=os.path.join(ROOT,"MATRIX.tsv")
with open(out,"w") as f:
    f.write("name\talgo\tenc\tverdict\ttags\tfooter\tblock_head16\tsha16\tmatch\twalk\n")
    for r in rows: f.write("\t".join(map(str,r))+"\n")
print(f"cells={len(rows)} match_fail={n_match_fail} walk_fail={n_walk_fail} encode_zero={n_zero}")
# verdict counts
from collections import Counter
print(Counter(r[3] for r in rows))
# list RAW cells (name, enc)
print("--- RAW cells ---")
for r in rows:
    if r[3]=="R": print(f"{r[0]} {r[1]} enc={r[2]} sha={r[7]}")
