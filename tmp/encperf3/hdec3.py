#!/usr/bin/env python3
"""hdec3.py — own LZMESH block decoder (S3.3-S3.12 from allowed spec window).
No sibling reads. Proves replay byte-exact vs input.
usage: hdec3.py <enc.bin> <orig.bin>  -> replay check + token dump
   or: hdec3.py <enc.bin>  -> token dump only
"""
import sys, struct, collections

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def popcount(x): return bin(x).count("1")
def revbits(c,l):
    r=0
    for i in range(l): r=(r<<1)|((c>>i)&1)
    return r

class LaneReader:
    """LSB-first bit readers over payload, absolute bit_pos from region start.
    overread bytes come from full source (S3.4.a look-ahead)."""
    def __init__(self, region_payload, region_abs_off, full_src):
        self.pay = region_payload  # bytes, len payload_size
        self.psz = len(region_payload)
        self.abs_off = region_abs_off  # abs offset of region start in full_src
        self.src = full_src
        self.nsrc = len(full_src)
    def read(self, bit_pos, n):
        """read n bits LSB-first at absolute bit_pos, return (value, new_bit_pos).
        bit_pos is absolute from region start. Checks S3.4.b (bit_pos<=psz*8)."""
        if n==0: return 0, bit_pos
        if bit_pos > self.psz*8:
            raise ValueError(f"lane past payload {bit_pos} > {self.psz*8}")
        # byte offset of first bit
        val=0
        for i in range(n):
            bpos = bit_pos+i
            byte_idx = bpos//8
            bit_in = bpos%8
            abs_byte = self.abs_off + byte_idx
            if byte_idx < self.psz:
                by = self.pay[byte_idx]
            else:
                # overread into index/footer/next: from full src if available (S3.4.a)
                if abs_byte < self.nsrc:
                    by = self.src[abs_byte]
                else:
                    raise ValueError("overread past src end")
            bit = (by>>bit_in)&1
            val |= (bit<<i)
        return val, bit_pos+n

def build_huff(lengths):
    """lengths: list len N. returns (table, max_len). table size 1<<max_len, entries (sym<<8)|L."""
    if not lengths: raise ValueError("empty lengths")
    ml = max(lengths)
    if ml==0: raise ValueError("no non-zero lengths")
    if ml>10: raise ValueError(f"max_len {ml} >10")
    s = sum(1<<(10-L) for L in lengths if L)
    if s!=1024: raise ValueError(f"Kraft {s} !=1024")
    cnt=[0]*11
    for L in lengths:
        if L: cnt[L]+=1
    # first_code, count[0]=0
    first=[0]*11
    code=0
    for ln in range(1,11):
        prev = cnt[ln-1] if ln-1>=1 else 0
        code=(code+prev)<<1
        first[ln]=code
    nxt=list(first)
    SZ=1<<ml
    tab=[None]*SZ
    N=len(lengths)
    for sym in range(N):
        L=lengths[sym]
        if not L: continue
        C=nxt[L]; nxt[L]+=1
        idx=revbits(C,L)
        e=(sym<<8)|L
        while idx<SZ:
            tab[idx]=e
            idx+=1<<L
    if any(t is None for t in tab):
        raise ValueError("incomplete table fill")
    return tab, ml

def decode_one(lr, bitpos, lane_idx, tab, ml):
    """peek ml bits, index, consume L, return (sym, new_bitpos_for_lane)."""
    bp = bitpos[lane_idx]
    v, _ = lr.read(bp, ml)
    e = tab[v]
    L = e & 0xFF; sym = e >> 8
    _, nbp = lr.read(bp, L)
    bitpos[lane_idx]=nbp
    return sym

def decode_huffman_substream(lr, bitpos, count):
    """Full S3.8: headers from lane0, lengths round-robin, symbols round-robin.
    bitpos: list of 8 absolute bit offsets (mutated). returns list of count symbols."""
    # 11x3 from lane0
    meta=[]
    for _ in range(11):
        v, nbp = lr.read(bitpos[0],3); bitpos[0]=nbp; meta.append(v)
    # 32-bit group bitmap from lane0
    gb, nbp = lr.read(bitpos[0],32); bitpos[0]=nbp
    if gb==0: raise ValueError("group_bitmap 0")
    mtab, mml = build_huff(meta)
    used = 8*popcount(gb)
    # used lengths round-robin
    lens_seq=[]
    for i in range(used):
        li=i%8
        s=decode_one(lr,bitpos,li,mtab,mml)
        if s>10: raise ValueError(f"meta sym {s} >10")
        lens_seq.append(s)
    # scatter
    lengths=[0]*256
    p=0
    for g in range(32):
        if (gb>>g)&1:
            for k in range(8):
                lengths[8*g+k]=lens_seq[p]; p+=1
    tab, ml = build_huff(lengths)
    out=[]
    for i in range(count):
        li=i%8
        s=decode_one(lr,bitpos,li,tab,ml)
        out.append(s)
    return out

def parse_block(src, bstart):
    """Return dict with header/footer/regions. Assumes tag==0x01 and fits."""
    ds=u32le(src,bstart+1); bo=u16le(src,bstart+5); fo=u16le(src,bstart+7)
    bl=fo+10
    fpos=bstart+fo
    fl=u16le(src,fpos); tc=u16le(src,fpos+2); lc=u16le(src,fpos+4)
    lic=u16le(src,fpos+6); dc=u16le(src,fpos+8)
    ml=fl&7; mt=(fl>>3)&7; mlen=(fl>>6)&7; md=(fl>>9)&7
    byreg=src[bstart+9:bstart+bo]
    region=src[bstart+bo:bstart+fo]
    return dict(ds=ds,bo=bo,fo=fo,bl=bl,fl=fl,tc=tc,lc=lc,lic=lic,dc=dc,
        modes=(ml,mt,mlen,md),byreg=byreg,region=region)

def setup_lanes(src, bstart, region):
    """Returns (lr, bitpos, lane_len) or (None,None,None) if region empty."""
    if len(region)==0:
        return None,None,None
    rs=len(region)
    ib=region[-1]>>3
    if not (1<=ib<=23): raise ValueError(f"index_bits {ib}")
    isize=max(4,(7*ib+12)//8)
    if rs<=isize: raise ValueError("region<=index")
    psz=rs-isize
    idx=region[psz:psz+isize]
    # little-endian int
    iv=int.from_bytes(idx,'little')
    lens=[]
    for i in range(7):
        lens.append((iv>>(i*ib))&((1<<ib)-1) if ib>0 else 0)
    s=sum(lens)
    if s>psz: raise ValueError(f"lane sum {s} > psz {psz}")
    lens.append(psz-s)
    starts=[]
    acc=0
    for i in range(8):
        starts.append(acc); acc+=lens[i]
    # bitpos absolute from region start
    bitpos=[st*8 for st in starts]
    # payload
    pay=region[:psz]
    abs_off=bstart  # placeholder; caller passes real region abs off
    # lr needs region abs off: bstart+bo
    return (ib,isize,psz,lens,starts,bitpos,pay)

def decode_block_symbols(src, bstart):
    """Decode 4 symbol streams + distance suffixes. Returns dict with
    lits,toks,lb,dis_syms,dis (u32 list), bitpos_end, lane info."""
    P=parse_block(src,bstart)
    ds,bo,fo,fl,tc,lc,lic,dc=P['ds'],P['bo'],P['fo'],P['fl'],P['tc'],P['lc'],P['lic'],P['dc']
    ml,mt,mlen,md=P['modes']
    modes=[ml,mt,mlen,md]; counts=[lic,tc,lc,dc]
    byreg=P['byreg']; region=P['region']
    # lanes
    if len(region)==0:
        lr=None; bitpos=None; laneinfo=None
        if 2 in modes: raise ValueError("HUFFMAN with empty bitstream")
    else:
        ib,isize,psz,lens,starts,bitpos,pay=setup_lanes(src,bstart,region)
        abs_reg=bstart+bo
        lr=LaneReader(pay,abs_reg,src)
        laneinfo=dict(ib=ib,isize=isize,psz=psz,lens=lens,starts=starts)
    # byte cursor
    cur=0
    lits=toks=None; lb=None; dsym=None
    # decode in order 0..3
    outs=[None]*4
    for si in range(4):
        m=modes[si]; c=counts[si]
        if c==0:
            outs[si]=[]
            continue
        if m==0: # RAW
            if cur+c>len(byreg): raise ValueError(f"RAW overrun si={si}")
            outs[si]=list(byreg[cur:cur+c]); cur+=c
        elif m==1: # REPEAT
            if cur+1>len(byreg): raise ValueError("REPEAT overrun")
            v=byreg[cur]; cur+=1
            outs[si]=[v]*c
        elif m==2:
            if lr is None: raise ValueError("HUFFMAN no lanes")
            outs[si]=decode_huffman_substream(lr,bitpos,c)
        else:
            raise ValueError(f"bad mode {m}")
    lits,toks,lb,dsym=outs
    # distance suffix pass
    dis=[]
    if dc>0:
        # need suffix bits for each distance with sb>0, lane j%8
        # if lr is None (empty bitstream): all sb must be 0? check
        for j,sb in enumerate(dsym):
            sbi=(sb>>3)&31; low3=sb&7
            if sbi==0:
                suf=0
            else:
                if lr is None: raise ValueError("suffix needs lanes")
                lj=j%8
                v,nbp=lr.read(bitpos[lj],sbi); bitpos[lj]=nbp
                suf=v
            d=(8<<sbi)+low3+8*suf-7
            dis.append(d)
    return dict(P=P,lits=lits,toks=toks,lb=lb,dsym=dsym,dis=dis,
        bitpos=bitpos,laneinfo=laneinfo,byte_used=cur,byte_total=len(byreg))

def replay_stream(src):
    """Full stream replay. Returns (out_bytes, blocks_info, log_lines)."""
    n=len(src); pos=0; bi=0
    out=bytearray()
    recent=[1,1,1,1]
    infos=[]
    logs=[]
    while True:
        if pos>=n: logs.append("TRUNC"); break
        tag=src[pos]
        if tag==0xFF:
            logs.append(f"END pos={pos}")
            pos+=1
            break
        elif tag==0x00:
            ds=u32le(src,pos+1)
            data=src[pos+5:pos+5+ds]
            if len(data)<ds: raise ValueError("raw trunc")
            out.extend(data)
            infos.append(dict(kind="RAW",pos=pos,ds=ds,bl=5+ds))
            pos+=5+ds; bi+=1
        elif tag==0x01:
            D=decode_block_symbols(src,pos)
            P=D['P']; ds=P['ds']; bl=P['bl']
            lits=D['lits']; toks=D['toks']; lb=D['lb']; dis=D['dis']
            # replay tokens
            bstart_out=len(out)
            lit_cur=0; lb_cur=0; dis_cur=0
            # first-byte rule
            if len(out)==0:
                if len(lits)==0: raise ValueError("first block lit0")
                out.append(lits[0]); lit_cur=1
            # length cursor helper
            def dec_len(short,esc):
                nonlocal lb_cur
                if short!=esc: return short
                if lb_cur>=len(lb): raise ValueError("len overrun")
                e=lb[lb_cur]; lb_cur+=1
                if e==255:
                    if lb_cur+4>len(lb): raise ValueError("len32 overrun")
                    v=lb[lb_cur]|(lb[lb_cur+1]<<8)|(lb[lb_cur+2]<<16)|(lb[lb_cur+3]<<24)
                    lb_cur+=4; e=v
                return esc+e
            for ti,t in enumerate(toks):
                lr_s=(t>>6)&3; nd=(t>>5)&1
                if nd==0:
                    rep=(t>>3)&3; ls=t&7; lim=7
                else:
                    rep=None; ls=t&31; lim=31
                lrun=dec_len(lr_s,3)
                mcode=dec_len(ls,lim)
                mlen=mcode+2
                # distance + recent update
                if nd:
                    if dis_cur>=len(dis): raise ValueError("dis overrun")
                    d=dis[dis_cur]; dis_cur+=1
                    sel=4
                else:
                    d=recent[rep]; sel=rep
                # move-to-front
                for j in range(min(sel,3),0,-1):
                    recent[j]=recent[j-1]
                recent[0]=d
                # emit literals (clamped to block ds)
                rem_block=ds-(len(out)-bstart_out)
                # literal copy
                take=min(lrun,len(lits)-lit_cur,rem_block)
                # C15: literal copy would exceed literal_count -> reject; here just take
                for k in range(take):
                    out.append(lits[lit_cur]); lit_cur+=1
                rem_block=ds-(len(out)-bstart_out)
                # match copy byte-by-byte forward, clamped
                # C13: d==0 or d>total_written
                if d==0 or d>len(out):
                    raise ValueError(f"C13 d={d} written={len(out)}")
                take_m=min(mlen,rem_block)
                for k in range(take_m):
                    out.append(out[len(out)-d])
                # if block filled exactly and tokens remain -> C21 (but terminator overshoot clamped, so continue?)
                # we continue; overshoot beyond ds is dropped (clamp)
            infos.append(dict(kind="COMP",pos=pos,ds=ds,bl=bl,D=D,recent_after=list(recent)))
            pos+=bl; bi+=1
        else:
            raise ValueError(f"badtag 0x{tag:02x}")
        if bi>5000: raise ValueError("too many blocks")
    return bytes(out), infos, logs

def dump_tokens(src):
    """Per-block token table with (lr, d, len) decoded values + raw bytes."""
    out, infos, logs = replay_stream(src)
    lines=[]
    # re-walk with details: need per-token decoded values; redo with tracking
    # simpler: re-decode each COMP block and expand tokens with same logic, recording
    n=len(src); pos=0; bi=0; recent=[1,1,1,1]; gwritten=0
    # need global out for distances? distances independent; replay for recent only needs token order
    # do full replay tracking
    out2=bytearray()
    while True:
        tag=src[pos] if pos<len(src) else None
        if tag==0xFF or tag is None: break
        if tag==0x00:
            ds=u32le(src,pos+1); out2.extend(src[pos+5:pos+5+ds]); pos+=5+ds; bi+=1; continue
        # COMP
        D=decode_block_symbols(src,pos); P=D['P']; ds=P['ds']; bl=P['bl']
        lits,toks,lb,dis=D['lits'],D['toks'],D['lb'],D['dis']
        lines.append(f"blk{bi} pos={pos} ds={ds} bl={bl} f=0x{P['fl']:04x} modes={P['modes']} tok={P['tc']} len={P['lc']} lit={P['lic']} dis={P['dc']}")
        lit_cur=0; lb_cur=0; dis_cur=0
        bstart=len(out2)
        if len(out2)==0:
            out2.append(lits[0]); lit_cur=1
        def dec_len2(short,esc):
            nonlocal lb_cur
            if short!=esc: return (short,None)
            e=lb[lb_cur]; lb_cur+=1
            if e==255:
                v=lb[lb_cur]|(lb[lb_cur+1]<<8)|(lb[lb_cur+2]<<16)|(lb[lb_cur+3]<<24)
                lb_cur+=4; e=v
            return (esc+e,e)
        for ti,t in enumerate(toks):
            lr_s=(t>>6)&3; nd=(t>>5)&1
            if nd==0: rep=(t>>3)&3; ls=t&7; lim=7
            else: rep=None; ls=t&31; lim=31
            lrun,_=dec_len2(lr_s,3); mcode,_=dec_len2(ls,lim); mlen=mcode+2
            if nd:
                d=dis[dis_cur]; dis_cur+=1; sel=4; dsrc=f"ND[{dis_cur-1}]"
            else:
                d=recent[rep]; sel=rep; dsrc=f"rep{rep}"
            for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
            recent[0]=d
            # emit (clamped)
            rem=ds-(len(out2)-bstart)
            take=min(lrun,len(lits)-lit_cur,rem)
            for k in range(take): out2.append(lits[lit_cur]); lit_cur+=1
            rem=ds-(len(out2)-bstart)
            take_m=min(mlen,rem)
            # C13 check lenient for dump
            for k in range(take_m):
                if d>len(out2): break
                out2.append(out2[len(out2)-d])
            lines.append(f"  t{ti} raw=0x{t:02x} lr={lrun} {dsrc} d={d} len={mlen} nd={nd}")
        pos+=bl; bi+=1
    return out, lines

if __name__=="__main__":
    enc=open(sys.argv[1],'rb').read()
    try:
        out, lines = dump_tokens(enc)
    except Exception as e:
        print(f"DECODE_FAIL {e}"); sys.exit(1)
    for ln in lines[:2000]:
        print(ln)
    if len(sys.argv)>=3:
        orig=open(sys.argv[2],'rb').read()
        print(f"replay_match={out==orig} out={len(out)} orig={len(orig)}")
        if out!=orig:
            for i,(a,b) in enumerate(zip(out,orig)):
                if a!=b:
                    print(f"first_mismatch @{i} got={a} want={b}"); break
            if len(out)!=len(orig):
                print(f"len_diff out={len(out)} orig={len(orig)}")
