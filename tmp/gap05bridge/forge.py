# forge.py — own block crafter. LSB-first lanes, canonical Huffman, 8-lane index.
import struct, json, sys, os, math
def rev(v,n):
    r=0
    for i in range(n): r|=((v>>i)&1)<<(n-1-i)
    return r
def kraft(lengths):
    return sum(1<<(10-L) for L in lengths.values() if L)
def canon(lengths):
    # lengths: sym->len. returns sym->(code,len), maxlen. Kraft must be 1024.
    maxl=max([L for L in lengths.values() if L]+[0])
    cnt=[0]*(maxl+1)
    for L in lengths.values():
        if L: cnt[L]+=1
    code=0; first={}
    for l in range(1,maxl+1):
        code=(code+cnt[l-1])<<1
        first[l]=code
    nxt=dict(first)
    out={}
    for s in sorted(lengths):
        L=lengths[s]
        if L:
            out[s]=(nxt[L],L); nxt[L]+=1
    return out,maxl
class Lanes:
    def __init__(self): self.b=[[] for _ in range(8)]  # bits LSB-first lists
    def w(self,lane,val,n):
        for i in range(n): self.b[lane].append((val>>i)&1)
    def w_code(self,lane,code,length):
        # write reversed code LSB-first
        self.w(lane,rev(code,length),length)
    def flush(self):
        bl=[]
        for lane in self.b:
            n=len(lane); nb=(n+7)//8
            bs=bytearray(nb)
            for i,bit in enumerate(lane):
                if bit: bs[i//8]|=(1<<(i%8))
            bl.append(bytes(bs))
        return bl
def build_index(laneb):
    lens=[len(x) for x in laneb]
    mx=max(lens)
    ib=math.floor(math.log2(mx))+1 if mx>0 else 1
    if ib<1: ib=1
    if ib>23: raise ValueError("ib>23")
    idxsz=max(4,(7*ib+12)//8)
    # pack 7 fields LSB-first
    tot=idxsz*8
    acc=0
    for i in range(7):
        acc|=(lens[i]<<(i*ib))
    idx=bytearray(idxsz)
    for i in range(idxsz):
        idx[i]=(acc>>(i*8))&0xFF
    idx[-1]|=(ib<<3)
    payload=b"".join(laneb)
    return payload+bytes(idx),ib,idxsz,lens
def dist_sym_suffix(d):
    v=d+7; sb=math.floor(math.log2(v))-3
    low3=v&7; suffix=(v>>3)&((1<<sb)-1) if sb>0 else 0
    sym=(sb<<3)|low3
    return sym,sb,suffix
def dist_from(sym,suffix):
    sb=sym>>3; low3=sym&7
    return (8<<sb)+low3+8*suffix-7
def decode_len_sim(short,esc,lens,curs):
    if short!=esc: return short,curs
    e=lens[curs]; curs+=1
    if e==255:
        e=struct.unpack_from("<I",bytes(lens),curs)[0]; curs+=4
    return esc+e,curs
def replay(lits,toks,lens_bytes,dists,dsuff):
    # dists: list of sym; dsuff: list of suffix vals aligned
    recent=[1,1,1,1]; out=bytearray(); lc=0; lenc=0; di=0
    out.append(lits[0]); lc=1
    for tok in toks:
        lit_short=(tok>>6)&3; newd=(tok>>5)&1
        if newd: lim=31; len_short=tok&0x1F; sel=4
        else: lim=7; rep=(tok>>3)&3; len_short=tok&7; sel=rep
        lr,lenc=decode_len_sim(lit_short,3,lens_bytes,lenc)
        for _ in range(lr): out.append(lits[lc]); lc+=1
        mc,lenc=decode_len_sim(len_short,lim,lens_bytes,lenc)
        ml=mc+2
        if newd: d=dist_from(dists[di],dsuff[di]); di+=1
        else: d=recent[sel]
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
        for _ in range(ml): out.append(out[len(out)-d])
    return bytes(out),lc,lenc,di
def write_huff_substream(lanes, syms, main_lengths, meta_lengths, groups):
    # groups: sorted list of g with bitmap bit set. main_lengths: 256-list.
    # step: meta 11x3 to lane0
    for m in range(11): lanes.w(0,meta_lengths[m],3)
    bmp=0
    for g in groups: bmp|=(1<<g)
    lanes.w(0,bmp,32)
    # meta table
    md={s:meta_lengths[s] for s in range(11)}
    assert kraft(md)==1024, f"meta kraft {kraft(md)}"
    mc,_=canon(md)
    # packed lengths round-robin from lane0
    packed=[]
    for g in groups:
        for s in range(8*g,8*g+8): packed.append(main_lengths[s])
    for j,v in enumerate(packed):
        c,l=mc[v]; lanes.w_code(j%8,c,l)
    # main table
    mld={s:main_lengths[s] for s in range(256)}
    assert kraft(mld)==1024, f"main kraft {kraft(mld)}"
    mcc,_=canon(mld)
    for i,s in enumerate(syms):
        c,l=mcc[s]; lanes.w_code(i%8,c,l)
    return bmp
def assemble(tag_ds, bit_off, foot_off, byteregion, bitstream, flags, tc,lc,litc,dc):
    h=struct.pack("<BIHH",0x01,tag_ds,bit_off,foot_off)
    f=struct.pack("<HHHHH",flags,tc,lc,litc,dc)
    blk=h+byteregion+bitstream+f
    assert len(h)==9
    return blk+b"\xff"
