#!/usr/bin/env python3
"""Full Huffman decode per S3.5-S3.8 hypotheses + end-to-end replay.
Tests: meta lengths + bitmap from lane0, Kraft (exact), canonical+reversed tables,
round-robin i%8, substream order L/T/N/D + suffix pass, no re-alignment.
Usage: huff_decode.py <file.lz> [<ref.bin>]
"""
import sys
from fractions import Fraction

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def reverse_bits(v, n):
    r=0
    for i in range(n):
        r=(r<<1)|((v>>i)&1)
    return r

def build_table(lengths, max_allowed=10):
    """Canonical Huffman per S3.7.b/d. Returns (table, max_len) or raises."""
    n=len(lengths)
    mx=max(lengths)
    if mx==0: raise ValueError("no non-zero lengths")
    if mx>max_allowed: raise ValueError(f"max_len {mx} > {max_allowed}")
    # Kraft per S3.7.c: sum 2^(10-len) == 1024
    s=sum(1<<(10-L) for L in lengths if L)
    if s!=1024: raise ValueError(f"Kraft {s} != 1024 (max={mx})")
    count=[0]*(mx+1)
    for L in lengths:
        if L: count[L]+=1
    first={}; code=0
    for ln in range(1,mx+1):
        code=(code+count[ln-1])<<1
        first[ln]=code
    nxt=dict(first)
    table=[None]*(1<<mx)
    for sym,L in enumerate(lengths):
        if not L: continue
        c=nxt[L]; nxt[L]+=1
        idx=reverse_bits(c,L)
        step=1<<L
        while idx < (1<<mx):
            table[idx]=(sym,L)
            idx+=step
    return table, mx

class Lanes:
    def __init__(self, lanebytes):
        self.L=lanebytes
        self.pos=[0]*8  # bit positions
    def read(self, lane, n):
        v=0
        for i in range(n):
            bp=self.pos[lane]
            if bp//8 >= len(self.L[lane]):
                raise ValueError(f"lane{lane} overrun at bit {bp} (have {len(self.L[lane])*8})")
            v |= (((self.L[lane][bp//8]>>(bp%8))&1)<<i)
            self.pos[lane]+=1
        return v
    def decode_one(self, lane, table, mx):
        # peek mx bits (zero-filled past lane end: real decoder over-reads into
        # following bytes per S3.4.a look-ahead; partition property makes fill moot),
        # lookup, consume only L; fail iff consumed bits exceed lane.
        save=self.pos[lane]
        cap=len(self.L[lane])*8
        idx=0
        for i in range(mx):
            bp=save+i
            if bp//8 < len(self.L[lane]):
                idx |= (((self.L[lane][bp//8]>>(bp%8))&1)<<i)
        ent=table[idx]
        if ent is None:
            raise ValueError(f"lane{lane} invalid code idx=0x{idx:x} mx={mx}")
        sym,L=ent
        if save+L > cap:
            raise ValueError(f"lane{lane} code overrun: need {save+L} have {cap}")
        self.pos[lane]=save+L
        return sym

def decode_huff_substream(lanes, count, name, verbose=True):
    # header from lane0
    meta=[lanes.read(0,3) for _ in range(11)]
    bitmap=lanes.read(0,32)
    if verbose: print(f"  [{name}] meta={meta} bitmap=0x{bitmap:08x} pop={bin(bitmap).count('1')}")
    if bitmap==0: raise ValueError("group_bitmap zero")
    # meta Kraft (exact Fraction == 1, and S3.7.c form)
    ks=sum(Fraction(1,1<<L) for L in meta if L)
    s10=sum(1<<(10-L) for L in meta if L)
    if verbose: print(f"  [{name}] meta Kraft={ks} sum10={s10} maxmeta={max(meta)}")
    mtable,mx=build_table(meta)
    used=8*bin(bitmap).count('1')
    # decode `used` lengths round-robin
    lens_vals=[]
    for j in range(used):
        lens_vals.append(lanes.decode_one(j%8, mtable, mx))
    if verbose: print(f"  [{name}] used={used} lens_vals range=({min(lens_vals)},{max(lens_vals)}) first16={lens_vals[:16]}")
    # scatter
    lengths=[0]*256
    vi=0
    for g in range(32):
        if (bitmap>>g)&1:
            for k in range(8):
                lengths[8*g+k]=lens_vals[vi]; vi+=1
    nz=sum(1 for x in lengths if x)
    if verbose: print(f"  [{name}] table: nonzero={nz} maxlen={max(lengths)}")
    table,mx2=build_table(lengths)
    syms=[]
    for i in range(count):
        syms.append(lanes.decode_one(i%8, table, mx2))
    if verbose: print(f"  [{name}] decoded {len(syms)} symbols, lane pos={lanes.pos}")
    return syms, meta, bitmap, lengths

def run(path, verbose=True):
    enc=open(path,'rb').read()
    e=len(enc); pos=0
    out=bytearray(); recent=[1,1,1,1]; blk=0
    while True:
        tag=enc[pos]
        if tag==0xFF:
            if verbose: print(f"END out={len(out)}")
            break
        if tag==0x00:
            rs=u32le(enc,pos+1); out+=enc[pos+5:pos+5+rs]
            pos+=5+rs; blk+=1; continue
        assert tag==0x01
        ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
        fpos=pos+fo
        flags=u16le(enc,fpos); tc=u16le(enc,fpos+2); lc=u16le(enc,fpos+4); litc=u16le(enc,fpos+6); dc=u16le(enc,fpos+8)
        ml,mt,mlen,md=flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7
        if verbose: print(f"blk{blk} ds={ds} modes={ml}{mt}{mlen}{md} t={tc} n={lc} l={litc} d={dc}")
        # lanes
        region=enc[pos+bo:pos+fo]
        if len(region)==0:
            if 2 in (ml,mt,mlen,md): raise ValueError("HUFFMAN with empty bitstream")
            lanebytes=[b""]*8
        else:
            ib=region[-1]>>3; idxs=max(4,(7*ib+12)//8); ps=len(region)-idxs
            fields=[]
            for i in range(7):
                v=0
                for bit in range(ib):
                    bp=i*ib+bit
                    v |= (((region[ps+bp//8]>>(bp%8))&1)<<bit)
                fields.append(v)
            starts=[0]
            for v in fields: starts.append(starts[-1]+v)
            lanebytes=[]
            for i in range(8):
                s=starts[i]; en=starts[i+1] if i<7 else ps
                lanebytes.append(bytes(region[s:en]))
            if verbose: print(f"  lanes={[len(x) for x in lanebytes]} ib={ib}")
        lanes=Lanes(lanebytes)
        # byte region cursor
        cur=pos+9
        def take_raw(cnt):
            nonlocal cur
            b=enc[cur:cur+cnt]; cur+=cnt; return b
        def take_repeat(cnt):
            nonlocal cur
            if cnt==0: return b""
            b=bytes([enc[cur]]*cnt); cur+=1; return b
        # decode order: literals, tokens, lengths, distances(symbols), then suffix pass
        lits=toks=lb=dsyms=None
        # literals
        if ml==0: lits=take_raw(litc)
        elif ml==1: lits=take_repeat(litc)
        else: lits,sym_meta,sym_bm,sym_lens=decode_huff_substream(lanes,litc,"literals",verbose); lits=bytes(lits)
        # tokens
        if mt==0: toks=take_raw(tc)
        elif mt==1: toks=take_repeat(tc)
        else: toks,_,_,_=decode_huff_substream(lanes,tc,"tokens",verbose); toks=bytes(toks)
        # lengths
        if mlen==0: lb=take_raw(lc)
        elif mlen==1: lb=take_repeat(lc)
        else: lb,_,_,_=decode_huff_substream(lanes,lc,"lengths",verbose); lb=bytes(lb)
        # distances symbols
        if md==0: dsyms=take_raw(dc)
        elif md==1: dsyms=take_repeat(dc)
        else: dsyms,_,_,_=decode_huff_substream(lanes,dc,"dist-syms",verbose); dsyms=bytes(dsyms)
        assert cur==pos+bo, f"byte cursor {cur-pos} != bo {bo}"
        # suffix pass (always from lanes when dc>0, regardless of distance mode)
        sbs=[(s>>3)&31 for s in dsyms]
        low3=[s&7 for s in dsyms]
        suffixes=[]
        for i,sb in enumerate(sbs):
            suffixes.append(lanes.read(i%8, sb))
        dists=[(8<<sb)+l3+8*suf-7 for sb,l3,suf in zip(sbs,low3,suffixes)]
        if verbose: print(f"  suffix total bits={sum(sbs)} lane pos after={lanes.pos} lane cap={[len(x)*8 for x in lanebytes]}")
        # replay
        start=len(out)
        litcur=0
        if len(out)==0:
            out.append(lits[0]); litcur=1
        lencur=0; distcur=0
        for t in toks:
            lit_short=(t>>6)&3; new_dist=(t>>5)&1
            if new_dist:
                len_short=t&31; lim=31
                d=dists[distcur]; distcur+=1; sel=4
            else:
                rep=(t>>3)&3; len_short=t&7; lim=7
                d=recent[rep]; sel=rep
            if lit_short==3:
                ex=lb[lencur]; lencur+=1
                if ex==255:
                    ex=lb[lencur]|(lb[lencur+1]<<8)|(lb[lencur+2]<<16)|(lb[lencur+3]<<24); lencur+=4
                lrun=3+ex
            else: lrun=lit_short
            if len_short==lim:
                ex=lb[lencur]; lencur+=1
                if ex==255:
                    ex=lb[lencur]|(lb[lencur+1]<<8)|(lb[lencur+2]<<16)|(lb[lencur+3]<<24); lencur+=4
                mcode=lim+ex
            else: mcode=len_short
            mlen_=mcode+2
            room=start+ds-len(out)
            out+=lits[litcur:litcur+min(lrun,room)]; litcur+=lrun
            room=start+ds-len(out)
            if d==0 or d>len(out): raise ValueError(f"bad d={d} outlen={len(out)}")
            for k in range(min(mlen_,room)):
                out.append(out[len(out)-d])
            for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
            recent[0]=d
        if verbose: print(f"  out {len(out)-start}/{ds} lit {litcur}/{litc} dist {distcur}/{dc} len {lencur}/{len(lb)}")
        assert len(out)-start==ds, "block size mismatch"
        assert litcur==litc and distcur==dc and lencur==len(lb), "count mismatch"
        pos+=fo+10; blk+=1
    return bytes(out)

if __name__=="__main__":
    out=run(sys.argv[1])
    if len(sys.argv)>2:
        ref=open(sys.argv[2],'rb').read()
        print(f"COMPARE: out={len(out)} ref={len(ref)} match={out==ref}")
        if out!=ref:
            for i,(a,b) in enumerate(zip(out,ref)):
                if a!=b: print(f"  first diff at {i}: {a:02x} vs {b:02x}"); break
