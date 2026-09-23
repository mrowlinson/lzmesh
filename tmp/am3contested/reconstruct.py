#!/usr/bin/env python3
"""reconstruct.py — solver-based LZMESH block reconstruction for am3contested.
MEASURED grammar (pilot block, exact 300/300):
 match_bias=2, escape additive, first-byte on, match copy clamped to block end.
Suffix values found by brute force against KNOWN input bytes (exact match).
No lane parsing needed. Cap 2^12 combos.
"""
import struct, itertools

def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def dist_from(sym, suf):
    sb=(sym>>3)&0x1F; lo=sym&7
    return (8<<sb)+lo+8*suf-7, sb, lo

def reconstruct_block(data_full, block_start, ds, tok, ln, lit, dis_syms, suf_vals,
                      recent_in, first_byte_active):
    """Reconstruct one COMP block. Returns (out_bytes_for_block, info) or (None, err).
    out length must equal ds (with block-end clamp)."""
    dists=[]
    for s,suf in zip(dis_syms, suf_vals):
        d,_,_=dist_from(s,suf)
        dists.append(d)
    out=bytearray(); lit_i=0; len_i=0; dis_i=0
    recent=list(recent_in)
    tok_infos=[]
    if first_byte_active:
        if len(lit)<1: return None,"no-lit0"
        out.append(lit[0]); lit_i=1
    for ti,tb in enumerate(tok):
        lit_short=(tb>>6)&3; new=(tb>>5)&1
        if new==0: rep=(tb>>3)&3; len_short=tb&7; lim=7
        else: rep=None; len_short=tb&0x1F; lim=31
        # lit then len (order pinned where single-escape; both-escape order OPEN)
        def dl(short,esc):
            nonlocal len_i
            if short!=esc: return short,None
            if len_i>=len(ln): return None,None
            e=ln[len_i]; len_i+=1; used=[e]
            if e==255:
                if len_i+4>len(ln): return None,None
                e=struct.unpack_from('<I',ln,len_i)[0]; used.append(e); len_i+=4
            return esc+e,used
        lit_run,lu=dl(lit_short,3)
        mcode,mu=dl(len_short,lim)
        if lit_run is None or mcode is None: return None,f"len-exhaust-t{ti}"
        mlen=mcode+2
        if lit_i+lit_run>len(lit): return None,f"lit-exhaust-t{ti}"
        pre_lit=len(out)
        # block-end clamp on literals too? (literals shouldn't exceed by construction; clamp anyway)
        room=ds-len(out)
        take=min(lit_run,room)
        out.extend(lit[lit_i:lit_i+take]); lit_i+=lit_run
        if take<lit_run:
            # literals exceeded block end -> counts inconsistent (C17 would fail)
            return None,f"lit-overrun-t{ti}"
        if new:
            if dis_i>=len(dists): return None,f"dis-exhaust-t{ti}"
            d=dists[dis_i]; sym=dis_syms[dis_i]; suf=suf_vals[dis_i]; dis_i+=1; sel=4
        else:
            d=recent[rep]; sym=None; suf=None; sel=rep
        mstart=block_start+len(out)
        if d<=0 or d>block_start+len(out): return None,f"bad-dist-{d}-t{ti}-at-{mstart}"
        for k in range(mlen):
            if len(out)>=ds: break  # BLOCK-END CLAMP (measured)
            out.append(out[len(out)-d])
        clamped=mlen-(len(out)-(mstart-block_start))
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
        tok_infos.append({"i":ti,"byte":tb,"lit_run":lit_run,"mcode":mcode,"mlen":mlen,
            "clamped_skip":clamped,"new":new,"rep":rep,"d":d,"sym":f"0x{sym:02x}" if sym is not None else None,
            "suf":suf,"mstart":mstart,"recent_after":tuple(recent),
            "len_used_lit":lu,"len_used_match":mu})
    if len(out)!=ds: return None,f"len-out-{len(out)}-vs-ds-{ds}"
    if lit_i!=len(lit): return None,f"lit-{lit_i}-vs-{len(lit)}"
    if dis_i!=len(dists): return None,f"dis-{dis_i}-vs-{len(dists)}"
    if len_i!=len(ln): return None,f"lc-{len_i}-vs-{len(ln)}"
    return (bytes(out), {"toks":tok_infos,"recent_out":tuple(recent),"suf":tuple(suf_vals)})

def solve_stream(data, enc_info):
    """Brute-force suffix combos per COMP block (RAW modes only for tok/len/dis).
    Returns (solved_bool, per_block_results, events).
    events: MATCH/LIT/RAW/FIRST-BYTE with absolute output offsets (for winner mapping).
    """
    blocks=enc_info["blocks"]
    sbs_per_block=[]
    for b in blocks:
        if b.get("type")=="raw" or "parse_error" in b:
            sbs_per_block.append(None); continue
        if b["modes"][1]!=0 or b["modes"][2]!=0 or b["modes"][3]!=0:
            # tokens/lengths/distances must be RAW (0). REPEAT(1) also ok if expanded — handle:
            ok=True
            for si in (1,2,3):
                if b["modes"][si] not in (0,1): ok=False
            if not ok:
                sbs_per_block.append("HUFFMAN"); continue
        # gather dist syms (expanded if REPEAT)
        if b["modes"][3]==1:
            cnt=b["distance_count"]
            diss=bytes(b["payloads"].get("distances_expanded",b"")) if cnt>0 else b""
        else:
            diss=bytes(b["payloads"]["distances"])
        sbs=[((s>>3)&0x1F) for s in diss]
        sbs_per_block.append((diss,sbs))
    # combo budget
    total_bits=sum(sum(sbs) for x in sbs_per_block if isinstance(x,tuple) for sbs in [x[1]])
    if any(x=="HUFFMAN" for x in sbs_per_block):
        return False,{"why":"HUFFMAN-tokens-present"},[]
    if total_bits>12:
        return False,{"why":f"suffix-space-2^{total_bits}-over-budget"},[]
    # per-block combo lists
    block_opts=[]
    for x in sbs_per_block:
        if x is None: block_opts.append([None]); continue
        diss,sbs=x
        if not diss: block_opts.append([()]); continue
        block_opts.append(list(itertools.product(*[range(1<<b) for b in sbs])) if sbs else [()])
    ncomb=1
    for o in block_opts: ncomb*=len(o)
    if ncomb>4096:
        return False,{"why":f"combos-{ncomb}-over-budget"},[]
    # stream replay: raw blocks slice input, comp blocks reconstruct+compare
    def get_raw(b,name,si,countname):
        if b["modes"][si]==0: return bytes(b["payloads"][name])
        else:
            if b[countname]==0: return b""
            return bytes(b["payloads"].get(name+"_expanded",b""))
    for combo in itertools.product(*block_opts):
        out=bytearray(); recent=(1,1,1,1); out_off=0; ok=True; per_block=[]; events=[]
        for bi,b in enumerate(blocks):
            if b.get("type")=="raw":
                seg=bytes(data[out_off:out_off+b["decoded_size"]])
                # raw data must equal input slice (S2.2.a) — check via enc bytes? we trust walk; just advance
                events.append({"block":bi,"kind":"RAW","out_start":out_off,"out_len":b["decoded_size"]})
                out.extend(seg); out_off+=b["decoded_size"]; continue
            tok=get_raw(b,"tokens",1,"token_count"); ln=get_raw(b,"lengths",2,"length_count")
            lit=get_raw(b,"literals",0,"literal_count")
            diss,_=sbs_per_block[bi]
            suf=combo[bi]
            r,err=reconstruct_block(data,out_off,b["decoded_size"],tok,ln,lit,bytes(diss),suf,recent,out_off==0)
            if r is None: ok=False; break
            if r!=bytes(data[out_off:out_off+b["decoded_size"]]): ok=False; break
            # record events
            if out_off==0:
                events.append({"block":bi,"kind":"FIRST-BYTE","out_start":0,"out_len":1})
            for t in err["toks"]:
                # lit run precedes match; lit start = mstart - lit_run
                if t["lit_run"]>0:
                    events.append({"block":bi,"kind":"LIT","out_start":t["mstart"]-t["lit_run"],"out_len":t["lit_run"],"tok":t["i"]})
                events.append({"block":bi,"kind":"MATCH","out_start":t["mstart"],"out_len":t["mlen"]-t["clamped_skip"],"tok_full":t,
                               "tok_byte":f"0x{t['byte']:02x}","d":t["d"],"via":("new" if t["new"] else f"rep{t['rep']}"),
                               "sym":t["sym"],"suf":t["suf"],"mlen_nom":t["mlen"],"clamped":t["clamped_skip"]})
            recent=err["recent_out"]; out.extend(r); out_off+=b["decoded_size"]
            per_block.append({"block":bi,"suf":suf,"recent_out":recent,"ntok":len(err["toks"])})
        if ok and bytes(out)==bytes(data):
            return True,{"combo":combo,"per_block":per_block,"recent_final":recent,"ncomb_searched":ncomb},events
    return False,{"why":"no-exact-solution","ncomb":ncomb},[]
