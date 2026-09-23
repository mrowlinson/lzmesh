#!/usr/bin/env python3
"""search3.py — brute-force setup params for clean rep3 cells."""
import os, subprocess, itertools
HERE=os.path.dirname(os.path.abspath(__file__))
import gen3, parse3

def build2(Dt, setup_order, Ltest, base_len, Lsetup_list, sep_vals, pre_lit):
    """Lsetup_list: per-setup lengths. sep_vals: per-setup sep byte. pre_lit: bytes before test (0-2 bytes)."""
    buf=bytearray(gen3.base_bytes(base_len))
    for idx,Di in enumerate(setup_order):
        Ls=Lsetup_list[idx] if isinstance(Lsetup_list,list) else Lsetup_list
        pos=len(buf); src=pos-Di
        if src<0: return None
        for k in range(Ls):
            buf.append(buf[src+k])
        buf.append(sep_vals[idx] if isinstance(sep_vals,list) else sep_vals)
    buf.extend(pre_lit)
    pos=len(buf); src=pos-Dt
    if src<0: return None
    for k in range(Ltest):
        buf.append(buf[src+k])
    buf.extend(gen3.TAIL2)
    return bytes(buf)

def trial(Dt, order, Ltest, base_len, Ls, seps, pre):
    data=build2(Dt,order,Ltest,base_len,Ls,seps,pre)
    if data is None: return None
    tag=f"s{base_len}Ls{Ls if not isinstance(Ls,list) else '-'.join(map(str,Ls))}pre{len(pre)}D{Dt}L{Ltest}"
    # sanitize
    tag=tag.replace(',','-')
    res=gen3.enc_parse(data,tag=tag)
    if not res["ok"]: return {"tag":tag,"err":res["err"]}
    b=res["blocks"][0]
    if b["type"]!="COMP": return {"tag":tag,"raw":True}
    if b["toks"] is None: return {"tag":tag,"huff":True}
    # check setup dists = order? First len(order) dists should equal order (if all NEW)
    dists=b["dists"] or []
    toks=b["toks"]
    # recent before test: simulate replay up to test token (second-to-last? test is toks[-2] if last is term c0? Check.)
    # Assume last tok is term (c0-like, rep0 L2). Test is toks[-2].
    # Verify last is term: new=0 rep0 len0 (0x..)? Could be c0/d0? Let's just take test as toks[-2].
    # Compute recent before test by replaying all but last 2? Simpler: replay all and look at trace.
    # Use trace from replay (even if C17 over, trace has per-token d/sel).
    trace=b.get("trace") or []
    # trace len may be less if fail early? Our replay fails at last tok over, but trace includes all? In our code, on C17 over we return False with trace partial? Actually we return at over with trace built so far? No, we return False,recent,trace where trace includes up to previous? Let's see: we append trace per token, then check over and return. For last tok over, we return without appending? Actually we append then check? Code: append, then if filled==ds... elif over... So for over, trace includes last tok. Good.
    # Find test token index: len(toks)-2 (second last)
    if len(toks)<2: return {"tag":tag,"toks":toks,"dists":dists,"msg":"few toks"}
    ti=len(toks)-2
    ttok=toks[ti]
    lit,nd,rep,ls,lim=parse3.decode_token(ttok)
    kind="NEW" if nd==1 else f"REP{rep}"
    # dist for test: if NEW, need dists index. Count NEWs up to ti.
    new_idx=sum(1 for x in toks[:ti] if ((x>>5)&1)==1)
    # dists list order corresponds to NEW tokens in order
    testD=None
    if nd==1:
        if new_idx < len(dists):
            testD=dists[new_idx]
        else:
            testD="?"
    else:
        # rep: need recent before test. Compute by simulating recent updates for toks[:ti]
        recent=[1,1,1,1]
        di=0
        for x in toks[:ti]:
            l2,n2,r2,_,_=parse3.decode_token(x)
            if n2==1:
                d=dists[di]; di+=1; sel=4
            else:
                d=recent[r2]; sel=r2
            m=sel if sel<3 else 3
            for j in range(m,0,-1): recent[j]=recent[j-1]
            recent[0]=d
        testD=recent[rep]
        # also record recent before
    # setup dists: first len(order) dists? Check if dists[:4]==order
    setup_ok = (dists[:len(order)]==order)
    # recent before test
    recent_before=None
    try:
        recent=[1,1,1,1]; di=0
        for x in toks[:ti]:
            l2,n2,r2,_,_=parse3.decode_token(x)
            if n2==1:
                d=dists[di]; di+=1; sel=4
            else:
                d=recent[r2]; sel=r2
            m=sel if sel<3 else 3
            for j in range(m,0,-1): recent[j]=recent[j-1]
            recent[0]=d
        recent_before=list(recent)
    except: pass
    # slot of Dt in recent_before
    slot=None
    if recent_before and Dt in recent_before:
        slot=recent_before.index(Dt)
    return {"tag":tag,"toks":toks,"dists":dists,"setup_ok":setup_ok,"test_tok":f"{ttok:02x}","kind":kind,"testD":testD,"rb":recent_before,"slot":slot,"trace":trace,"enc":res["enc_len"],"inlen":len(data)}

if __name__=="__main__":
    import sys
    # quick search for D8L4 and D28L4 clean
    for Dt,order in [ (8,[8,20,24,32]), (28,[28,20,24,32]) ]:
        print(f"\n=== Dt={Dt} order={order} L=4 ===")
        for base in [100,120]:
            for Ls in [8,12]:
                for pre in [b"\x9a", b"\x9a\x9b", b""]:
                    r=trial(Dt,order,4,base,Ls,0x99,pre)
                    if r is None: continue
                    if "toks" not in r: print(f" base={base} Ls={Ls} prelen={len(pre)} {r}"); continue
                    print(f" base={base} Ls={Ls} prelen={len(pre)} toks={' '.join(f'{x:02x}' for x in r['toks'])} dists={r['dists']} setup_ok={r['setup_ok']} test={r['test_tok']} {r['kind']} D={r['testD']} rb={r['rb']} slot={r['slot']}")
