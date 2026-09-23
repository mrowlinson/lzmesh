import os, struct, subprocess, math
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc3"
def r32up(n):
    return ((n+31)//32)*32 if n>0 else 0
def scratch(tc,dc,lc,litc):
    return r32up(4*dc)+r32up(dc)+r32up(lc)+r32up(litc)+r32up(tc)+2576
def pred(tc,dc,lc,litc):
    return "REJECT" if scratch(tc,dc,lc,litc)>65536 else "ACCEPT"
def len_extra_bytes(V,E):
    if V<E: return b""
    # V>=E needs escape; short=E
    extra=V-E
    if extra<255: return struct.pack("B",extra)
    else: return b"\xff"+struct.pack("<I",extra)
def tok_byte(R,L,new_dist,rep=0):
    mc=L-2
    if R<=2: ls=R
    else: ls=3
    if new_dist:
        if mc<=30: lsh=mc
        else: lsh=31
        return (ls<<6)|(1<<5)|lsh, ls, lsh
    else:
        if mc<=6: lsh=mc
        else: lsh=7
        return (ls<<6)|(0<<5)|(rep<<3)|lsh, ls, lsh
def dist_sym(d):
    v=d+7
    sb=math.floor(math.log2(v))-3
    low3=v&7
    suf=((v>>3)&((1<<sb)-1)) if sb>0 else 0
    return (sb<<3)|low3, sb, suf
def build_block(tokens, lit_mode=1, tok_mode=None, len_mode=0, dist_mode=0, bitstream=b"", lit_byte=0x41):
    # tokens: list of dict R,L,new_dist,rep,d
    tc=len(tokens)
    Rs=[t["R"] for t in tokens]
    litc=1+sum(Rs)
    # length bytes + token bytes + dist syms
    tok_bytes=bytearray()
    len_bytes=bytearray()
    dist_syms=bytearray()
    for t in tokens:
        R,L,nd,rep,d=t["R"],t["L"],t["new_dist"],t.get("rep",0),t.get("d",1)
        tb,ls,lsh=tok_byte(R,L,nd,rep)
        tok_bytes.append(tb)
        # lit extra
        if R>=3:
            # lit escape E=3, V=R
            len_bytes+=len_extra_bytes(R,3)
        # len extra
        mc=L-2
        E=31 if nd else 7
        if mc>=E:
            len_bytes+=len_extra_bytes(mc,E)
        if nd:
            s,_,_=dist_sym(d)
            dist_syms.append(s)
    lc=len(len_bytes)
    dc=len(dist_syms)
    # modes default
    if tok_mode is None:
        # REPEAT if all same and tc>0 else RAW
        tok_mode=1 if tc>0 and len(set(tok_bytes))==1 else 0
    if dc==0:
        dist_mode=0
    # byte region
    br=bytearray()
    if litc==0:
        pass
    else:
        if lit_mode==1: br.append(lit_byte)
        elif lit_mode==0: br+=bytes([lit_byte])*litc
        else: raise ValueError("lit huff not here")
    if tc==0: pass
    else:
        if tok_mode==1: br.append(tok_bytes[0])
        elif tok_mode==0: br+=tok_bytes
        else: raise ValueError("tok huff")
    if lc==0: pass
    else:
        if len_mode==0: br+=len_bytes
        elif len_mode==1:
            assert len(set(len_bytes))==1
            br.append(len_bytes[0])
        else: raise ValueError
    if dc==0: pass
    else:
        if dist_mode==0: br+=dist_syms
        elif dist_mode==1:
            assert len(set(dist_syms))==1
            br.append(dist_syms[0])
        else: raise ValueError
    ds=1+sum(t["R"]+t["L"] for t in tokens)
    bsoff=9+len(br)
    foff=bsoff+len(bitstream)
    flags=(lit_mode&7)|((tok_mode&7)<<3)|((len_mode&7)<<6)|((dist_mode&7)<<9)
    hdr=struct.pack("B",0x01)+struct.pack("<I",ds)+struct.pack("<H",bsoff)+struct.pack("<H",foff)
    footer=struct.pack("<HHHHH",flags,tc,lc,litc & 0xFFFF if litc<=0xFFFF else (_ for _ in ()).throw(ValueError(f"litc {litc} >65535")),dc)
    blk=hdr+bytes(br)+bitstream+footer
    stream=blk+b"\xff"
    return {"blk":blk,"stream":stream,"ds":ds,"tc":tc,"dc":dc,"lc":lc,"litc":litc,"tok":bytes(tok_bytes),"len":bytes(len_bytes),"dist":bytes(dist_syms),"br":bytes(br),"bs":bitstream,"bsoff":bsoff,"foff":foff,"flags":flags}
def suffix_bs_1(suffix,sb):
    # minimal: payload 1 byte, lane0 len1 rest0, index_bits1
    # payload byte = suffix bits LSB-first in low sb bits
    assert 0<=sb<=7
    payload=bytes([suffix & 0xFF])
    # index: 4 bytes [0x01,0,0,0x08] for lane0=1
    index=bytes([0x01,0x00,0x00,0x08])
    return payload+index
def write_cell(name, tokens, **kw):
    info=build_block(tokens,**kw)
    p=os.path.join(D,name+".bin")
    open(p,"wb").write(info["stream"])
    tot=scratch(info["tc"],info["dc"],info["lc"],info["litc"])
    pr=pred(info["tc"],info["dc"],info["lc"],info["litc"])
    return info,tot,pr,p
cells=[]
# (a) rep0 R62815/62816 L16 tc1 dc0
for R in (62815,62816):
    cells.append((f"a_rep0_R{R}", [{"R":R,"L":16,"new_dist":0,"rep":0}], {"lit_mode":1,"tok_mode":1,"len_mode":0,"dist_mode":0}))
# (b) new_dist d103 sb>0 R62815/62816 L16
for R in (62815,62816):
    s,sb,suf=dist_sym(103)
    bs=suffix_bs_1(suf,sb)
    cells.append((f"b_d103_R{R}", [{"R":R,"L":16,"new_dist":1,"d":103}], {"lit_mode":1,"tok_mode":1,"len_mode":0,"dist_mode":0,"bitstream":bs}))
# (c1) 4tok first3 R0 L2, last huge L16
for R in (62815,62816):
    toks=[{"R":0,"L":2,"new_dist":1,"d":1}]*3+[{"R":R,"L":16,"new_dist":1,"d":1}]
    # copy dicts
    toks=[dict(t) for t in toks]
    cells.append((f"c1_4tok_R{R}", toks, {"lit_mode":1,"tok_mode":0,"len_mode":0,"dist_mode":0}))
# (c2) 4tok first3 R500 L2, last huge L16
for R in (62815,62816):
    toks=[{"R":500,"L":2,"new_dist":1,"d":1} for _ in range(3)]+[{"R":R,"L":16,"new_dist":1,"d":1}]
    cells.append((f"c2_4tok500_R{R}", toks, {"lit_mode":1,"tok_mode":0,"len_mode":0,"dist_mode":0}))
# (e) 2tok huge first vs last, minimal R0L2
for R in (62815,62816):
    cells.append((f"e_first_R{R}", [{"R":R,"L":16,"new_dist":1,"d":1},{"R":0,"L":2,"new_dist":1,"d":1}], {"lit_mode":1,"tok_mode":0,"len_mode":0,"dist_mode":0}))
for R in (62815,62816):
    cells.append((f"e_last_R{R}", [{"R":0,"L":2,"new_dist":1,"d":1},{"R":R,"L":16,"new_dist":1,"d":1}], {"lit_mode":1,"tok_mode":0,"len_mode":0,"dist_mode":0}))
# write PREDICTED
pred_lines=[]
infos={}
for name,toks,kw in cells:
    info,tot,pr,p=write_cell(name,toks,**kw)
    infos[name]=(info,tot,pr)
    pred_lines.append(f"{name}: tc={info['tc']} dc={info['dc']} lc={info['lc']} litc={info['litc']} ds={info['ds']} tot={tot} PRED={pr} tok={info['tok'].hex()} foff={info['foff']} bsoff={info['bsoff']} flags={info['flags']:04x}")
open(os.path.join(D,"PREDICTED.txt"),"w").write("\n".join(pred_lines)+"\n")
print("\n".join(pred_lines))
