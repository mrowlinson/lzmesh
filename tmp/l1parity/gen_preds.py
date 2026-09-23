# gen_preds.py — simulate skip visits, emit PREDICTIONS deck. No Apple codec. Own math only.
import csv

def visits_no_take(anchor, start, end, limit=2000):
    v=set(); pos=start; a=anchor
    while pos<=limit:
        v.add(pos)
        if pos>=end and pos>600: break
        step=1+((pos-a)>>8)
        pos+=step
        if pos>limit: break
    return v

def visits_with_early(early_pos, early_len, end=600):
    # anchor=1 until early take, then anchor=early_pos+early_len
    v=set(); pos=1; a=1; took=False
    while pos<=700:
        v.add(pos)
        if (not took) and pos==early_pos:
            # take len early_len
            a=early_pos+early_len; pos=a; took=True; continue
        step=1+((pos-a)>>8)
        pos+=step
    return v

# baseline anchor=1
Vb=visits_no_take(1,1,600,limit=2000)
# anchor=120 (early 100 len20)
Ve120=visits_with_early(100,20)
# anchor=121 (early 100 len21)
Ve121=visits_with_early(100,21)

def fmt_vis(P, V):
    return "VIS" if P in V else "UNV"

rows=[]
# (a) P sweep 255..520
for P in range(255,521):
    vis = P in Vb
    pred = "HIT" if vis else "MISS"
    rat = "odd-vis" if vis and P>=257 else ("step1-vis" if vis else ("even-unvis" if P<513 else "step3-gap"))
    rows.append(("A-P%d"%P, P, 6, 28, 1600, "A1", fmt_vis(P,Vb), pred, rat))

# (b) anchor-shift
# B1 P500 early120 -> HIT flip
for bid,P,early,anchor,Vexp in [
    ("B1",500,20,120,Ve120),
    ("B2",501,20,120,Ve120),
    ("B3",499,20,120,Ve120),
    ("B4",502,20,120,Ve120),
    ("B5",500,21,121,Ve121),
    ("B6",501,21,121,Ve121),
]:
    vis=P in Vexp
    pred="HIT" if vis else "MISS"
    base="HIT" if P in Vb else "MISS"
    flip="FLIP" if pred!=base else "NOFLIP"
    rows.append((bid,P,6,28,1600,"E100+%d=A%d"%(early,anchor),fmt_vis(P,Vexp),pred,"anch%d %s base%s"%(anchor,flip,base)))

# (c) L sweep
for cid,P,L in [("C1",501,6),("C2",501,7),("C3",501,8),("C4",501,9),("C5",500,6),("C6",500,7),("C7",500,8),("C8",500,9)]:
    if P in Vb:
        pred="HIT"; rat="vis-direct"
    else:
        if L==6: pred="MISS"; rat="unvis-L6-noBackext"
        else: pred="HIT"; rat="unvis-L%d-via501+bx"%(L)
    rows.append((cid,P,L,28,1600,"A1",fmt_vis(P,Vb),pred,rat))

# (d) d sweep P501 L6
for did,d in [("D1",8),("D2",16),("D3",28),("D4",64),("D5",128),("D6",256),("D7",300),("D8",400)]:
    P=501
    pred="HIT"; rat="vis-dInd"
    rows.append((did,P,6,d,1600,"A1",fmt_vis(P,Vb),pred,rat))

with open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/PREDICTIONS.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["id","P","L","d","n","anchor","visit","pred","rationale"])
    w.writerows(rows)

# also md deck
with open("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/l1parity/PREDICTIONS.md","w") as f:
    f.write("# PREDICTIONS deck — committed BEFORE probes\n")
    f.write("Formula: step=1+(pos-anchor)>>8, anchor init 1, anchor=matchend. No takes before test => anchor=1.\n")
    f.write("Visits anchor1: 1..257 step1 all; 257..511 step2 odd-only; 513 step3 -> 513,516,519,522...\n")
    f.write("L6 rule: HIT iff P visited (guards force neighbor 6B mismatch). L7+ at unvis P: HIT via P+1+backext1.\n")
    f.write("Anchor120 (E100+20): 120..376 step1, 376+ step2 even-only => parity FLIP vs baseline.\n")
    f.write("Anchor121 (E100+21): 121..377 step1, 377+ step2 odd-only => NOFLIP.\n")
    f.write("Oracle: HIT iff L1(TEST)<L0(TEST) AND L1(TEST)<L1(CTRL). MISS iff L1==L0 AND L1(TEST)~=L1(CTRL). Decode MOK all.\n")
    f.write("Cells: %d (A266+B6+C8+D8). n=1600 all. d=28 default. V=ABCDEF, guards S-1=00/P-1=FF, S+L=00/P+L=FF.\n\n"%len(rows))
    f.write("|id|P|L|d|n|anchor|visit|pred|rationale|\n|---|---|---|---|---|---|---|---|---|\n")
    for r in rows:
        f.write("|%s|%d|%d|%d|%d|%s|%s|%s|%s|\n"%r)
    # visit lists for audit
    f.write("\n## Visits anchor1 250..530\n")
    f.write(",".join(str(p) for p in sorted(Vb) if 250<=p<=530)+"\n")
    f.write("\n## Visits anchor120 370..530\n")
    f.write(",".join(str(p) for p in sorted(Ve120) if 370<=p<=530)+"\n")
    f.write("\n## Visits anchor121 370..530\n")
    f.write(",".join(str(p) for p in sorted(Ve121) if 370<=p<=530)+"\n")
print("cells",len(rows))
