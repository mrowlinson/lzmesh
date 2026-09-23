"""q2lib — own builder+parser for q1finder2 (Part A S2/S3/S4 only)."""
import random, struct, subprocess, os, json, statistics
QH="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2/qh2"
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder2"
ALG="0xE05"
def rand_bytes(n, seed):
    r=random.Random(seed)
    return bytearray(r.randrange(256) for _ in range(n))
def lmax_at(buf, P, d, cap=600):
    n=len(buf); Q=P-d
    if Q<0 or P<0 or P>=n: return -1
    m=0
    while m<cap and P+m<n and Q+m<n and buf[P+m]==buf[Q+m]:
        m+=1
    return m
def ties_scan(buf, P, thresh=9, dmax=256):
    out=[]
    for d in range(1, dmax+1):
        if P-d<0: continue
        if lmax_at(buf,P,d,cap=thresh)>=thresh:
            # compute full
            out.append((d, lmax_at(buf,P,d)))
    return out
def ensure_guard(buf, intervals, Q, P):
    # Q-1 != P-1
    n=len(buf)
    def in_any(x):
        for a,b in intervals:
            if a<=x<b: return True
        return False
    if Q>0 and P>0 and Q-1<n and P-1<n:
        if buf[Q-1]==buf[P-1]:
            if not in_any(Q-1):
                buf[Q-1]=(buf[Q-1]+1)%256
                if buf[Q-1]==buf[P-1]: buf[Q-1]=(buf[Q-1]+1)%256
            elif not in_any(P-1):
                buf[P-1]=(buf[P-1]+1)%256
                if buf[Q-1]==buf[P-1]: buf[P-1]=(buf[P-1]+1)%256
    if Q>=0 and P>=0 and Q<n and P<n:
        pass # forward guard needs L; handled separately
def forward_guard(buf, intervals, Q, P, L):
    n=len(buf)
    def in_any(x):
        for a,b in intervals:
            if a<=x<b: return True
        return False
    qe=Q+L; pe=P+L
    if qe<n and pe<n:
        if buf[qe]==buf[pe]:
            if not in_any(qe):
                buf[qe]=(buf[qe]+1)%256
                if buf[qe]==buf[pe]: buf[qe]=(buf[qe]+1)%256
            elif not in_any(pe):
                buf[pe]=(buf[pe]+1)%256
                if buf[qe]==buf[pe]: buf[pe]=(buf[pe]+1)%256
def plant(buf, pos, data):
    buf[pos:pos+len(data)]=data
# --- builders ---
def base_filler(N, seed):
    return rand_bytes(N, seed)
def add_post_helpers(buf, P, intervals, need=2, gap=64, step=64, hd=8, hl=16):
    n=len(buf); added=[]
    for i in range(need):
        H=P+gap+i*step
        Q=H-hd
        if H+hl>n or Q<0: continue
        if hl>hd:
            # periodic: fill [Q,H+hl) with period hd using base from [Q,Q+hd)
            base=bytes(buf[Q:Q+hd])
            # extend periodically over union [Q,H+hl)
            for x in range(Q, H+hl):
                buf[x]=base[(x-Q)%hd]
            intervals.append((Q,Q+hl)); intervals.append((H,H+hl))
        else:
            seg=bytes(buf[Q:Q+hl])
            plant(buf,H,seg)
            intervals.append((H,H+hl))
        ensure_guard(buf,intervals,Q,H)
        forward_guard(buf,intervals,Q,H,hl)
        added.append((Q,H,hl))
    return added
def add_big_helpers(buf, P, intervals, N, seed_big=999):
    n=len(buf)
    if n<4000: return []
    cands=[(n-1000,n-800),(1000,1200),(3000,3200)]
    chosen=None
    for a,b in cands:
        if abs(a-P)>500 and abs(b-P)>500 and a-64>=0 and b+64<=n:
            # also far from existing intervals? check overlap
            ok=True
            for h in (a,b):
                for x,y in intervals:
                    if not (h+64<=x or h-64>=y):
                        # allow if far? require 200 gap
                        if abs(h-P)<500: ok=False
            if ok:
                chosen=(a,b); break
    if not chosen: return []
    added=[]
    for H in chosen:
        # d8 L64 periodic (suffix0, strong, forces COMP)
        Q=H-8
        if H+64>n or Q<0: continue
        base=bytes(buf[Q:Q+8])
        for x in range(Q, H+64):
            buf[x]=base[(x-Q)%8]
        intervals.append((Q,Q+64)); intervals.append((H,H+64))
        ensure_guard(buf,intervals,Q,H)
        forward_guard(buf,intervals,Q,H,64)
        added.append(H)
    return added
def build_contest(N,P,d1,d2,L,seed,island_seed=None,prefix_type="rand"):
    if island_seed is None: island_seed=seed+1000000
    if prefix_type=="rand":
        buf=base_filler(N,seed)
    elif prefix_type=="zeros":
        buf=bytearray(N)
        # fill prefix [0,P) with zeros? then P contest island? zeros prefix highly compressible
        # keep suffix random for helpers? fill all zeros then suffix random?
        # simpler: first P bytes zeros, rest random with seed
        r=rand_bytes(N-P,seed)
        buf[P:]=r
    elif prefix_type=="period4":
        # prefix period "ABCD" repeated, suffix random
        pat=b"ABCD"
        buf=bytearray(N)
        for i in range(P): buf[i]=pat[i%4]
        r=rand_bytes(N-P,seed)
        buf[P:]=r
    else:
        buf=base_filler(N,seed)
    Q1=P-d1; Q2=P-d2
    assert Q1>=0 and Q2>=0 and P+L<=N, "OOB contest"
    isl=rand_bytes(L,island_seed)
    # plant
    plant(buf,Q1,isl); plant(buf,Q2,isl); plant(buf,P,isl)
    intervals=[(Q1,Q1+L),(Q2,Q2+L),(P,P+L)]
    ensure_guard(buf,intervals,Q1,P); forward_guard(buf,intervals,Q1,P,L)
    ensure_guard(buf,intervals,Q2,P); forward_guard(buf,intervals,Q2,P,L)
    # re-plant islands (guards may have tweaked filler only, but if tweak hit island? ensure_guard avoids intervals, ok)
    # helpers
    add_post_helpers(buf,P,intervals)
    add_big_helpers(buf,P,intervals,N)
    return buf
def build_single(N,P,d,K,seed,island_seed=None):
    if island_seed is None: island_seed=seed+2000000
    buf=base_filler(N,seed)
    Q=P-d
    assert Q>=0 and P+K<=N
    isl=rand_bytes(K,island_seed)
    plant(buf,Q,isl); plant(buf,P,isl)
    intervals=[(Q,Q+K),(P,P+K)]
    ensure_guard(buf,intervals,Q,P); forward_guard(buf,intervals,Q,P,K)
    # truncate: ensure lmax==K (guard already breaks at K if equal; but if filler accidentally equals beyond K by >1? prob tiny; force break)
    # force Q+K != P+K (already via guard if equal once; but if still equal after +1? guard does +1 twice max; ok)
    add_post_helpers(buf,P,intervals)
    add_big_helpers(buf,P,intervals,N)
    return buf
def build_partial(N,P,d_near,d_far,K,Lfar,seed,island_seed=None):
    # far full Lfar at Qfar/P, near K at Qnear + guard
    if island_seed is None: island_seed=seed+3000000
    buf=base_filler(N,seed)
    Qn=P-d_near; Qf=P-d_far
    assert Qn>=0 and Qf>=0 and P+Lfar<=N and K<=Lfar
    isl_full=rand_bytes(Lfar,island_seed)
    # plant far full at Qf and P
    plant(buf,Qf,isl_full); plant(buf,P,isl_full)
    # plant near K: first K of isl_full at Qn
    plant(buf,Qn,isl_full[:K])
    intervals=[(Qn,Qn+K),(Qf,Qf+Lfar),(P,P+Lfar)]
    ensure_guard(buf,intervals,Qn,P); forward_guard(buf,intervals,Qn,P,K)
    ensure_guard(buf,intervals,Qf,P); forward_guard(buf,intervals,Qf,P,Lfar)
    # extra guard at Qn+K to truncate (ensure Qn+K != P+K)
    n=len(buf)
    if Qn+K<n and P+K<n and buf[Qn+K]==buf[P+K]:
        # Qn+K is filler (since only K planted), tweak it
        def in_any(x):
            for a,b in intervals:
                if a<=x<b: return True
            return False
        if not in_any(Qn+K):
            buf[Qn+K]=(buf[Qn+K]+1)%256
    add_post_helpers(buf,P,intervals)
    add_big_helpers(buf,P,intervals,N)
    return buf
def build_Ncollide(N,P,dists,L,seed,island_seed=None):
    if island_seed is None: island_seed=seed+4000000
    buf=base_filler(N,seed)
    Qs=[P-d for d in dists]
    for Q in Qs: assert Q>=0 and P+L<=N
    isl=rand_bytes(L,island_seed)
    intervals=[]
    for Q in Qs:
        plant(buf,Q,isl); intervals.append((Q,Q+L))
    plant(buf,P,isl); intervals.append((P,P+L))
    for Q in Qs:
        ensure_guard(buf,intervals,Q,P); forward_guard(buf,intervals,Q,P,L)
    add_post_helpers(buf,P,intervals)
    add_big_helpers(buf,P,intervals,N)
    return buf
def build_periodic(N,P,dists,L,seed,island_seed=None):
    if island_seed is None: island_seed=seed+5000000
    buf=base_filler(N,seed)
    d1=min(dists)
    base=rand_bytes(d1,island_seed)
    isl=bytearray()
    while len(isl)<L:
        isl+=base
    isl=isl[:L]
    Qs=[P-d for d in dists]
    for Q in Qs: assert Q>=0 and P+L<=N
    # plant in order far to near to keep consistency? overlapping writes same periodic, order irrelevant if consistent
    # check consistency: all d multiples of d1? if not, overlapping writes conflict; still plant near last (P last wins)
    for Q in sorted(Qs):
        plant(buf,Q,isl)
    plant(buf,P,isl)
    intervals=[(Q,Q+L) for Q in Qs]+[(P,P+L)]
    # edge guards breaking period: before min(Q) and after P+L
    n=len(buf)
    qmin=min(Qs)
    # break before: ensure buf[qmin-1] != expected periodic predecessor? expected = base[(qmin-1 - qmin) mod d1]? Actually pattern phase: pos x has base[(x-qmin)%d1]? For x=qmin-1, expected base[(d1-1)]? Simpler: ensure buf[qmin-1] != buf[qmin-1+d1] (which is periodic successor)? If equal, tweak.
    if qmin>0 and qmin-1+d1<n:
        if buf[qmin-1]==buf[qmin-1+d1]:
            # qmin-1 is filler? check not in any interval
            def in_any(x):
                for a,b in intervals:
                    if a<=x<b: return True
                return False
            if not in_any(qmin-1):
                buf[qmin-1]=(buf[qmin-1]+1)%256
    if P+L<n:
        # expected periodic at P+L is base[L%d1]; ensure filler differs? compare to buf[P+L-d1] (predecessor in period)?
        if P+L-d1>=0 and buf[P+L]==buf[P+L-d1]:
            def in_any2(x):
                for a,b in intervals:
                    if a<=x<b: return True
                return False
            if not in_any2(P+L):
                buf[P+L]=(buf[P+L]+1)%256
    # also per-Q forward guards where possible (may be inside islands, skipped)
    for Q in Qs:
        ensure_guard(buf,intervals,Q,P)
        forward_guard(buf,intervals,Q,P,L)
    add_post_helpers(buf,P,intervals)
    add_big_helpers(buf,P,intervals,N)
    return buf
# --- encode via qh2 ---
def qh_encdec(in_path, out_path, trials=7):
    r=subprocess.run([QH,"encdec",in_path,out_path,ALG,str(trials)],capture_output=True,text=True)
    if r.returncode!=0:
        raise RuntimeError(f"qh2 fail {r.stderr}")
    # parse "enc=.. dec_len=.. match=.. ... ns_min=.. ns_med=.. ..."
    d={}
    for tok in r.stdout.strip().split():
        if "=" in tok:
            k,v=tok.split("=",1); d[k]=v
    return d, r.stdout.strip()
# --- parser (S2/S3/S4) ---
def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def walk_blocks(enc):
    n=len(enc); pos=0; blocks=[]
    while True:
        if pos>=n: return None, "oob walk"
        tag=enc[pos]
        if tag==0xFF:
            if pos!=n-1: return None, f"trail {pos} vs {n}"
            blocks.append({"tag":0xFF,"pos":pos})
            return blocks, "ok"
        elif tag==0x00:
            if pos+5>n: return None,"trunc raw hdr"
            ds=u32le(enc,pos+1)
            if ds==0: return None,"raw ds0"
            if pos+5+ds+1>n: return None,"raw oob"
            blocks.append({"tag":0,"pos":pos,"decoded_size":ds,"total":5+ds})
            pos+=5+ds
        elif tag==0x01:
            if pos+9>n: return None,"trunc comp hdr"
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            # C1..C7 light
            rem=n-pos
            if rem<9 or ds==0 or ds>0x7fffffff or bo<9 or bo>fo or not (fo<ds) or not (fo+10<rem):
                return None, f"c1-7 fail ds{ds} bo{bo} fo{fo} rem{rem}"
            blocks.append({"tag":1,"pos":pos,"decoded_size":ds,"bitstream_offset":bo,"footer_offset":fo,"total":fo+10})
            pos+=fo+10
        else:
            return None, f"badtag {tag:02x} @{pos}"
def parse_block(enc, blk):
    if blk["tag"]!=1: return blk
    pos=blk["pos"]; bo=blk["bitstream_offset"]; fo=blk["footer_offset"]
    fpos=pos+fo
    flags=u16le(enc,fpos); tc=u16le(enc,fpos+2); lc=u16le(enc,fpos+4); lic=u16le(enc,fpos+6); dc=u16le(enc,fpos+8)
    modes=[(flags>>(3*i))&7 for i in range(4)]
    blk.update({"flags":flags,"token_count":tc,"length_count":lc,"literal_count":lic,"distance_count":dc,"modes":modes})
    # C8..C12
    ds=blk["decoded_size"]
    if not (tc!=0 and tc<=ds and lc<=ds and lic<=ds and dc<=tc):
        blk["c8_12_fail"]=True
    else:
        blk["c8_12_fail"]=False
    # byte region cursor
    bstart=pos+9; bend=pos+bo
    cur=bstart
    counts=[lic,tc,lc,dc]
    streams=[]
    for i in range(4):
        c=counts[i]; m=modes[i]
        if c==0:
            streams.append(b""); continue
        if m==0: # RAW
            if cur+c>bend: blk["byte_oob"]=True; return blk
            streams.append(bytes(enc[cur:cur+c])); cur+=c
        elif m==1: # REPEAT
            if cur+1>bend: blk["byte_oob"]=True; return blk
            streams.append(bytes([enc[cur]]*c)); cur+=1
        elif m==2: # HUFFMAN
            streams.append(None)
        else:
            blk["bad_mode"]=m; return blk
    blk["byte_end"]=cur; blk["lits"]=streams[0]; blk["toks"]=streams[1]; blk["lens"]=streams[2]; blk["dsyms"]=streams[3]
    blk["huffman_any"]=any(s is None for s in streams)
    return blk
def decode_len_fields(toks, lens):
    # returns per-token (lit_run, match_len, new, rep, len_short...) + lens_idx end, ok?
    if toks is None or lens is None: return None,0,False
    lens=bytes(lens); li=0; out=[]
    for tb in toks:
        lit_short=(tb>>6)&3; new=(tb>>5)&1
        if new: len_short=tb&0x1F; lim=31; rep=None
        else: rep=(tb>>3)&3; len_short=tb&7; lim=7
        # lit
        if lit_short!=3: lit_run=lit_short
        else:
            if li>=len(lens): return None,li,False
            e=lens[li]; li+=1
            if e==255:
                if li+4>len(lens): return None,li,False
                e=u32le(lens,li); li+=4
            lit_run=3+e
        if len_short!=lim: mc=len_short
        else:
            if li>=len(lens): return None,li,False
            e=lens[li]; li+=1
            if e==255:
                if li+4>len(lens): return None,li,False
                e=u32le(lens,li); li+=4
            mc=lim+e
        ml=mc+2
        out.append({"tb":tb,"lit":lit_run,"mlen":ml,"mcode":mc,"new":new,"rep":rep,"len_short":len_short,"lit_short":lit_short,"lim":lim})
    return out,li,(li==len(lens))
def replay_stream(inp, enc, blocks):
    # returns (ok, tokens_global, recent, msg) where tokens_global list with out offsets
    n_in=len(inp)
    out=bytearray()
    recent=[1,1,1,1]
    gtoks=[] # each with blk, idx, tb, lit, mlen, new, rep, d, o_start, lit_end, m_end
    gpos=0 # global output pos == len(out)
    for bi,blk in enumerate(blocks):
        if blk.get("tag")==0xFF: break
        if blk["tag"]==0:
            ds=blk["decoded_size"]; pos=blk["pos"]
            data=enc[pos+5:pos+5+ds]
            # verify vs inp[gpos:gpos+ds]
            if gpos+ds>n_in: return False,gtoks,recent,"raw over input"
            if bytes(data)!=bytes(inp[gpos:gpos+ds]): return False,gtoks,recent,"raw mismatch"
            out+=data; gpos+=ds
            # record raw span for classify
            blk["g_start"]=gpos-ds; blk["g_end"]=gpos
        else:
            if blk.get("huffman_any"): return False,gtoks,recent,"huffman"
            if blk.get("c8_12_fail") or blk.get("byte_oob") or blk.get("bad_mode") is not None:
                return False,gtoks,recent,"hdr fail"
            toks_b=blk["lits"] and blk["toks"]  # placeholder
            # decode lens
            tinfo,li,ok=decode_len_fields(blk["toks"],blk["lens"])
            if not ok: return False,gtoks,recent,f"len cursor {li}/{len(blk['lens'])}"
            # check new count vs dc
            news=sum(1 for t in tinfo if t["new"]==1)
            if news!=blk["distance_count"]: return False,gtoks,recent,f"new {news} vs dc {blk['distance_count']}"
            # suffix brute force
            dsyms=blk["dsyms"]
            sbits=[(s>>3)&0x1F for s in dsyms]
            low3=[s&7 for s in dsyms]
            tot=sum(sbits)
            if tot>12: return False,gtoks,recent,f"suffix tot {tot}>12"
            # enumerate combos
            ncomb=1<<tot if tot>0 else 1
            found=None
            # precompute bit slices: assign each distance j a slice of tot bits? Actually each suffix value independent 0..(1<<sb)-1.
            # enumerate integer 0..2^tot-1, split into fields in order.
            # build offsets
            offs=[]; acc=0
            for sb in sbits:
                offs.append(acc); acc+=sb
            lits=blk["lits"]
            ds_exp=blk["decoded_size"]
            blk_g_start=gpos
            # try combos
            for ci in range(ncomb):
                # build suffix vals
                svals=[]
                for j,sb in enumerate(sbits):
                    if sb==0: svals.append(0)
                    else:
                        mask=(1<<sb)-1
                        svals.append((ci>>offs[j])&mask)
                dists=[]
                for j,sb in enumerate(sbits):
                    suf=svals[j]
                    d=(8<<sb)+low3[j]+8*suf-7
                    dists.append(d)
                # replay this block with trial recent copy
                rc=recent[:]
                lo=bytearray(); # block output
                # lit idx
                li_idx=0
                # first-byte rule?
                if gpos==0:
                    if len(lits)==0: break # fail all combos
                    # emit lits[0]
                    if inp[0]!=lits[0]: break # fail all (input mismatch, not suffix-dependent)
                    lo.append(lits[0]); li_idx=1
                # per token
                di=0; okb=True; trial_gt=[]
                # gpos trial = gpos + len(lo) already? track
                cur_g=gpos+len(lo)
                for ti,t in enumerate(tinfo):
                    o_start=cur_g
                    # lits (clamped to block remaining S4.4.b; terminator eff0)
                    lr=t["lit"]
                    if li_idx+lr>len(lits): okb=False; break
                    eff_lr=min(lr, ds_exp-len(lo))
                    if eff_lr<0: okb=False; break
                    if cur_g+eff_lr> n_in: okb=False; break
                    for k in range(eff_lr):
                        b=lits[li_idx+k]
                        if inp[cur_g+k]!=b: okb=False; break
                        lo.append(b)
                    if not okb: break
                    li_idx+=lr; cur_g+=eff_lr
                    lit_end=cur_g
                    # distance
                    if t["new"]==1:
                        if di>=len(dists): okb=False; break
                        d=dists[di]; di+=1; sel=4
                    else:
                        sel=t["rep"]; d=rc[sel]
                    # C13: d!=0 and d<=cur_g (total written so far)
                    if d==0 or d>cur_g: okb=False; break
                    # recent update
                    for jj in range(min(sel,3),0,-1):
                        rc[jj]=rc[jj-1]
                    rc[0]=d
                    # match copy byte-by-byte with verify, clamped (S4.4.b terminator eff0)
                    ml=t["mlen"]
                    eff_ml=min(ml, ds_exp-len(lo))
                    if eff_ml<0: okb=False; break
                    if cur_g-d<0: okb=False; break
                    for k in range(eff_ml):
                        src_idx=cur_g-d+k
                        if src_idx < len(out):
                            sb_=out[src_idx]
                        else:
                            lo_off=src_idx-len(out)
                            if lo_off<0 or lo_off>=len(lo): okb=False; break
                            sb_=lo[lo_off]
                        if cur_g+k>=n_in or inp[cur_g+k]!=sb_: okb=False; break
                        lo.append(sb_)
                    if not okb: break
                    cur_g+=eff_ml
                    m_end=cur_g
                    trial_gt.append({"blk":bi,"idx":ti,"tb":t["tb"],"lit":lr,"eff_lit":eff_lr,"mlen":ml,"eff_mlen":eff_ml,"new":t["new"],"rep":t["rep"],"d":d,"o_start":o_start,"lit_end":lit_end,"m_end":m_end,"suf":svals[di-1] if t["new"]==1 else None,"sb":sbits[di-1] if t["new"]==1 else 0})
                    if len(lo)==ds_exp and ti!=len(tinfo)-1:
                        okb=False; break
                    if len(lo)>ds_exp:
                        okb=False; break
                if not okb: continue
                # after tokens: C17 bytes==ds, C18 lits consumed, C19 dists consumed, C20 lens done (already)
                if len(lo)!=ds_exp: continue
                if li_idx!=len(lits): continue
                if di!=len(dists): continue
                # verify block output vs inp slice
                if bytes(lo)!=bytes(inp[blk_g_start:blk_g_start+ds_exp]): continue
                found=(dists,svals,rc,trial_gt,lo)
                break
            if found is None:
                return False,gtoks,recent,"no suffix combo verifies"
            dists,svals,rc,trial_gt,lo=found
            # commit
            out+=lo; gpos+=len(lo)
            recent=rc[:]
            gtoks.extend(trial_gt)
            blk["g_start"]=blk_g_start; blk["g_end"]=gpos
            blk["solved_dists"]=dists
    # end marker check: total written == n_in?
    if gpos!=n_in:
        return False,gtoks,recent,f"gpos {gpos} vs nin {n_in}"
    return True,gtoks,recent,"ok"
def classify_P(inp, enc, blocks, gtoks, P):
    # raw?
    for blk in blocks:
        if blk.get("tag")==0 and blk.get("g_start") is not None:
            if blk["g_start"]<=P<blk["g_end"]:
                return ("RAW",f"inside raw blk@{blk['pos']} g[{blk['g_start']},{blk['g_end']})")
    # first-byte? P==0
    if P==0:
        return ("FIRST","P0 first-byte")
    # find token covering P
    for t in gtoks:
        if t["o_start"]<=P<t["m_end"]:
            if P<t["lit_end"]:
                return ("LIT",f"lit run tb={t['tb']:02x} o[{t['o_start']},{t['lit_end']}) m[{t['lit_end']},{t['m_end']}) d{t['d']}")
            else:
                if P==t["lit_end"]:
                    nd="new" if t["new"]==1 else f"rep{t['rep']}"
                    return ("S",f"d{t['d']} {nd} tb={t['tb']:02x} L{t['mlen']} t?t sb{t['sb']} suf{t['suf']}")
                else:
                    return ("COVER",f"inside m d{t['d']} tb={t['tb']:02x} start{t['lit_end']} L{t['mlen']}")
    return ("UNCOVERED","no token covers P")
