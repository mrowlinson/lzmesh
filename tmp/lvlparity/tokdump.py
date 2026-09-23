#!/usr/bin/env python3
"""tokdump — decode token short fields (+escapes when length_bytes RAW) for divergent cells.
spec basis (allowed docs/02 Part A): S3.2 cursor order, S3.9 token grammar, S3.10 escapes, S3.11 dist symbols.
single-compressed-block cells only; D-07 skipped (multi-block, levels agree anyway except E00).
"""
import struct

ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvlparity"
ENC=ROOT+"/enc"

def get_cmp0(b):
    assert b[0]==0x01, "not compressed"
    dec=struct.unpack_from('<I',b,1)[0]; bit=struct.unpack_from('<H',b,5)[0]; foot=struct.unpack_from('<H',b,7)[0]
    fl,tc,lc,lic,dc=struct.unpack_from('<HHHHH',b,foot)
    modes={"lit":fl&7,"tok":(fl>>3)&7,"len":(fl>>6)&7,"dis":(fl>>9)&7}
    return {"dec":dec,"bit":bit,"foot":foot,"flags":fl,"tc":tc,"lc":lc,"litc":lic,"dc":dc,"modes":modes}

def substream_bytes(b, blk):
    """return dict sub-> bytes (RAW: count bytes; REPEAT: 1 byte; HUFFMAN: None). byte region cursor."""
    start=9; end=blk["bit"]; cur=start
    out={}
    counts=[blk["litc"],blk["tc"],blk["lc"],blk["dc"]]
    modes=[blk["modes"]["lit"],blk["modes"]["tok"],blk["modes"]["len"],blk["modes"]["dis"]]
    names=["lit","tok","len","dis"]
    for nm,cnt,md in zip(names,counts,modes):
        if md==2: out[nm]=None
        elif md==1:
            if cnt==0: out[nm]=b""
            else: out[nm]=bytes(b[cur:cur+1]); cur+=1
        else:
            out[nm]=bytes(b[cur:cur+cnt]); cur+=cnt
    out["_cur_end"]=cur
    return out

def decode_tokens(tok_bytes, tok_mode, tc, len_bytes, len_mode):
    toks=[]
    if tok_mode==1:
        toks=[tok_bytes[0] if tok_bytes else 0]*tc
    elif tok_mode==0:
        toks=list(tok_bytes)
    else:
        return None, "tokens Huffman, no lane reader"
    # length cursor
    if len_mode==1:
        # repeat mode with escapes: value repeats; emulate infinite
        import itertools
        lstream=itertools.repeat(len_bytes[0] if len_bytes else 0)
        def nxt():
            return next(lstream)
        # u32 escape under REPEAT ambiguous; only single-byte path
        def nxt4(): return None
    elif len_mode==0:
        lraw=list(len_bytes); li=[0]
        def nxt():
            if li[0]>=len(lraw): return None
            v=lraw[li[0]]; li[0]+=1; return v
        def nxt4():
            if li[0]+4>len(lraw): return None
            v=struct.unpack('<I',bytes(lraw[li[0]:li[0]+4]))[0]; li[0]+=4; return v
    else:
        # Huffman lengths: can't resolve escapes; return shorts only
        rows=[]
        for t in toks:
            ls=t>>6; nd=(t>>5)&1
            if nd: rows.append({"t":f"{t:02x}","lit_short":ls,"new":1,"len_short":t&31,"limit":31,"esc":"?"})
            else: rows.append({"t":f"{t:02x}","lit_short":ls,"new":0,"rep":(t>>3)&3,"len_short":t&7,"limit":7,"esc":"?"})
        return rows, "lengths Huffman: shorts only, escapes unresolved"
    rows=[]
    for t in toks:
        ls=t>>6; nd=(t>>5)&1
        if nd: limit=31; lshort=t&31; rep=None
        else: limit=7; lshort=t&7; rep=(t>>3)&3
        # lit run
        if ls!=3: litrun=ls; litesc=None
        else:
            e=nxt()
            if e is None: litrun=None; litesc="TRUNC"
            elif e==255:
                u=nxt4(); litrun=(3+u) if u is not None else None; litesc=f"ff+u32={u}"
            else: litrun=3+e; litesc=f"+{e}"
        # match code
        if lshort!=limit: mcode=lshort; lenesc=None
        else:
            e=nxt()
            if e is None: mcode=None; lenesc="TRUNC"
            elif e==255:
                u=nxt4(); mcode=(limit+u) if u is not None else None; lenesc=f"ff+u32={u}"
            else: mcode=limit+e; lenesc=f"+{e}"
        mlen=(mcode+2) if mcode is not None else None
        rows.append({"t":f"{t:02x}","lit_short":ls,"lit_run":litrun,"litesc":litesc,"new":nd,
            "rep":rep,"len_short":lshort,"limit":limit,"mcode":mcode,"mlen":mlen,"lenesc":lenesc})
    return rows, "ok"

def dist_syms(dis_bytes, dis_mode, dc):
    if dis_mode==2: return None, "distances Huffman"
    if dis_mode==1:
        syms=[dis_bytes[0] if dis_bytes else 0]*dc
    else: syms=list(dis_bytes)
    rows=[]
    for s in syms:
        rows.append({"s":f"{s:02x}","suffix_bits":s>>3,"low3":s&7})
    return rows, "ok (suffix values in bit lanes, not decoded)"

def dump(cell, levels):
    print(f"===== {cell} =====")
    allrows={}
    for lv in levels:
        p=f"{ENC}/{cell}_{lv}.bin"
        b=open(p,'rb').read()
        if b[0]!=0x01:
            print(f"[{lv}] tag={b[0]:02x} (not compressed, skip)"); allrows[lv]=None; continue
        blk=get_cmp0(b)
        print(f"[{lv}] dec={blk['dec']} flags={blk['flags']:04x} modes={blk['modes']} tc={blk['tc']} lc={blk['lc']} litc={blk['litc']} dc={blk['dc']} bit={blk['bit']} foot={blk['foot']}")
        sub=substream_bytes(b,blk)
        if sub["_cur_end"]!=blk["bit"]:
            print(f"  WARN cursor end {sub['_cur_end']} != bit_off {blk['bit']}")
        toks,msg=decode_tokens(sub["tok"],blk["modes"]["tok"],blk["tc"],sub["len"],blk["modes"]["len"])
        print(f"  tokens: {msg}")
        if toks is not None:
            for i,r in enumerate(toks): print(f"    t{i}: {r}")
        allrows[lv]=toks
        ds,dm=dist_syms(sub["dis"],blk["modes"]["dis"],blk["dc"])
        print(f"  dists: {dm} {ds if ds is not None else ''}")
    # first-diff token index between E01 and E05 (if both decoded)
    a=allrows.get("E01"); e=allrows.get("E05")
    if a is not None and e is not None and isinstance(a,list) and isinstance(e,list):
        n=min(len(a),len(e)); fd=None
        for i in range(n):
            if a[i]!=e[i]: fd=i; break
        if fd is None and len(a)!=len(e): fd=n
        print(f"  FIRST_DIFF_TOK(E01 vs E05) = {fd} (ntok {len(a)} vs {len(e)})")
    print()

if __name__=="__main__":
    import sys
    out=ROOT+"/TOKDUMP.txt"
    import io
    buf=io.StringIO(); old=sys.stdout; sys.stdout=buf
    for cell,levels in [
        ("LIT-05",["E00","E01"]),
        ("C-06",["E01","E05"]),
        ("T-03",["E01","E05"]),
        ("T-04",["E01","E05"]),
        ("R-02",["E01","E05"]),
        ("R-03",["E01","E05"]),
        ("R-05",["E01","E05"]),
        ("R-10",["E01","E05"]),
        ("R-01",["E01","E05"]),
        ("T-12",["E01","E05"]),
    ]:
        try: dump(cell,levels)
        except Exception as ex: print(f"{cell} ERROR {ex}")
    sys.stdout=old
    open(out,"w").write(buf.getvalue())
    print(buf.getvalue()[:6000])
    print("...written",out)
