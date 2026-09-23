# GAP07B9 scratch finder-state predictor. Own code, disposable tooling. NOT Stage-6 port.
# Model FINDER-SCRATCH-1 (documented guesses, see PREDICTOR-SPEC below):
#  H1 three single-slot last-wins tables keyed by 6B/4B/3B FNV-hash & mask (hash fn PLACEHOLDER).
#  H2 hash_bits=min(clamp, floor(log2(total+1))+5), clamp 18 @L5 (S5.7d). No min clamp.
#  H3 insert-at-visited: insert pos p only when parser visits p; interior of taken match skipped.
#  H4 skip-parity SP1: after take of odd length, skip insert at end pos too (insert at end+1).
#       Even take: next visited+inserted = end. Odd take: next visited = end (literal/match check
#       still runs) but insert of end skipped; inserts resume end+1. (Hypothesis; S-cells test it.)
#  H5 new-dist valid iff L>=9 (S3.9c); rep valid iff L>=2 (S5.7c-L1 shape); rep checked first.
#  H6 lazy: take immediately if rep, backext(<=7), or len>39 (S5.8 1-3); else if p+1 rep0/hash
#       beats curlen+margin take literal, margin=4 (S5.8 4-8 simplified); p+2 rep0 margin 8.
#  H7 budget S5.4a-d verbatim; spend lit+lenbytes+1 (+5 newdist); stop litpos+rembudget;
#       caps 0x4000; terminator len2-rep0 (S5.3a).
#  H8 COMPRAW heuristic: COMP iff matchbytes/raw>0.15 and raw>=22 else RAW (no Huffman estimator).
import math, json
from cells import cells

def hash_bits(total, clamp=18):
    return min(clamp, math.floor(math.log2(total+1))+5)

def fnv(b):
    h=0x811C9DC5
    for x in b: h=((h^x)*0x01000193)&0xFFFFFFFFFFFFFFFF
    return h

def matchlen(a,p,q,cap):
    # fast exact: first-byte check then exponential + binary search, memcmp in C
    n=len(a)
    if cap<=0 or p>=n or q>=n or a[p]!=a[q]: return 0
    if cap>n-p: cap=n-p
    k=1
    # q<p<n and k<=cap<=n-p => both slices full length; exact
    while k<cap and a[p:p+k]==a[q:q+k]: k*=2
    lo,hi=k//2,min(k,cap)
    while lo<hi:
        mid=(lo+hi+1)//2
        if a[p:p+mid]==a[q:q+mid]: lo=mid
        else: hi=mid-1
    return lo

def predict_cell(cid, data, hb_clamp=18):
    n=len(data)
    if n==0: return {"blocks":[],"takes":[]}
    hb=hash_bits(n,hb_clamp); mask=(1<<hb)-1 if hb<63 else None
    t6,t4,t3={},{},{}   # hash->pos
    recent=[1,1,1,1]
    lits=bytearray(); lits.append(data[0])
    toks=[]  # (litrun,mlen,dist,new,rep)
    pend_lit=0
    p=1
    visited_inserts=[]
    def insert(pos):
        if pos+6<=n: t6[fnv(data[pos:pos+6])&mask]=pos
        if pos+4<=n: t4[fnv(data[pos:pos+4])&mask]=pos
        if pos+3<=n: t3[fnv(data[pos:pos+3])&mask]=pos
    insert(0)
    skip_insert_next=False
    # parse whole input as one logical stream; budget split later
    ev=[]
    while p<n:
        # rep candidates (rep0..3, need L>=2)
        best=None  # (is_rep, repidx, dist, length)
        for ri in range(4):
            d=recent[ri]
            if d<=0 or d>p: continue
            L=matchlen(data,p,p-d,n-p)
            if L>=2 and (best is None or L>best[3]):
                best=(True,ri,d,L)
        # hash candidates
        cands=[]
        for L,tbl in ((6,t6),(4,t4),(3,t3)):
            if p+L>n: continue
            q=tbl.get(fnv(data[p:p+L])&mask,None)
            if q is not None and q<p:
                d=p-q
                if d in recent: continue  # rep covers
                L2=matchlen(data,p,q,n-p)
                if L2>=9: cands.append((False,-1,d,L2))
        if cands:
            cands.sort(key=lambda x:-x[3])
            if best is None or (not best[0] and cands[0][3]>best[3]) or (best[0] and False):
                pass
            # prefer rep per H5/H6-step1 unless new much longer? S5.8.1: rep take as-is.
            # if rep exists take rep; else new.
            if best is None or not best[0]:
                best=cands[0]
        # lazy / take decision
        take=None
        if best is None:
            lits.append(data[p]); pend_lit+=1
            if not skip_insert_next: insert(p)
            else: skip_insert_next=False
            p+=1; continue
        is_rep,ri,d,L=best
        if is_rep:
            take=best
        else:
            # backext
            bext=0
            while bext<7 and bext<pend_lit and p-1-bext>=0 and p-d-1-bext>=0 and data[p-1-bext]==data[p-d-1-bext]:
                bext+=1
            if bext>0:
                take=(False,-1,d+bext,L+bext)  # approx: extended
                pend_lit-=bext
            elif L>39:
                take=best
            else:
                # lazy look at p+1
                margin=4
                # rep0 at p+1
                d0=recent[0]
                L01=matchlen(data,p+1,p+1-d0,n-(p+1)) if p+1<n and d0<=p+1 else 0
                beat=False
                if L01>=max(2,L+margin): beat=True
                else:
                    # hashed at p+1 (single probe of 6B table)
                    if p+1+6<=n:
                        q=t6.get(fnv(data[p+1:p+7])&mask,None)
                        if q is not None and q<p+1:
                            Lh=matchlen(data,p+1,q,n-(p+1))
                            if Lh>=9 and Lh>=L+margin: beat=True
                    # rep0 at p+2 margin 8
                    if not beat and p+2<n and d0<=p+2:
                        L02=matchlen(data,p+2,p+2-d0,n-(p+2))
                        if L02>=L+8: beat=True
                if beat:
                    lits.append(data[p]); pend_lit+=1
                    if not skip_insert_next: insert(p)
                    else: skip_insert_next=False
                    p+=1; continue
                take=best
        # emit take
        is_rep,ri,d,L=take
        new = 0 if is_rep else 1
        # clamp L to remaining
        L=min(L,n-p)
        # update recents (move-to-front, S3.12a)
        sel=4 if new else ri
        dd=d
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=dd
        toks.append({"p":p,"litrun":pend_lit,"mlen":L,"dist":dd,"new":new,"rep":ri if not new else -1})
        ev.append((p,L,dd,new))
        pend_lit=0
        # advance: interior skipped (H3); parity (H4)
        if L%2==1: skip_insert_next=True
        p+=L
    # budget split (H7): continuous spend; literals spend 1 each (else random
    # inputs never split, contradicting S5.4e steady-53K); tokens spend
    # lit+lenbytes+1(+5 new). Block closes when spent>=budget or caps hit;
    # trailing lits + terminator (S5.3a len2-rep0) close last block.
    def lenbytes_for(litrun, mlen, new):
        c=0
        if litrun>2:
            v=litrun-3; c+=1+(4 if v>=255 else 0)
        lim=31 if new else 7
        mc=mlen-2
        if mc>lim:
            v=mc-lim; c+=1+(4 if v>=255 else 0)
        return c
    # event stream: ("lit",pos) / ("tok",idx) in raw order. Rebuild: token i at
    # raw off oi covers litrun lits then mlen match bytes.
    offs=[1]
    for t in toks: offs.append(offs[-1]+t["litrun"]+t["mlen"])
    trail=n-offs[-1]  # trailing literals after last token
    budgets=[0x4000]; 
    while budgets[-1]<0xf3f0: budgets.append(min(0xf3f0,budgets[-1]*2))
    blocks=[]; bi=0; spent=0; braw=0; bmb=0; btok=0; blb=0
    cur_tok=0; cur_lb=0
    first_raw_extra=[1]  # byte 0 joins first block; H8 size gate sees it
    def close_block():
        nonlocal bi,spent,braw,bmb,btok,blb,cur_tok,cur_lb
        eff=braw+(first_raw_extra[0] if bi==0 else 0)
        # terminator spend approx: 1 token + lenbytes of remaining lits ignored
        comp=(bmb/max(1,eff)>0.15 and eff>=22)
        blocks.append({"raw":braw,"compraw":"COMP" if comp else "RAW",
                       "ntok":btok,"matchbytes":bmb})
        bi+=1; spent=0; braw=0; bmb=0; btok=0; blb=0; cur_tok=0; cur_lb=0
    pos=1
    for t in toks:
        for _ in range(t["litrun"]):
            spent+=1; braw+=1; pos+=1
            if spent>=budgets[min(bi,len(budgets)-1)]: close_block()
        lb=lenbytes_for(t["litrun"],t["mlen"],t["new"])
        spent+=lb+1+(5 if t["new"] else 0); braw+=t["mlen"]; bmb+=t["mlen"]
        btok+=1; blb+=lb; cur_tok+=1; cur_lb+=lb; pos+=t["mlen"]
        if cur_tok>=0x4000 or cur_lb>=0x4000 or spent>=budgets[min(bi,len(budgets)-1)]:
            close_block()
    for _ in range(trail):
        spent+=1; braw+=1; pos+=1
        if spent>=budgets[min(bi,len(budgets)-1)]: close_block()
    # finalize unclosed tail
    if braw>0 or not blocks:
        eff=braw+(1 if not blocks else 0)
        comp=(bmb/max(1,eff)>0.15 and eff>=22)
        blocks.append({"raw":braw,"compraw":"COMP" if comp else "RAW",
                       "ntok":btok,"matchbytes":bmb})
    # initial literal byte belongs to first block
    blocks[0]["raw"]+=1
    # terminator token per block (S5.3a): +1 ntok each (not in toks list)
    for b in blocks: b["ntok"]=b["ntok"]+1
    return {"hash_bits":hb,"blocks":blocks,"takes":toks,"matchbytes":sum(t["mlen"] for t in toks)+2*len(blocks),"ntok":len(toks)}

if __name__=="__main__":
    C=cells()
    for k in sorted(C):
        r=predict_cell(k,C[k]["data"])
        bl=",".join(f'{b["raw"]}{b["compraw"][0]}' for b in r["blocks"])
        print(k, f'hb={r["hash_bits"]}', f'ntok={r["ntok"]}', f'mb={r["matchbytes"]}', f'blocks=[{bl}]',
              f'takes={[(t["p"],t["mlen"],t["dist"],t["new"]) for t in r["takes"][:6]]}')
