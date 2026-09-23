#!/usr/bin/env python3
"""Analyze perfmust.tsv -> tables + MUST verdicts (stdout)."""
import csv, statistics as st

rows = list(csv.DictReader(open("perfmust.tsv"), delimiter="\t"))
for r in rows:
    for k in ("seed","size","level","innerA","innerP","a_encB","a_enc_med","a_enc_min",
              "a_dec_med","a_dec_min","p_encB","p_enc_med","p_enc_min",
              "p_dec_med","p_dec_min","parity","xAP","xPA","a_nd","p_nd"):
        r[k] = int(r[k])

def mbps(n, ns):
    return (n / (ns / 1e9)) / 1e6 if ns and ns > 0 and n else 0.0

def sel(size=None, fam=None, level=None):
    return [r for r in rows if (size is None or r["size"]==size)
            and (fam is None or r["fam"]==fam)
            and (level is None or r["level"]==level)]

LVS=(0,1,5,9); SIZES=(1024,16384,65536,262144); FAMS=("text","random","zeros","runs","mixed","edge")

print("cells=%d" % len(rows))
print("apple OK=%d port OK=%d" % (sum(1 for r in rows if r["a_st"]=="OK"),
      sum(1 for r in rows if r["p_st"]=="OK")))
print("apple status:", {s: sum(1 for r in rows if r["a_st"]==s) for s in set(r["a_st"] for r in rows)})
print("port status:", {s: sum(1 for r in rows if r["p_st"]==s) for s in set(r["p_st"] for r in rows)})
print("enc parity=%d/288 xAP=%d/288 xPA=%d/288" % (sum(r["parity"] for r in rows),
      sum(r["xAP"] for r in rows), sum(r["xPA"] for r in rows)))
print("nondet apple=%d port=%d" % (sum(r["a_nd"] for r in rows), sum(r["p_nd"] for r in rows)))

def cell_mbps_med(size, fam, lv, side, op):
    cs = [r for r in sel(size,fam,lv) if r[side+"_st"]=="OK"]
    return st.median([mbps(r["size"], r["%s_%s_med"%(side,op)]) for r in cs]) if cs else None

print("\n== ENC text A/P/ratio (ratio=A_time/P_time, >1 port faster) ==")
for s in SIZES:
    out=[str(s)]
    for lv in LVS:
        a=cell_mbps_med(s,"text",lv,"a","enc"); p=cell_mbps_med(s,"text",lv,"p","enc")
        out.append("-" if a is None or p is None else "%.0f/%.0f/%.0f"%(a,p,(a and p) and (p/a) or 0))
    print(" | ".join(out))

print("\n== DEC text A/P/ratio (own bytes) ==")
for s in SIZES:
    out=[str(s)]
    for lv in LVS:
        a=cell_mbps_med(s,"text",lv,"a","dec"); p=cell_mbps_med(s,"text",lv,"p","dec")
        out.append("-" if a is None or p is None else "%.0f/%.0f/%.0f"%(a,p,(p/a) if a else 0))
    print(" | ".join(out))

print("\n== ENC @262144 by fam: A/P per level ==")
for f in FAMS:
    out=[f]
    for lv in LVS:
        a=cell_mbps_med(262144,f,lv,"a","enc"); p=cell_mbps_med(262144,f,lv,"p","enc")
        out.append("-" if a is None or p is None else "%.0f/%.0f"%(a,p))
    print(" | ".join(out))

print("\n== DEC @262144 by fam: A/P per level ==")
for f in FAMS:
    out=[f]
    for lv in LVS:
        a=cell_mbps_med(262144,f,lv,"a","dec"); p=cell_mbps_med(262144,f,lv,"p","dec")
        out.append("-" if a is None or p is None else "%.0f/%.0f"%(a,p))
    print(" | ".join(out))

print("\n== enc/dec time ratio @262144 (enc_med/dec_med; <1 enc faster) ==")
for f in FAMS:
    out=[f]
    for lv in LVS:
        cs=[r for r in sel(262144,f,lv) if r["a_st"]=="OK"]
        va=st.median([r["a_enc_med"]/r["a_dec_med"] for r in cs if r["a_dec_med"]>0]) if cs else None
        cs=[r for r in sel(262144,f,lv) if r["p_st"]=="OK"]
        vp=st.median([r["p_enc_med"]/r["p_dec_med"] for r in cs if r["p_dec_med"]>0]) if cs else None
        out.append("%.2f/%.2f"%(va,vp) if va is not None and vp is not None else "-")
    print(" | ".join(out))

# A1: E09>E05 bytes on Apple OK pairs (grouped seed,size,fam)
print("\n== A1 no-inv (apple L9 vs L5 bytes) ==")
inv=eq=norm=0; maxinv=0
for s in SIZES:
    for f in FAMS:
        for seed in (0,38,76):
            c5=[r for r in rows if r["size"]==s and r["fam"]==f and r["seed"]==seed and r["level"]==5 and r["a_st"]=="OK"]
            c9=[r for r in rows if r["size"]==s and r["fam"]==f and r["seed"]==seed and r["level"]==9 and r["a_st"]=="OK"]
            if c5 and c9:
                b5,b9=c5[0]["a_encB"],c9[0]["a_encB"]
                if b9>b5: inv+=1; maxinv=max(maxinv,b9-b5)
                elif b9==b5: eq+=1
                else: norm+=1
print("pairs=%d inv=%d eq=%d norm=%d maxinv=%d (MUST-NOT: never fail)"%(inv+eq+norm,inv,eq,norm,maxinv))

# A5-style: port/apple MB/s ratio; warn band <0.5 (port slower)
print("\n== A5 ratio (port MB/s / apple MB/s), warn <0.5 ==")
n_warn=n_cells=0; worst=None
for r in rows:
    if r["a_st"]!="OK" or r["p_st"]!="OK": continue
    for op in ("enc","dec"):
        am,pm=r["a_%s_med"%op],r["p_%s_med"%op]
        if am<=0 or pm<=0: continue
        ratio=am/pm  # = port MB/s / apple MB/s
        n_cells+=1
        if worst is None or ratio<worst[0]:
            worst=(ratio,"s%u-n%u-%s-L%u"%(r["seed"],r["size"],r["fam"],r["level"]),op)
        if ratio<0.5: n_warn+=1
print("cells=%d below_0.5x=%d worst=%s"%(n_cells,n_warn,worst))

# port SLOWER cells (ratio<1) detail
print("\n== cells where port SLOWER than apple (ratio<1) ==")
for r in rows:
    if r["a_st"]!="OK" or r["p_st"]!="OK": continue
    for op in ("enc","dec"):
        am,pm=r["a_%s_med"%op],r["p_%s_med"%op]
        if am>0 and pm>0 and am/pm<1.0:
            print("s%u-n%u-%s-L%u %s A=%sMB/s P=%sMB/s r=%.3f pB=%d aB=%d p_st=%s"%(
                r["seed"],r["size"],r["fam"],r["level"],op,
                round(mbps(r["size"],am)),round(mbps(r["size"],pm)),am/pm,
                r["p_encB"],r["a_encB"],r["p_st"]))

# parity detail by fam
print("\n== enc parity by fam ==")
for f in FAMS:
    cs=sel(fam=f); print(f, "%d/%d"%(sum(r["parity"] for r in cs),len(cs)))
print("== xPA (port dec apple bytes) by fam ==")
for f in FAMS:
    cs=sel(fam=f); print(f, "%d/%d"%(sum(r["xPA"] for r in cs),len(cs)))
print("== port non-OK cells ==")
for r in rows:
    if r["p_st"]!="OK":
        print("s%u-n%u-%s-L%u %s pB=%d"% (r["seed"],r["size"],r["fam"],r["level"],r["p_st"],r["p_encB"]))
print("== apple non-OK cells ==")
for r in rows:
    if r["a_st"]!="OK":
        print("s%u-n%u-%s-L%u %s"% (r["seed"],r["size"],r["fam"],r["level"],r["a_st"]))
# A2-style: apple identical streams (hash) decode identically (min-time skew<=25%)
print("\n== A2 level-blind approx (apple identical-hash sets, floors size>=1024 t>=20us) ==")
checked=failed=below=0; worst=None
for s in SIZES:
    for f in FAMS:
        for seed in (0,38,76):
            cs=[r for r in rows if r["size"]==s and r["fam"]==f and r["seed"]==seed and r["a_st"]=="OK"]
            byh={}
            for r in cs: byh.setdefault((r["a_encB"],r["a_hash"]),[]).append(r)
            for h,grp in byh.items():
                if len(grp)<2: continue
                if s<1024: below+=1; continue
                ts=[r["a_dec_min"] for r in grp]
                lo,hi=min(ts),max(ts)
                if lo<20000: below+=1; continue
                checked+=1; skew=(hi-lo)/lo
                if worst is None or skew>worst[0]: worst=(skew,s,f,seed,sorted(r["level"] for r in grp))
                if skew>0.25: failed+=1
                if skew>0.25: print("SKEW",s,f,seed,[r["level"] for r in grp],ts)
print("sets=%d failed=%d below_floor=%d worst=%s"%(checked,failed,below,worst))
# apple identical-output census L5 vs L9
eq=sum(1 for s in SIZES for f in FAMS for seed in (0,38,76)
       for c5 in [r for r in rows if r["size"]==s and r["fam"]==f and r["seed"]==seed and r["level"]==5]
       for c9 in [r for r in rows if r["size"]==s and r["fam"]==f and r["seed"]==seed and r["level"]==9]
       if (c5["a_encB"],c5["a_hash"])==(c9["a_encB"],c9["a_hash"]))
print("apple L9==L5 identical streams: %d/72 groups"%eq)

# port level-blindness: same input all levels identical bytes?
print("\n== port level-blind enc (same input, L0==L1==L5==L9 bytes?) ==")
same=tot=0
for s in SIZES:
    for f in FAMS:
        for seed in (0,38,76):
            cs=[r for r in rows if r["size"]==s and r["fam"]==f and r["seed"]==seed]
            if len(cs)==4 and all(c["p_st"]=="OK" for c in cs):
                tot+=1
                if len(set(c["p_encB"] for c in cs))==1: same+=1
print("identical=%d/%d groups"%(same,tot))
