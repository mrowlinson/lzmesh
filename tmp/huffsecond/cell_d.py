#!/usr/bin/env python3
"""cell D: three HUFF A,B,A -> b3==tableA? splice non-first after large prefix."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_enc, run_dec, walk, parse_footer
from huffparse import parse_block_huff
HERE=os.path.dirname(os.path.abspath(__file__))
def gen_alpha(n, alpha, seed):
    r=random.Random(seed)
    base=[r.randrange(alpha) for _ in range(n)]
    for off in range(5000,n-500,5000):
        cp=min(2000,n-off)
        base[off:off+cp]=base[off-4000:off-4000+cp]
    return bytes(base)

# prefix stream P: alpha16-60k (X1,Y1,Z1) use X1+Y1
dataP=gen_alpha(60000,16,60016)
encP,_,_=run_enc(dataP)
cleanP,blksP,_=walk(encP)
print(f"P clean={cleanP} len={len(encP)} n={len(blksP)}")
for b in blksP: print(" ",b)
X1=encP[blksP[0]["pos"]:blksP[0]["pos"]+blksP[0]["len"]]
Y1=encP[blksP[1]["pos"]:blksP[1]["pos"]+blksP[1]["len"]]
print(f"prefix X1+Y1 ds={blksP[0]['decoded_size']+blksP[1]['decoded_size']}")

# A stream: alpha4-60k, use Y (second block, non-first)
dataA=gen_alpha(60000,4,60004)
encA,_,_=run_enc(dataA)
cleanA,blksA,_=walk(encA)
print(f"A clean={cleanA} len={len(encA)}")
for b in blksA: print(" ",b)
# blksA: [X_A, Y_A, END] (2 comp)
blkA=blksA[1]
bytesA=encA[blkA["pos"]:blkA["pos"]+blkA["len"]]
print(f"A block ds={blkA['decoded_size']} len={blkA['len']}")

# B stream: alpha8-100k? use second block (non-first, ds35972)
dataB=gen_alpha(100000,8,100008)
encB,_,_=run_enc(dataB)
cleanB,blksB,_=walk(encB)
print(f"B clean={cleanB} len={len(encB)}")
for b in blksB: print(" ",b)
blkB=blksB[1]
bytesB=encB[blkB["pos"]:blkB["pos"]+blkB["len"]]
print(f"B block ds={blkB['decoded_size']} len={blkB['len']}")

# parse A vs B tables diff
# need footer + parse: construct temp single-block+FF? No, parse needs full stream for trailing (footer+). Use original streams.
fA=parse_footer(encA, blkA)
okA,errA,detA=parse_block_huff(encA, blkA, fA)
fB=parse_footer(encB, blkB)
okB,errB,detB=parse_block_huff(encB, blkB, fB)
print(f"A parse ok={okA} B parse ok={okB}")
for si,name in enumerate(["literals","tokens","lengths","distances"]):
    sA=detA["subs"][si]; sB=detB["subs"][si]
    if sA.get("skipped") or sB.get("skipped"):
        print(f" {name} skipped A_mode={fA['modes'][si]} B_mode={fB['modes'][si]}"); continue
    same=(sA["lengths"]==sB["lengths"])
    setA=set(sA["syms"]); setB=set(sB["syms"])
    onlyA=setA-setB
    undef_in_B=[s for s in onlyA if sB["lengths"][s]==0] if onlyA else []
    print(f" {name} same_table={same} gbA=0x{sA['group_bitmap']:08x} gbB=0x{sB['group_bitmap']:08x} distinctA={len(setA)} distinctB={len(setB)} onlyA={len(onlyA)} undef_in_B={len(undef_in_B)} ex={sorted(list(onlyA))[:10]}")

# splice: X1+Y1+A+B+A+FF
spliced=X1+Y1+bytesA+bytesB+bytesA+b"\xff"
cleanS,blksS,errS=walk(spliced)
print(f"spliced clean={cleanS} err={errS} len={len(spliced)} nblocks={len(blksS)}")
for b in blksS: print(" ",b)
exp_len=sum(b["decoded_size"] for b in blksS if b["tag"]==1)
print(f"exp_len sum ds={exp_len}")
# parse each spliced block to confirm tables (should match originals for A/B)
for idx,b in enumerate(blksS):
    if b["tag"]!=1: continue
    f=parse_footer(spliced,b)
    ok,err,det=parse_block_huff(spliced,b,f)
    print(f" spliced b{idx} pos={b['pos']} ds={b['decoded_size']} parse_ok={ok} err={err} modes={f['modes']}")
    if ok and det:
        # show tokens gb to identify A/B
        t=det["subs"][1]
        print(f"  tokens gb=0x{t['group_bitmap']:08x} distinct={len(set(t['syms']))}")
open(os.path.join(HERE,"D_spliced.lzm"),"wb").write(spliced)
# decode
okd,nd,outd,sod,sed=run_dec(spliced)
print(f"D decode {sod} {sed} ok={okd} n={nd} exp={exp_len} match_len={nd==exp_len if okd else False}")
if outd: open(os.path.join(HERE,"D_spliced.out"),"wb").write(outd)
# also decode prefix alone for ref (X1+Y1+FF) -> should be 47039
pref=X1+Y1+b"\xff"
okp,np,outp,sop,sep=run_dec(pref)
print(f"prefix alone decode {sop} ok={okp} n={np}")
