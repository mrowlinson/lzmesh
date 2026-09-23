#!/usr/bin/env python3
"""run_levels.py — (c) level sweep E01/E05/E09 on best depth+pattern candidates"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import gen3, parse3
from search3 import build2

RECIPES={
 8:  ([8,32,24,20], [8,12,12,12], b""),
 20: ([20,24,28,32], 12, b""),
 28: ([28,20,24,32], 12, b""),
}

def trial_alg(Dt,order,L,base,Ls,pre,alg):
    data=build2(Dt,order,L,base,Ls,0x99,pre)
    tag=f"L{alg:X}D{Dt}L{L}"
    inf=os.path.join(HERE,f"in_{tag}.bin"); outf=os.path.join(HERE,f"enc_{tag}.bin")
    open(inf,"wb").write(data)
    import subprocess
    r=subprocess.run([os.path.join(HERE,"probe3"),"enc",hex(alg),inf,outf],capture_output=True,text=True)
    try:
        fdata,blocks,out,recent=parse3.replay_stream(outf)
    except Exception as e:
        return {"tag":tag,"err":str(e),"probe":r.stdout+r.stderr}
    b=blocks[0]
    if b["type"]!="COMP":
        return {"tag":tag,"raw":True,"probe":r.stdout}
    if b["toks"] is None:
        return {"tag":tag,"huff":True,"modes":b["modes"],"enc":len(fdata)}
    toks=b["toks"]; dists=b["dists"]
    # test token second-last
    ti=len(toks)-2
    ttok=toks[ti]
    lit,nd,rep,_,_=parse3.decode_token(ttok)
    kind="NEW" if nd==1 else f"REP{rep}"
    # recent before test
    recent2=[1,1,1,1]; di=0
    for x in toks[:ti]:
        _,n2,r2,_,_=parse3.decode_token(x)
        if n2==1:
            d=dists[di]; di+=1; sel=4
        else:
            d=recent2[r2]; sel=r2
        m=sel if sel<3 else 3
        for j in range(m,0,-1): recent2[j]=recent2[j-1]
        recent2[0]=d
    rb=list(recent2)
    slot=rb.index(Dt) if Dt in rb else None
    # testD
    if nd==1:
        new_idx=sum(1 for x in toks[:ti] if ((x>>5)&1)==1)
        testD=dists[new_idx] if new_idx<len(dists) else "?"
    else:
        testD=recent2[rep]
    # any rep3 in all toks?
    any3=any((lambda t: ((t>>5)&1)==0 and ((t>>3)&3)==3)(t) for t in toks)
    return {"tag":tag,"toks":toks,"dists":dists,"kind":kind,"testD":testD,"rb":rb,"slot":slot,"any3":any3,"enc":len(fdata),"inlen":len(data),"test_tok":f"{ttok:02x}"}

if __name__=="__main__":
    log=open(os.path.join(HERE,"raw_levels.log"),"w")
    # best depth candidates: D8L4, D20L4, D28L4, D8L8, D20L16, D28L32 (6) × E01/E05/E09
    cands=[(8,4),(20,4),(28,4),(8,8),(20,16),(28,32)]
    for Dt,L in cands:
        order,Ls,pre=RECIPES[Dt]
        for alg in [0xE01,0xE05,0xE09]:
            r=trial_alg(Dt,order,L,100,Ls,pre,alg)
            if "toks" not in r:
                line=f"[E{alg&0xFF:02X} D{Dt}L{L}] {r}"
                print(line); log.write(line+"\n"); continue
            tokstr=' '.join(f"{x:02x}" for x in r["toks"])
            verdict="REP3-LIVE" if r["any3"] else f"{r['kind']}-D{r['testD']}"
            line=f"[E{alg&0xFF:02X} D{Dt}L{L}] toks=[{tokstr}] dists={r['dists']} test={r['test_tok']} {r['kind']} D={r['testD']} rb={r['rb']} slot={r['slot']} any3={r['any3']} verdict={verdict} enc={r['enc']}"
            print(line); log.write(line+"\n")
    # pattern candidates: pure periodic P8/P20/P28 N1K × E01/E09
    from run_pattern import periodic
    for P in [8,20,28]:
        for alg in [0xE01,0xE09]:
            data=periodic(P,1024)
            tag=f"LE{alg&0xFF:02X}P{P}N1024"
            res=gen3.enc_parse(data,tag=tag,alg=alg) if False else None
            # gen3.enc_parse doesn't take alg, do manual
            import subprocess
            inf=os.path.join(HERE,f"in_{tag}.bin"); outf=os.path.join(HERE,f"enc_{tag}.bin")
            open(inf,"wb").write(data)
            rr=subprocess.run([os.path.join(HERE,"probe3"),"enc",hex(alg),inf,outf],capture_output=True,text=True)
            try:
                fdata,blocks,out,recent=parse3.replay_stream(outf)
                b=blocks[0]
                if b["type"]!="COMP":
                    line=f"[E{alg&0xFF:02X} P{P}N1024] RAW enc={len(fdata)} verdict=RAW-NO-REP3"
                elif b["toks"] is None:
                    line=f"[E{alg&0xFF:02X} P{P}N1024] HUFFMAN verdict=HUFFMAN"
                else:
                    kinds=[]
                    for t in b["toks"]:
                        _,nd,rep,_,_=parse3.decode_token(t)
                        kinds.append("NEW" if nd==1 else f"REP{rep}")
                    any3="REP3" in kinds
                    tokstr=' '.join(f"{t:02x}:{k}" for t,k in zip(b["toks"],kinds))
                    verdict="REP3-LIVE" if any3 else "NO-REP3"
                    line=f"[E{alg&0xFF:02X} P{P}N1024] toks=[{tokstr}] dists={b['dists']} enc={len(fdata)} verdict={verdict}"
            except Exception as e:
                line=f"[E{alg&0xFF:02X} P{P}N1024] FAIL {e} {rr.stdout}"
            print(line); log.write(line+"\n")
    log.close()
