#!/usr/bin/env python3
"""OWN parser for RAW/REPEAT-only LZMESH compressed blocks, bitstream-len 0 fast path.
Derived ONLY from Part-A clauses read in allowed window (S2/S3/S4) + own measurements.
Verifies replay against input.
"""
import struct, sys, os

def u32le(b,o): return b[o]|b[o+1]<<8|b[o+2]<<16|b[o+3]<<24
def u16le(b,o): return b[o]|b[o+1]<<8

def walk_stream(enc):
    """OWN framing walk. Returns list of blocks. Raises on invalid."""
    pos=0; blks=[]
    n=len(enc)
    while True:
        if pos>=n: raise ValueError(f"walk: pos {pos} >= {n} no END")
        tag=enc[pos]
        if tag==0xFF:
            blks.append({"type":"END","pos":pos})
            if pos!=n-1: raise ValueError(f"walk: END at {pos} but len {n}")
            return blks
        elif tag==0x00:
            if pos+5>n: raise ValueError("raw hdr trunc")
            rs=u32le(enc,pos+1)
            blks.append({"type":"RAW","pos":pos,"raw_size":rs,"end":pos+5+rs})
            pos+=5+rs
        elif tag==0x01:
            if pos+9>n: raise ValueError("comp hdr trunc")
            ds=u32le(enc,pos+1); bso=u16le(enc,pos+5); ffo=u16le(enc,pos+7)
            blen=ffo+10
            if pos+blen>n: raise ValueError(f"comp overrun pos={pos} blen={blen} n={n}")
            blks.append({"type":"COMP","pos":pos,"dec_size":ds,"bso":bso,"ffo":ffo,"end":pos+blen})
            pos+=blen
        else:
            raise ValueError(f"bad tag 0x{tag:02x} at {pos}")

def parse_comp_block(enc, blk):
    """Parse COMP block footer + byte_region if all modes RAW/REPEAT. Returns dict."""
    pos=blk["pos"]; ds=blk["dec_size"]; bso=blk["bso"]; ffo=blk["ffo"]
    foot=pos+ffo
    flags=u16le(enc,foot); tc=u16le(enc,foot+2); lc=u16le(enc,foot+4)
    litc=u16le(enc,foot+6); dc=u16le(enc,foot+8)
    mL=flags&7; mT=(flags>>3)&7; mN=(flags>>6)&7; mD=(flags>>9)&7; res=(flags>>12)&15
    br_start=pos+9; br_end=pos+bso; bs_start=pos+bso; bs_end=pos+ffo
    byte_region=enc[br_start:br_end]
    bitstream=enc[bs_start:bs_end]
    r={"flags":flags,"tc":tc,"lc":lc,"litc":litc,"dc":dc,
       "mL":mL,"mT":mT,"mN":mN,"mD":mD,"res":res,
       "byte_region":byte_region,"bitstream":bitstream,
       "br_len":len(byte_region),"bs_len":len(bitstream)}
    # consume byte region in substream order 0,1,2,3
    # only if modes RAW(0)/REPEAT(1); HUFFMAN(2) consumes 0 from byte region
    cur=0
    def take(count, mode, name):
        nonlocal cur
        if mode==0: # RAW
            if cur+count>len(byte_region): raise ValueError(f"{name} RAW overrun")
            v=byte_region[cur:cur+count]; cur+=count; return bytes(v)
        elif mode==1: # REPEAT
            if count==0:
                return b""
            if cur+1>len(byte_region): raise ValueError(f"{name} REPEAT overrun")
            v=bytes([byte_region[cur]])*count; cur+=1; return v
        elif mode==2: # HUFFMAN
            return None
        else:
            raise ValueError(f"{name} reserved mode {mode}")
    r["literals"]=take(litc,mL,"lit") if not (litc==0) else (b"" if mL in (0,1) else None)
    # careful: count==0 RAW consumes 0
    # redo correctly: above take handles count==0 RAW as empty; REPEAT count==0 as empty
    # but we already consumed lit; need tokens,lengths,distances
    # Actually re-do in order: we did lit; now tokens etc.
    # Fix: if litc==0 and mL==2, take returns None, cur unchanged — ok.
    # For litc==0 and mL RAW/REPEAT, we returned b"" without advancing — correct.
    # But our take() for lit already ran; for the count==0 case we bypassed take, so handle:
    # Simplify: recompute from scratch:
    cur=0
    subs=[]
    for (count,mode,name) in [(litc,mL,"lit"),(tc,mT,"tok"),(lc,mN,"len"),(dc,mD,"dist")]:
        if mode==0:
            if cur+count>len(byte_region): raise ValueError(f"{name} RAW overrun2")
            v=bytes(byte_region[cur:cur+count]); cur+=count; subs.append(v)
        elif mode==1:
            if count==0: subs.append(b""); continue
            if cur+1>len(byte_region): raise ValueError(f"{name} REPEAT overrun2")
            v=bytes([byte_region[cur]])*count; cur+=1; subs.append(v)
        elif mode==2:
            subs.append(None)
        else:
            raise ValueError(f"{name} bad mode {mode}")
    r["literals"],r["tokens"],r["lengths"],r["dist_syms"]=subs
    r["br_consumed"]=cur
    r["br_total"]=len(byte_region)
    return r

def decode_len_seq(short, escape, length_bytes, cursor):
    """Single decode_len step. Returns (value, new_cursor, detail)."""
    if short!=escape:
        return short, cursor, f"short={short}"
    if cursor>=len(length_bytes): raise ValueError("length cursor overrun")
    extra=length_bytes[cursor]; cursor+=1
    if extra==255:
        if cursor+4>len(length_bytes): raise ValueError("u32 overrun")
        v=struct.unpack_from("<I",length_bytes,cursor)[0]; cursor+=4
        return escape+v, cursor, f"esc+u32({v})"
    else:
        return escape+extra, cursor, f"esc+{extra}"

def dist_from_sym(sym_byte):
    """For suffix_bits==0 only: distance=1+low3. Else returns (suffix_bits,low3,needs_suffix)."""
    sb=sym_byte>>3; low3=sym_byte&7
    if sb==0:
        return 1+low3, sb, low3, False
    else:
        return None, sb, low3, True

def replay_block(parsed, global_out, recent, distances=None, dec_size=None):
    """Replay tokens. global_out is bytearray of stream output so far.
    recent is list of 4. literals/tokens/lengths/dist_syms must be bytes (RAW/REPEAT).
    distances: predecoded new-distance list (via suffix_reader) or None to decode sb=0 only.
    dec_size: block dec_size for terminator clamping (target=len(global_out at entry)+dec_size).
    Returns (events, new_global_out, new_recent, ok, msg).
    events: list of dicts per token.
    Handles first-byte rule if len(global_out)==0.
    """
    lit=parsed["literals"]; toks=parsed["tokens"]; lens=parsed["lengths"]; dsyms=parsed["dist_syms"]
    if lit is None or toks is None or lens is None or dsyms is None:
        raise ValueError("HUFFMAN present, cannot replay raw-only")
    out=bytearray(global_out)
    block_start=len(global_out)
    target=(block_start+dec_size) if dec_size is not None else None
    lit_off=0; len_cur=0; dist_off=0
    events=[]
    # first-byte rule
    if len(out)==0:
        if len(lit)==0: return events,out,recent,False,"first-byte rule: litc==0 reject"
        out.append(lit[0]); lit_off=1
    for ti,tok in enumerate(toks):
        lit_short=(tok>>6)&3; new_dist=(tok>>5)&1
        if new_dist==0:
            rep_idx=(tok>>3)&3; len_short=tok&7; len_lim=7
        else:
            rep_idx=None; len_short=tok&0x1F; len_lim=31
        # literal run
        lit_run, len_cur, d1 = decode_len_seq(lit_short,3,lens,len_cur)
        # match code
        mcode, len_cur, d2 = decode_len_seq(len_short,len_lim,lens,len_cur)
        mlen=mcode+2
        # distance
        if new_dist:
            if distances is not None:
                if dist_off>=len(distances): return events,out,recent,False,f"tok{ti}: dist exhausted"
                d=distances[dist_off]; sb=dsyms[dist_off] if dist_off<len(dsyms) else None; dist_off+=1; sbb=None
            else:
                if dist_off>=len(dsyms): return events,out,recent,False,f"tok{ti}: dist exhausted"
                sb=dsyms[dist_off]; dist_off+=1
                d, sbb, low3, need = dist_from_sym(sb)
                if need:
                    return events,out,recent,False,f"tok{ti}: dist sym 0x{sb:02x} needs suffix_bits={sbb} (bitstream required)"
            sel=4
        else:
            d=recent[rep_idx]; sel=rep_idx
            sb=None; sbb=None
        # literal availability
        if lit_off+lit_run>len(lit):
            return events,out,recent,False,f"tok{ti}: C15 lit need {lit_run} have {len(lit)-lit_off}"
        # record pre-state
        ev={"idx":ti,"tok":tok,"lit_short":lit_short,"new_dist":new_dist,"rep_idx":rep_idx,
            "len_short":len_short,"lit_run":lit_run,"mcode":mcode,"mlen":mlen,"dist":d,
            "dist_sym":sb,"out_before":len(out),"lit_off_before":lit_off}
        # emit literals first (clamped to block target if given — terminator truncation)
        trunc_lit=0; trunc_match=0
        for k in range(lit_run):
            if target is not None and len(out)>=target:
                trunc_lit+=1; lit_off+=1; continue
            out.append(lit[lit_off]); lit_off+=1
        # checks C13 (after literals of this token)
        if d==0 or d>len(out):
            return events,out,recent,False,f"tok{ti}: C13 d={d} outlen={len(out)}"
        # emit match byte-by-byte (clamped to target)
        for k in range(mlen):
            if target is not None and len(out)>=target:
                trunc_match+=1; continue
            out.append(out[len(out)-d])
        ev["out_after"]=len(out); ev["trunc_lit"]=trunc_lit; ev["trunc_match"]=trunc_match
        events.append(ev)
        # recent update
        if sel==4:
            recent=[d,recent[0],recent[1],recent[2]]
        else:
            # move-to-front: for j=min(sel,3) down to 1: recent[j]=recent[j-1]; recent[0]=d
            nr=recent[:]
            for j in range(min(sel,3),0,-1):
                nr[j]=nr[j-1]
            nr[0]=d
            recent=nr
        ev["recent_after"]=tuple(recent)
    # end checks (non-truncated): literal/dist/length consumed?
    # Note: block may be last in stream; caller checks dec_size.
    r={"lit_off":lit_off,"litc":len(lit),"dist_off":dist_off,"dc":len(dsyms),
       "len_cur":len_cur,"lenc":len(lens)}
    return events,out,recent,True,repr(r)

def replay_stream(enc_bytes, require_bs0=False):
    """Walk + parse all COMP blocks (RAW blocks passed through). Returns detailed structure.
    If require_bs0: skip blocks with bitstream. Else: decode suffix bits for RAW-only blocks.
    """
    blks=walk_stream(enc_bytes)
    out=bytearray(); recent=[1,1,1,1]
    info={"blocks":[],"out":None,"ok":True,"msgs":[]}
    for b in blks:
        if b["type"]=="END": info["blocks"].append(b); break
        if b["type"]=="RAW":
            start=b["pos"]+5; data=enc_bytes[start:start+b["raw_size"]]
            # RAW blocks: data verbatim; recent unchanged? (per S3.12.c raw leaves recent as before)
            out.extend(data)
            info["blocks"].append({**b,"recent_after":tuple(recent)})
        elif b["type"]=="COMP":
            p=parse_comp_block(enc_bytes,b)
            entry={**b,**{k:p[k] for k in ["flags","tc","lc","litc","dc","mL","mT","mN","mD","res","br_len","bs_len","br_consumed","br_total"]}}
            entry["literals"]=p["literals"]; entry["tokens"]=p["tokens"]
            entry["lengths"]=p["lengths"]; entry["dist_syms"]=p["dist_syms"]
            if require_bs0 and p["bs_len"]!=0:
                entry["replay_ok"]=False; entry["replay_msg"]=f"bitstream_len={p['bs_len']} !=0, skip replay"
                entry["events"]=[]
                info["blocks"].append(entry)
                # cannot advance out without decode; mark stream incomplete
                info["ok"]=False; info["msgs"].append(f"block at {b['pos']}: bitstream {p['bs_len']} needs Huffman/suffix")
                # still need to advance? No — stop replay, but continue walk already done.
                # For verification we cannot check out; return.
                continue
            # check any HUFFMAN
            if p["literals"] is None or p["tokens"] is None or p["lengths"] is None or p["dist_syms"] is None:
                entry["replay_ok"]=False; entry["replay_msg"]="HUFFMAN mode present"
                entry["events"]=[]
                info["blocks"].append(entry); info["ok"]=False; info["msgs"].append("huffman present")
                continue
            # decode distances (suffix bits if needed)
            distances=None; laneinfo=None
            try:
                import suffix_reader as SR
                # suffix_reader expects bytes; p["dist_syms"] is bytes, bitstream bytes
                if len(p["dist_syms"])==0 and p["bs_len"]==0:
                    distances=[]
                elif len(p["dist_syms"])==0 and p["bs_len"]!=0:
                    raise ValueError(f"dc=0 but bs={p['bs_len']}")
                else:
                    # all sb==0 and bs==0 fast path, else full lane decode
                    sbs=[bb>>3 for bb in p["dist_syms"]]
                    if all(s==0 for s in sbs) and p["bs_len"]==0:
                        distances=[1+(bb&7) for bb in p["dist_syms"]]
                    else:
                        distances,laneinfo=SR.decode_distances(p["dist_syms"],p["bitstream"])
                entry["distances"]=distances; entry["laneinfo"]=laneinfo
            except Exception as ex:
                entry["replay_ok"]=False; entry["replay_msg"]=f"DIST-DECODE-FAIL {ex}"
                entry["events"]=[]
                info["blocks"].append(entry); info["ok"]=False; info["msgs"].append(f"dist fail {ex}")
                continue
            try:
                events,new_out,new_recent,ok,msg=replay_block(p,out,recent,distances=distances,dec_size=b["dec_size"])
            except Exception as ex:
                entry["replay_ok"]=False; entry["replay_msg"]=f"EXC {ex}"
                entry["events"]=[]
                info["blocks"].append(entry); info["ok"]=False; info["msgs"].append(str(ex))
                continue
            entry["events"]=events; entry["replay_ok"]=ok; entry["replay_msg"]=msg
            entry["recent_after"]=tuple(new_recent)
            # check dec_size
            produced=len(new_out)-len(out)
            entry["produced"]=produced; entry["dec_size_ok"]=(produced==b["dec_size"])
            if not ok or produced!=b["dec_size"]:
                info["ok"]=False
            out=new_out; recent=new_recent
            info["blocks"].append(entry)
    info["out"]=bytes(out)
    return info

def fmt_events(info):
    lines=[]
    for b in info["blocks"]:
        if b["type"]!="COMP": continue
        lines.append(f"COMP pos={b['pos']} dec={b['dec_size']} tc={b['tc']} lc={b['lc']} litc={b['litc']} dc={b['dc']} m={b['mL']}{b['mT']}{b['mN']}{b['mD']} bs={b['bs_len']} replay={b.get('replay_ok')} {b.get('replay_msg')}")
        if b.get("tokens") is not None:
            lines.append(f"  toks={b['tokens'].hex(' ')}")
            lines.append(f"  lits[{len(b['literals'])}]={b['literals'][:64].hex(' ')}" + ("..." if len(b['literals'])>64 else ""))
            lines.append(f"  lens[{len(b['lengths'])}]={b['lengths'].hex(' ')}")
            ds=b['dist_syms']
            if ds is not None:
                lines.append(f"  dsyms[{len(ds)}]={ds.hex(' ')}")
        if b.get("distances") is not None:
            lines.append(f"  dists={b['distances']}")
        for ev in b.get("events",[]):
            lines.append(f"    t{ev['idx']}: tok=0x{ev['tok']:02x} lit_run={ev['lit_run']} mlen={ev['mlen']} dist={ev['dist']} new={ev['new_dist']} rep={ev['rep_idx']} out {ev['out_before']}->{ev['out_after']} trunc={ev.get('trunc_lit',0)}/{ev.get('trunc_match',0)} recent={ev['recent_after']}")
    return "\n".join(lines)

if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("enc")
    ap.add_argument("--input",default=None)
    ap.add_argument("--strict-bs0",action="store_true")
    a=ap.parse_args()
    enc=open(a.enc,"rb").read()
    info=replay_stream(enc, require_bs0=a.strict_bs0)
    print(fmt_events(info))
    print(f"STREAM ok={info['ok']} msgs={info['msgs']} out_len={len(info['out']) if info['out'] else 0}")
    if a.input:
        want=open(a.input,"rb").read()
        got=info["out"] or b""
        print(f"VERIFY input={len(want)} out={len(got)} equal={want==got}")
        if want!=got:
            for i,(x,y) in enumerate(zip(want,got)):
                if x!=y:
                    print(f" first diff at {i}: want 0x{x:02x} got 0x{y:02x}")
                    break
            if len(want)!=len(got):
                print(f" len mismatch want {len(want)} got {len(got)}")
