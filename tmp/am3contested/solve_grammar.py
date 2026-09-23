#!/usr/bin/env python3
"""solve_grammar.py — pin token grammar by reconstructing Apple output.
Searches grammar variants + distance suffix values; exact byte match = solved.
Uses ONLY: input bytes, encoded bytes, container parse (S2 walk/footer).
No trust in Part A grammar clauses — they are hypotheses under test.
"""
import itertools, struct, sys

def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def load(pilot_in, pilot_enc):
    data = open(pilot_in,'rb').read()
    enc = open(pilot_enc,'rb').read()
    assert enc[0]==0x01
    ds=u32(enc,1); bo=u16(enc,5); fo=u16(enc,7)
    f=enc[fo:fo+10]
    flags=u16(f,0); tok_c=u16(f,2); len_c=u16(f,4); lit_c=u16(f,6); dis_c=u16(f,8)
    modes=[(flags>>(3*i))&7 for i in range(4)]
    assert modes==[0,0,0,0], modes
    br=enc[9:bo]
    lit=br[:lit_c]; tok=br[lit_c:lit_c+tok_c]; ln=br[lit_c+tok_c:lit_c+tok_c+len_c]; dis=br[lit_c+tok_c+len_c:]
    assert len(lit)==lit_c and len(tok)==tok_c and len(ln)==len_c and len(dis)==dis_c
    return data, {"ds":ds,"tok":tok,"len":ln,"lit":lit,"dis":dis,
                  "tok_c":tok_c,"len_c":len_c,"lit_c":lit_c,"dis_c":dis_c}

def dist_cands(sym):
    sb=(sym>>3)&0x1F; lo=sym&7
    out=[]
    for suf in range(1<<sb) if sb<=8 else [0]:
        d=(8<<sb)+lo+8*suf-7
        out.append((d,sb,suf))
    return out

def try_reconstruct(data, P, match_bias, esc_add, first_byte, lit_first, suf_choice):
    """suf_choice: tuple of suffix values parallel to dis syms."""
    tok,ln,lit,dis = P["tok"],P["len"],P["lit"],P["dis"]
    # resolve distances
    dists=[]
    for i,s in enumerate(dis):
        sb=(s>>3)&0x1F; lo=s&7
        suf=suf_choice[i]
        if suf >= (1<<sb): return None, "suf-range"
        dists.append((8<<sb)+lo+8*suf-7)
    out=bytearray()
    lit_i=0; len_i=0; dis_i=0
    recent=[1,1,1,1]
    def get_escape():
        nonlocal len_i
        if len_i>=len(ln): return None,False
        e=ln[len_i]; len_i+=1
        if e==255:
            if len_i+4>len(ln): return None,False
            e=struct.unpack_from('<I',ln,len_i)[0]; len_i+=4
        return e,True
    if first_byte:
        if len(lit)<1: return None,"no-lit0"
        out.append(lit[0]); lit_i=1
    for tb in tok:
        lit_short=(tb>>6)&3; new=(tb>>5)&1
        if new==0:
            rep=(tb>>3)&3; len_short=tb&7; lim=7
        else:
            rep=None; len_short=tb&0x1F; lim=31
        # order
        segs=[("lit",lit_short,3),("len",len_short,lim)] if lit_first else [("len",len_short,lim),("lit",lit_short,3)]
        vals={}
        for name,short,esc in segs:
            if short!=esc:
                vals[name]=short
            else:
                e,ok=get_escape()
                if not ok: return None,f"len-exhaust-{name}"
                vals[name]=esc+e if esc_add else e
        lit_run=vals["lit"]; mcode=vals["len"]; mlen=mcode+match_bias
        # literals
        if lit_i+lit_run>len(lit): return None,"lit-exhaust"
        out.extend(lit[lit_i:lit_i+lit_run]); lit_i+=lit_run
        # distance
        if new:
            if dis_i>=len(dists): return None,"dis-exhaust"
            d=dists[dis_i]; dis_i+=1; sel=4
        else:
            d=recent[rep]; sel=rep
        if d<=0 or d>len(out): return None,f"bad-dist-{d}-at-{len(out)}"
        for k in range(mlen):
            out.append(out[len(out)-d])
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
    # end checks C17-C20
    ok_len = (len(out)==P["ds"]==len(data))
    ok_lit = (lit_i==len(lit)); ok_dis=(dis_i==len(dists)); ok_lc=(len_i==len(ln))
    match = (bytes(out)==bytes(data))
    return {"out_len":len(out),"match":match,"lit_used":lit_i,"lit_tot":len(lit),
            "dis_used":dis_i,"len_used":len_i,"recent":tuple(recent)}, None

if __name__=="__main__":
    data,P=load(sys.argv[1] if len(sys.argv)>1 else "_pilot.bin",
                sys.argv[2] if len(sys.argv)>2 else "_pilot.lzmesh")
    print(f"in={len(data)} ds={P['ds']} tok={P['tok'].hex(' ')} len={P['len'].hex(' ')} lit_c={P['lit_c']} dis={P['dis'].hex(' ')}")
    for s in P["dis"]:
        print(f" sym 0x{s:02x} cands={dist_cands(s)}")
    ndis=len(P["dis"])
    sbs=[((s>>3)&0x1F) for s in P["dis"]]
    suf_space=list(itertools.product(*[range(1<<b) for b in sbs]))
    print(f"suffix space size={len(suf_space)}")
    sols=[]
    for mb in [0,1,2]:
        for esc_add in [True,False]:
            for fb in [True,False]:
                for lf in [True,False]:
                    for suf in suf_space:
                        r,err=try_reconstruct(data,P,mb,esc_add,fb,lf,suf)
                        if err: continue
                        if r["match"] and r["out_len"]==len(data):
                            sols.append((mb,esc_add,fb,lf,suf,r))
    print(f"EXACT solutions: {len(sols)}")
    for mb,ea,fb,lf,suf,r in sols:
        print(f" bias={mb} esc_add={ea} firstbyte={fb} litfirst={lf} suf={suf} lit={r['lit_used']}/{P['lit_c']} dis_used={r['dis_used']} len_used={r['len_used']}/{P['len_c']} recent={r['recent']}")
    if not sols:
        print("NO exact solution. Near-misses (len match, content prefix):")
        best=[]
        for mb in [0,1,2]:
            for esc_add in [True]:
                for fb in [True,False]:
                    for lf in [True]:
                        for suf in suf_space:
                            # reconstruct manually to get prefix
                            r,err=try_reconstruct(data,P,mb,esc_add,fb,lf,suf)
                            if err: continue
                            best.append((mb,fb,suf,r))
        for mb,fb,suf,r in best:
            print(f" bias={mb} fb={fb} suf={suf} outlen={r['out_len']} match={r['match']} lit={r['lit_used']} dis={r['dis_used']} lc={r['len_used']}")
