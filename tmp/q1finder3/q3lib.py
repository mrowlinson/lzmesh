#!/usr/bin/env python3
# q3lib.py — own reimpl, Part A 1-1001 only. Builders+parser+classify.
import os, random, struct, subprocess, json, itertools, math
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder3"
QH=os.path.join(ROOT,"qh3")
ALG=0xE05
def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def filler(n,seed):
    r=random.Random(seed)
    try: return bytearray(r.randbytes(n))
    except: return bytearray(r.getrandbits(8) for _ in range(n))
def island(k,seed):
    r=random.Random(seed)
    try: b=r.randbytes(k)
    except: b=bytes(r.getrandbits(8) for _ in range(k))
    # avoid trivial all-same? keep as is, guards handle
    return bytearray(b)
def plant(buf,pos,data):
    buf[pos:pos+len(data)]=data
def guard_pair(buf,Q,P,L):
    # Q-1 != P-1, Q+L != P+L, touching L==d tweaks P+L
    if Q>0 and P>0:
        if buf[Q-1]==buf[P-1]:
            buf[P-1]=(buf[P-1]+1)&0xFF
            if buf[Q-1]==buf[P-1]:
                buf[P-1]=(buf[P-1]+1)&0xFF
    if Q+L < len(buf) and P+L < len(buf):
        if buf[Q+L]==buf[P+L]:
            # if touching Q+L==P, tweak P+L (periodic break)
            buf[P+L]=(buf[P+L]+1)&0xFF
            if buf[Q+L]==buf[P+L]:
                buf[P+L]=(buf[P+L]+1)&0xFF
    # also ensure P-1 guard doesn't create equality elsewhere? accept
def qh_encdec(inp_path,tag,trials=7,dst_cap=None):
    enc_path=os.path.join(ROOT,"out",tag+".lz")
    dec_path=os.path.join(ROOT,"out",tag+".dec")
    os.makedirs(os.path.join(ROOT,"out"),exist_ok=True)
    r=subprocess.run([QH,"enc",inp_path,enc_path,hex(ALG),str(trials)],
        capture_output=True,text=True)
    if r.returncode!=0:
        raise RuntimeError(f"qh3 enc fail {tag}: {r.stderr[:500]}")
    # parse enc= min_ns= med_ns=
    d={}
    for tok in r.stdout.strip().split():
        if "=" in tok:
            k,v=tok.split("=",1)
            d[k]=v
    enc_size=int(d.get("enc",0)); min_ns=int(d.get("min_ns",0)); med_ns=int(d.get("med_ns",0))
    enc_bytes=open(enc_path,"rb").read() if os.path.exists(enc_path) else b""
    # decode for roundtrip
    if dst_cap is None:
        # dst cap = input len (exact) to test partial? use input len
        dst_cap=os.path.getsize(inp_path)
        if dst_cap==0: dst_cap=1
    r2=subprocess.run([QH,"dec",enc_path,dec_path,hex(ALG),str(dst_cap)],
        capture_output=True,text=True)
    dec_size=0
    if r2.returncode==0:
        for tok in r2.stdout.strip().split():
            if tok.startswith("dec="):
                dec_size=int(tok.split("=",1)[1])
    dec_bytes=open(dec_path,"rb").read() if os.path.exists(dec_path) else b""
    inp_bytes=open(inp_path,"rb").read() if os.path.exists(inp_path) else b""
    match=1 if (dec_bytes==inp_bytes and dec_size==len(inp_bytes)) else 0
    # for empty, dec_size 0? input len 0, dec file empty, match
    if len(inp_bytes)==0 and dec_size==0:
        match=1
    return {"enc":enc_size,"min_ns":min_ns,"med_ns":med_ns,
        "dec":dec_size,"match":match,"enc_bytes":enc_bytes,
        "dec_bytes":dec_bytes,"inp_bytes":inp_bytes,
        "enc_path":enc_path}

def walk_blocks(enc):
    # S2.8 walk. Returns blocks list + end pos + ok
    blocks=[]; pos=0; n=len(enc)
    while True:
        if pos>=n: return blocks,pos,False,"oob"
        tag=enc[pos]
        if tag==0xFF:
            if pos!=n-1: return blocks,pos,False,"trailing"
            return blocks,pos,True,"ok"
        elif tag==0x00:
            if pos+5>n: return blocks,pos,False,"raw-hdr"
            ds=u32le(enc,pos+1)
            if ds==0: return blocks,pos,False,"raw-zero"
            blocks.append({"tag":0,"off":pos,"ds":ds,"blen":5+ds})
            pos+=5+ds
        elif tag==0x01:
            if pos+9>n: return blocks,pos,False,"comp-hdr"
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            blocks.append({"tag":1,"off":pos,"ds":ds,"bo":bo,"fo":fo,"blen":fo+10})
            pos+=fo+10
        else:
            return blocks,pos,False,f"badtag-{tag:02x}"

def parse_comp_footer(enc,blk):
    base=blk["off"]; fo=blk["fo"]
    fbase=base+fo
    flags=u16le(enc,fbase); tc=u16le(enc,fbase+2); lc=u16le(enc,fbase+4)
    litc=u16le(enc,fbase+6); dc=u16le(enc,fbase+8)
    ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7
    return {"flags":flags,"tc":tc,"lc":lc,"litc":litc,"dc":dc,
        "ml":ml,"mt":mt,"mlen":mlen,"md":md}

def get_substreams(enc,blk,foot):
    # byte-region cursor 0..3 for RAW/REPEAT. HUFFMAN -> None
    base=blk["off"]; bo=blk["bo"]
    bstart=base+9; bend=base+bo
    cur=bstart
    out={}
    for idx,key,cnt,mode in [
        (0,"lits",foot["litc"],foot["ml"]),
        (1,"toks",foot["tc"],foot["mt"]),
        (2,"lens",foot["lc"],foot["mlen"]),
        (3,"dsym",foot["dc"],foot["md"])]:
        if mode==0: # RAW
            if cur+cnt>bend: return None,f"oob-{key}"
            out[key]=bytes(enc[cur:cur+cnt]); cur+=cnt
        elif mode==1: # REPEAT
            if cnt==0:
                out[key]=b""
            else:
                if cur+1>bend: return None,f"oob-{key}-rep"
                out[key]=bytes([enc[cur]])*cnt; cur+=1
        elif mode==2: # HUFFMAN
            out[key]=None
        else:
            return None,f"badmode-{key}-{mode}"
    out["_byte_end"]=cur; out["_bend"]=bend
    return out,"ok"

def decode_len_seq(short,escape,lens,cursor):
    # S3.10 single decode, returns (value,new_cursor)
    if short!=escape:
        return short,cursor
    if cursor>=len(lens): return None,cursor
    extra=lens[cursor]; cursor+=1
    if extra==255:
        if cursor+4>len(lens): return None,cursor
        extra=u32le(lens,cursor); cursor+=4
    return escape+extra,cursor

def precompute_tokens(toks,lens_bytes):
    # returns token infos without distances: lit_run, match_len, new, rep_idx, len_short etc + length_cursor end
    # also returns ok
    infos=[]; cur=0
    for tb in toks:
        lit_short=(tb>>6)&3; new=(tb>>5)&1
        if new==0:
            rep_idx=(tb>>3)&3; len_short=tb&7; lim=7
        else:
            rep_idx=None; len_short=tb&0x1F; lim=31
        lr,cur2=decode_len_seq(lit_short,3,lens_bytes,cur)
        if lr is None: return None,cur,"lit-esc-oob"
        cur=cur2
        mc,cur2=decode_len_seq(len_short,lim,lens_bytes,cur)
        if mc is None: return None,cur,"len-esc-oob"
        cur=cur2
        ml=mc+2
        infos.append({"tb":tb,"lr":lr,"ml":ml,"mc":mc,"new":new,
            "rep":rep_idx,"lit_short":lit_short,"len_short":len_short,"lim":lim})
    return infos,cur,"ok"

def dist_from_sym(sym,suffix):
    sb=sym>>3; low3=sym&7
    return (8<<sb)+low3+8*suffix-7

def replay_with_dists(infos,lits,dsyms,dists,blk_ds,blk_start,global_start,recent_in):
    # replays one block given dists list (len == dc). Returns (out_bytes, matches, lit_runs, recent_out, ok, msg)
    # out_bytes is block output bytes (bytearray)
    # matches: list of (pos, len, dist, tok_idx, tb, new/rep, eff_len)
    # lit_runs: list of (pos,len)
    recent=list(recent_in)
    lit_off=0; dist_off=0
    out=bytearray()
    matches=[]; lit_runs=[]
    # S4.1 first-byte rule
    goff=global_start
    if goff==0:
        if len(lits)==0:
            return None,None,None,recent,False,"firstbyte-nolit"
        out.append(lits[0]); lit_off=1; goff+=1
    for ti,inf in enumerate(infos):
        lr=inf["lr"]; ml=inf["ml"]; new=inf["new"]
        # distance select
        if new==1:
            if dist_off>=len(dists):
                return None,None,None,recent,False,"dist-exhaust"
            d=dists[dist_off]; dist_off+=1
            sel=4
        else:
            sel=inf["rep"]; d=recent[sel]
        # recent update MTF
        # for j=min(sel,3) down to 1: recent[j]=recent[j-1]; recent[0]=d
        ms=min(sel,3)
        for j in range(ms,0,-1):
            recent[j]=recent[j-1]
        recent[0]=d
        # literal copy
        if lit_off+lr>len(lits):
            return None,None,None,recent,False,f"lit-oob-{ti}"
        if lr>0:
            # check block fill? C17 etc. allow, clamp to block?
            # if out+lr > blk_ds -> would exceed block, fail (except? terminator?)
            if len(out)+lr>blk_ds:
                return None,None,None,recent,False,f"lit-exceed-{ti}"
            start=blk_start+len(out)
            lit_runs.append((start,lr))
            out.extend(lits[lit_off:lit_off+lr])
            lit_off+=lr; goff+=lr
            # if block filled exactly after lits, match eff0
            if len(out)==blk_ds:
                matches.append((blk_start+len(out),ml,d,ti,inf["tb"],new,0))
                # must be last token? check later
                # eff0, skip match copy
                continue
            if len(out)>blk_ds:
                return None,None,None,recent,False,f"lit-over-{ti}"
        # match copy (with overlap, forward)
        # C13: d==0 or d> total written so far (global)
        total_written=goff  # global bytes written so far (before this match)
        # total_written includes current block out + prior blocks? goff is global offset
        if d==0 or d>total_written:
            return None,None,None,recent,False,f"c13-{ti}-d{d}-w{total_written}"
        if len(out)+ml>blk_ds:
            # could be terminator eff0? if len(out)==blk_ds already handled. else exceed -> fail
            # allow clamp? S4.4.b clamps to caller capacity, not block. Block must end exactly.
            # So exceed = fail, unless last token with eff0? Actually if literal filled exactly, we continued.
            # If not filled, match must fit exactly? Could be last token fills exactly.
            return None,None,None,recent,False,f"match-exceed-{ti}"
        start=blk_start+len(out)
        # overlapping forward copy: need full output buffer (prior blocks + current out)
        # caller must provide prior output for cross-block matches. Here we only have current block out.
        # For single-block with global_start==0, prior empty, ok. For multi-block, need prior.
        # We handle multi-block by passing full prior output? Simplify: replay stream-level.
        # This function only for single-block; multi-block uses replay_stream.
        matches.append((start,ml,d,ti,inf["tb"],new,ml))
        # copy with overlap from (out + prior?) — for single-block, source in out or prior?
        # if d>len(out): need prior (cross-block). Fail here, use stream replay.
        if d>len(out) and global_start==0 and len(out)<d:
            # need prior? if global_start>0, need prior. fail
            if global_start>0:
                return None,None,None,recent,False,"need-prior"
            else:
                return None,None,None,recent,False,f"c13b-{ti}"
        # do copy (single-block, source in out)
        for k in range(ml):
            out.append(out[len(out)-d])
        goff+=ml
    # end-of-block checks C17-20 (when not truncated): bytes_written==blk_ds, lit/dist/len consumed
    if len(out)!=blk_ds:
        return None,None,None,recent,False,f"c17-{len(out)}-{blk_ds}"
    if lit_off!=len(lits):
        return None,None,None,recent,False,f"c18-{lit_off}-{len(lits)}"
    if dist_off!=len(dists):
        return None,None,None,recent,False,f"c19-{dist_off}-{len(dists)}"
    # length cursor check done by caller (cur==len(lens))
    return out,matches,lit_runs,recent,True,"ok"

def solve_comp_block(enc,blk,foot,subs,prior_out,blk_start,global_start,recent_in,cap_bits=12,exp_block=None):
    # subs from get_substreams. prior_out = bytearray of all prior decoded bytes (for cross-block)
    # Returns (out, matches, lit_runs, recent_out, tot, combos_tried, ok, msg, dists)
    # HUFFMAN -> (None,..,False,"HUFFMAN")
    if subs is None:
        return None,None,None,recent_in,0,0,False,"subs-oob",None
    for k in ["lits","toks","lens","dsym"]:
        if subs.get(k) is None:
            return None,None,None,recent_in,0,0,False,"HUFFMAN",None
    lits=subs["lits"]; toks=subs["toks"]; lens_b=subs["lens"]; dsyms=subs["dsym"]
    infos,lcur,msg=precompute_tokens(toks,lens_b)
    if infos is None:
        return None,None,None,recent_in,0,0,False,msg,None
    if lcur!=len(lens_b):
        return None,None,None,recent_in,0,0,False,f"c20-{lcur}-{len(lens_b)}",None
    # suffix bits tot
    sbs=[(s>>3) for s in dsyms]
    tot=sum(sbs)
    if tot>cap_bits:
        return None,None,None,recent_in,tot,0,False,f"NEED-CAP-tot{tot}",None
    # enumerate suffix combos
    # build ranges
    ranges=[range(1<<sb) if sb>0 else [0] for sb in sbs]
    ncomb=1
    for sb in sbs:
        ncomb*= (1<<sb) if sb>0 else 1
    # brute force
    tried=0
    for combo in itertools.product(*ranges):
        tried+=1
        dists=[dist_from_sym(s,c) for s,c in zip(dsyms,combo)]
        # replay with prior_out for cross-block
        ok,msg2,out2,m2,lr2,rec2=replay_stream_block(
            infos,lits,dists,blk["ds"],blk_start,global_start,recent_in,prior_out)
        if ok:
            if exp_block is not None and bytes(out2)!=bytes(exp_block):
                continue
            return out2,m2,lr2,rec2,tot,tried,True,"ok",dists
    return None,None,None,recent_in,tot,tried,False,f"NO-SOLVE-tot{tot}-tried{tried}",None

def replay_stream_block(infos,lits,dists,blk_ds,blk_start,global_start,recent_in,prior_out):
    # full replay with prior_out (bytearray) for cross-block sources. Returns (ok,msg,out,matches,lit_runs,recent)
    recent=list(recent_in)
    lit_off=0; dist_off=0
    out=bytearray()
    matches=[]; lit_runs=[]
    goff=global_start
    # full output buffer for match sources: prior_out + out
    # prior_out length should == global_start
    if goff==0:
        if len(lits)==0:
            return False,"firstbyte-nolit",None,None,None,recent
        out.append(lits[0]); lit_off=1; goff+=1
    for ti,inf in enumerate(infos):
        lr=inf["lr"]; ml=inf["ml"]; new=inf["new"]
        if new==1:
            if dist_off>=len(dists):
                return False,f"dist-exhaust-{ti}",None,None,None,recent
            d=dists[dist_off]; dist_off+=1; sel=4
        else:
            sel=inf["rep"]; d=recent[sel]
        ms=min(sel,3)
        for j in range(ms,0,-1):
            recent[j]=recent[j-1]
        recent[0]=d
        if lit_off+lr>len(lits):
            return False,f"lit-oob-{ti}",None,None,None,recent
        if lr>0:
            if len(out)+lr>blk_ds:
                return False,f"lit-exceed-{ti}",None,None,None,recent
            start=blk_start+len(out)
            lit_runs.append((start,lr))
            out.extend(lits[lit_off:lit_off+lr])
            lit_off+=lr; goff+=lr
            if len(out)==blk_ds:
                matches.append((blk_start+len(out),ml,d,ti,inf["tb"],new,0))
                continue
        total_written=goff
        if d==0 or d>total_written:
            return False,f"c13-{ti}-d{d}-w{total_written}",None,None,None,recent
        if len(out)+ml>blk_ds:
            return False,f"match-exceed-{ti}",None,None,None,recent
        start=blk_start+len(out)
        matches.append((start,ml,d,ti,inf["tb"],new,ml))
        # copy with overlap from full buffer (prior+out)
        # source index in full buffer: goff-d (global), need to map to prior/out
        # build full = prior_out + out (out grows). For speed, copy byte by byte reading from full.
        # To avoid rebuilding full each time, read from prior_out if src < len(prior_out) else from out.
        plen=len(prior_out)
        for k in range(ml):
            src_goff=goff-d  # global src for this byte (goff increments? No, goff is dest start, src moves too for overlap)
            # Actually for overlap, src = dest - d, dest increments. So src_goff = (goff+k)-d? Since goff is dest start.
            # Simpler: dest_goff = goff+k, src_goff = dest_goff - d
            dg=goff+k; sg=dg-d
            if sg<plen:
                b=prior_out[sg]
            else:
                # in current out: index = sg-plen
                b=out[sg-plen]
            out.append(b)
        goff+=ml
    if len(out)!=blk_ds:
        return False,f"c17-{len(out)}-{blk_ds}",None,None,None,recent
    if lit_off!=len(lits):
        return False,f"c18-{lit_off}-{len(lits)}",None,None,None,recent
    if dist_off!=len(dists):
        return False,f"c19-{dist_off}-{len(dists)}",None,None,None,recent
    return True,"ok",out,matches,lit_runs,recent

def solve_stream(enc,inp_bytes,cap_bits=12):
    # walk + solve all blocks. Returns dict with blocks, matches, lit_runs, ok, msg, etc.
    blocks,pos,ok,msg=walk_blocks(enc)
    if not ok:
        return {"ok":False,"msg":f"walk-{msg}","blocks":blocks}
    # sum ds check
    s=sum(b["ds"] for b in blocks)
    if s!=len(inp_bytes):
        return {"ok":False,"msg":f"sum-{s}-{len(inp_bytes)}","blocks":blocks}
    full_out=bytearray(); all_m=[]; all_lr=[]
    recent=[1,1,1,1]; goff=0
    for bi,b in enumerate(blocks):
        if b["tag"]==0:
            # RAW: payload byte-identical?
            base=b["off"]; ds=b["ds"]
            payload=enc[base+5:base+5+ds]
            # verify vs inp?
            exp=inp_bytes[goff:goff+ds]
            if bytes(payload)!=bytes(exp):
                return {"ok":False,"msg":f"raw-mismatch-{bi}","blocks":blocks}
            full_out.extend(payload)
            # RAW leaves recent unchanged (S3.12.c)? Actually encoder saves/restores, decoder? Recent persists? S3.12.b says persists across blocks. RAW block has no tokens, so recent unchanged. Yes.
            goff+=ds
        else:
            foot=parse_comp_footer(enc,b)
            subs,msg2=get_substreams(enc,b,foot)
            if subs is None:
                return {"ok":False,"msg":f"subs-{msg2}-{bi}","blocks":blocks,"foot":foot}
            # check HUFFMAN?
            if any(subs.get(k) is None for k in ["lits","toks","lens","dsym"]):
                return {"ok":False,"msg":"HUFFMAN","blocks":blocks,"foot":foot,"bi":bi}
            exp=inp_bytes[goff:goff+b["ds"]]
            out2,m2,lr2,rec2,tot,tried,ok2,msg2,dists=solve_comp_block(
                enc,b,foot,subs,full_out,goff,goff,recent,cap_bits,exp_block=exp)
            # blk_start = goff (global output offset at block start)
            if not ok2:
                return {"ok":False,"msg":msg2,"blocks":blocks,"foot":foot,"bi":bi,
                    "tot":tot if "tot" in dir() else 0}
            full_out.extend(out2); all_m.extend(m2); all_lr.extend(lr2)
            recent=rec2; goff+=b["ds"]
    if bytes(full_out)!=bytes(inp_bytes):
        return {"ok":False,"msg":"full-mismatch","blocks":blocks}
    return {"ok":True,"msg":"ok","blocks":blocks,"matches":all_m,"lit_runs":all_lr,
        "recent":recent,"full":bytes(full_out)}

def classify_P(sol,P,L=None):
    # sol from solve_stream. Returns verdict dict: S/LIT/COVER/RAW/HUFFMAN/NEED-CAP/FAIL
    if not sol.get("ok"):
        m=sol.get("msg","")
        if m.startswith("HUFFMAN"): return {"v":"HUFFMAN","msg":m}
        if m.startswith("NEED-CAP"): return {"v":"NEED-CAP","msg":m}
        if m.startswith("NO-SOLVE"): return {"v":"FAIL","msg":m}
        return {"v":"FAIL","msg":m}
    # check RAW single?
    blocks=sol["blocks"]
    if len(blocks)==1 and blocks[0]["tag"]==0:
        return {"v":"RAW"}
    # search matches starting at P
    for (pos,ml,d,ti,tb,new,eff) in sol["matches"]:
        if pos==P:
            if eff==0:
                # terminator eff0 at P? treat as LIT? Actually P at block end? terminator
                return {"v":"TERM","tb":tb,"d":d,"ml":ml,"ti":ti,"new":new}
            return {"v":"S","d":d,"ml":ml,"tb":tb,"ti":ti,"new":new,"eff":eff}
    # check LIT: P inside lit_runs? Also first-byte? first-byte is lit at 0 (not in lit_runs? we didn't record first-byte as lit_run? Actually first-byte emitted before tokens, not in lit_runs. Need to handle P==0? For our P>=200, not needed. But lit_runs covers token lits. Also need to consider first-byte? ignore.)
    for (pos,ln) in sol["lit_runs"]:
        if pos<=P<pos+ln:
            # find next match after P?
            nxt=None
            for (mp,ml2,d2,ti2,tb2,nw2,eff2) in sol["matches"]:
                if mp>=pos+ln:
                    nxt=(mp,ml2,d2,tb2); break
            return {"v":"LIT","lit_pos":pos,"lit_len":ln,"next":nxt}
    # check COVER: P inside match with pos<P
    for (pos,ml,d,ti,tb,new,eff) in sol["matches"]:
        if eff==0: continue
        if pos<P<pos+ml:
            return {"v":"COVER","c_pos":pos,"c_len":ml,"c_d":d,"c_tb":tb}
    # check first-byte? P==0 and first-byte?
    if P==0:
        return {"v":"FIRST"}
    return {"v":"UNKNOWN","msg":"P not in m/lit/cover"}

# ---------- builders ----------
def plant_periodic(buf,H,dH,LH,seed):
    # fill [H-dH, H+LH) with period dH base. Returns False if OOB
    if H-dH<0 or H+LH>len(buf):
        return False
    r=random.Random(seed)
    try: base=r.randbytes(dH)
    except: base=bytes(r.getrandbits(8) for _ in range(dH))
    # avoid trivial? keep
    for i in range(LH+dH):
        buf[H-dH+i]=base[i%dH]
    # edge guards: H-dH-1 vs H-1, H+LH vs H-dH+LH
    if H-dH-1>=0:
        if buf[H-dH-1]==buf[H-1]:
            buf[H-dH-1]=(buf[H-dH-1]+1)&0xFF
    if H+LH < len(buf):
        ql=H-dH+LH
        if ql>=0 and ql<len(buf) and buf[ql]==buf[H+LH]:
            buf[H+LH]=(buf[H+LH]+1)&0xFF
            if buf[ql]==buf[H+LH]:
                buf[H+LH]=(buf[H+LH]+1)&0xFF
    return True

def add_helpers(buf,P,seed_base=9000):
    # post 2x d8L16 gap64 step64 + big 2x d8L64 far. Returns list of (H,d,L,ok)
    N=len(buf); out=[]
    for k,H in enumerate([P+64,P+128]):
        if H+16<=N and H-8>=0 and H>500 or True:
            # ensure far from P/Q? post close, ok
            if H+16<=N and H-8>=0:
                ok=plant_periodic(buf,H,8,16,seed_base+k)
                out.append((H,8,16,ok))
    # big far: try 7000/7200 for N8000, else N-1000/N-800, else skip
    cands=[]
    if N>=8000:
        cands=[7000,7200]
    elif N>=2000:
        cands=[1000,1200]
        # ensure far>500 from P
        cands=[c for c in cands if abs(c-P)>500]
    else:
        # N300: try 100/200? but P200, need far>500 impossible. use 40/120?
        # for small N, big helpers inside N but far from P as possible
        cands=[]
        for c in [40,120]:
            if c+64<=N and abs(c-P)>50:
                cands.append(c)
    for k,H in enumerate(cands):
        if H+64<=N and H-8>=0:
            ok=plant_periodic(buf,H,8,64,seed_base+10+k)
            out.append((H,8,64,ok))
    return out

def build_single(N,P,d,K,seed_f=1,seed_isl=101,helpers=True):
    buf=filler(N,seed_f)
    Q=P-d
    if Q<0 or P+K>N:
        return None,f"OOB Q{Q} P{P} K{K} N{N}"
    isl=island(K,seed_isl)
    plant(buf,Q,isl); plant(buf,P,isl)
    guard_pair(buf,Q,P,K)
    hinfo=[]
    if helpers:
        hinfo=add_helpers(buf,P)
    return buf,f"ok Q{Q} h{hinfo}"

def build_ncollide(N,P,L,d_list,seed_f=1,seed_isl=101,helpers=True):
    buf=filler(N,seed_f)
    isl=island(L,seed_isl)
    Qs=[P-d for d in d_list]
    for Q in Qs:
        if Q<0 or Q+L>N:
            return None,f"OOB Q{Q} L{L}"
    if P+L>N:
        return None,f"OOB P{P} L{L}"
    for Q in Qs:
        plant(buf,Q,isl)
    plant(buf,P,isl)
    # guards: Qi-1 vs P-1 (tweak Qi-1), Qi+L vs P+L
    for Q in Qs:
        if Q>0 and P>0:
            if buf[Q-1]==buf[P-1]:
                buf[Q-1]=(buf[Q-1]+1)&0xFF
                if buf[Q-1]==buf[P-1]:
                    buf[Q-1]=(buf[Q-1]+1)&0xFF
        if Q+L==P:
            # touching: P[0] vs P+L
            if P+L<N and buf[P]==buf[P+L]:
                buf[P+L]=(buf[P+L]+1)&0xFF
        else:
            if Q+L<N and P+L<N and buf[Q+L]==buf[P+L]:
                buf[Q+L]=(buf[Q+L]+1)&0xFF
    hinfo=[]
    if helpers:
        hinfo=add_helpers(buf,P)
    return buf,f"ok Qs{Qs} h{hinfo}"

def save_inp(buf,tag):
    p=os.path.join(ROOT,"inputs",tag+".bin")
    os.makedirs(os.path.join(ROOT,"inputs"),exist_ok=True)
    open(p,"wb").write(bytes(buf))
    return p



