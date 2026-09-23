#!/usr/bin/env python3
"""huff parse: lane index + bit readers + canonical huffman + header parse. terse."""
import struct
from fractions import Fraction

def reverse_bits(v, n):
    r=0
    for i in range(n):
        r=(r<<1)|((v>>i)&1)
    return r

def kraft_sum_1024(lens):
    s=sum((1<<(10-L)) for L in lens if L)
    return s  # expect 1024

def build_canonical(lens, max_allowed=10):
    """lens: list len N. returns (ok, err, max_len, table, first_code, next_code)
    table: list size 1<<max_len of (sym<<8)|L, or None if fail."""
    n=len(lens)
    mx=max(lens) if any(lens) else 0
    if mx>max_allowed: return False,f"maxlen {mx}>10",mx,None,None,None
    if all(L==0 for L in lens): return False,"all zero",mx,None,None,None
    ks=kraft_sum_1024(lens)
    if ks!=1024: return False,f"kraft {ks}!=1024",mx,None,None,None
    cnt=[0]*(mx+1)
    for L in lens:
        if L: cnt[L]+=1
    first=[0]*(mx+1); code=0
    for ln in range(1,mx+1):
        code=(code+cnt[ln-1])<<1
        first[ln]=code
    nxt=list(first)
    size=1<<mx
    table=[None]*size
    for sym,L in enumerate(lens):
        if not L: continue
        c=nxt[L]; nxt[L]+=1
        idx=reverse_bits(c,L)
        step=1<<L
        ent=(sym<<8)|L
        j=idx
        while j<size:
            table[j]=ent
            j+=step
    # all filled? complete table => yes
    if any(e is None for e in table):
        return False,"table holes despite kraft ok",mx,None,None,None
    return True,"",mx,table,first,nxt

class Lane:
    def __init__(self, data: bytes):
        self.b=data; self.pos=0  # bit pos
    def bits_left(self): return len(self.b)*8-self.pos
    def peek(self, n):
        v=0
        for i in range(n):
            p=self.pos+i
            byte=p//8; bit=p%8
            if byte>=len(self.b):
                # beyond lane: treat as 0? spec says refill must fail if past payload*8
                # for parse, return None to signal overrun
                return None
            v|=((self.b[byte]>>bit)&1)<<i
        return v
    def read(self, n):
        v=self.peek(n)
        if v is None: return None
        self.pos+=n
        return v

def parse_lanes(region: bytes, trailing: bytes = b""):
    """region: bitstream[] bytes. trailing: bytes following region (footer+). needed for S3.3.f u32 loads.
    returns (ok, err, info)."""
    rs=len(region)
    if rs==0: return False,"empty region",None
    ib=region[-1]>>3
    if not (1<=ib<=23): return False,f"index_bits {ib} out of 1..23",None
    idx_size=max(4,(7*ib+12)//8)
    if rs<=idx_size: return False,f"rs {rs} <= idx_size {idx_size}",None
    ps=rs-idx_size
    idx=region[ps:]
    full_idx=idx+trailing  # for u32 loads spilling into footer (S3.3.f)
    # unpack 7 fields LSB-first
    lens=[]
    for i in range(7):
        bit_off=i*ib
        byte_off=bit_off//8
        shift=bit_off%8
        # load u32le at payload_size+(byte_off) within whole remaining src (S3.3.f/S3.4.a)
        if byte_off+4>len(full_idx):
            return False,f"field {i} load overrun idx_size {idx_size} trailing {len(trailing)}",None
        v=struct.unpack_from("<I",full_idx,byte_off)[0]
        v=(v>>shift)&((1<<ib)-1 if ib<32 else 0xFFFFFFFF)
        lens.append(v)
    s=sum(lens)
    if s>ps: return False,f"lane sum {s} > payload {ps}",None
    lane7=ps-s
    lens.append(lane7)
    # slice payload
    payload=region[:ps]
    lanes=[]; off=0
    for L in lens:
        lanes.append(payload[off:off+L])
        off+=L
    starts=[]; acc=0
    for L in lens:
        starts.append(acc); acc+=L
    return True,"",{"index_bits":ib,"index_size":idx_size,"payload_size":ps,"lane_lens":lens,"lane_bytes":lanes,"lane_starts":starts}

def decode_symbols_roundrobin(lanes_bits, table, max_len, count):
    """lanes_bits: list[8] of Lane objects (stateful). decode count symbols, i->lane i%8.
    returns (ok, err, syms)."""
    syms=[]
    for i in range(count):
        lane=lanes_bits[i%8]
        v=lane.peek(max_len)
        if v is None: return False,f"lane {i%8} overrun at sym {i}",syms
        ent=table[v]
        # ent should not be None (complete table)
        L=ent&0xFF; sym=(ent>>8)&0xFF
        # consume L bits
        lane.pos+=L
        syms.append(sym)
    return True,"",syms

def parse_huff_substream(lanes_bits, count, name=""):
    """parse one HUFF header + lengths + payload symbols from stateful lanes.
    lanes_bits: list[8] Lane. count: expected payload symbols.
    returns dict with meta_lens, group_bitmap, used, lengths, table info, syms, errors."""
    res={"name":name,"count":count}
    # meta 11x3 from lane0
    meta=[]
    for k in range(11):
        v=lanes_bits[0].read(3)
        if v is None:
            res["error"]=f"meta overrun at {k}"; return res
        meta.append(v)
    res["meta_lens"]=list(meta)
    # group bitmap 32 from lane0
    gb=lanes_bits[0].read(32)
    if gb is None:
        res["error"]="group_bitmap overrun"; return res
    res["group_bitmap"]=gb
    if gb==0:
        res["error"]="group_bitmap zero"; return res
    # build meta table (alphabet 0..10)
    ok,err,mx,mtab,_,_=build_canonical(meta,10)
    res["meta_kraft"]=kraft_sum_1024(meta)
    res["meta_max"]=mx
    if not ok:
        res["error"]=f"meta table fail: {err} kraft={res['meta_kraft']}"; return res
    res["meta_table"]=mtab; res["meta_max_len"]=mx
    # used
    import binascii
    used=8*bin(gb).count("1")
    res["used"]=used
    # decode used lengths via meta table round-robin
    ok2,err2,lengths=decode_symbols_roundrobin(lanes_bits, mtab, mx, used)
    if not ok2:
        res["error"]=f"used decode fail: {err2}"; res["partial_lengths"]=lengths; return res
    res["packed_lengths"]=lengths
    # scatter
    full=[0]*256
    idx=0
    for g in range(32):
        if (gb>>g)&1:
            for k in range(8):
                full[8*g+k]=lengths[idx]; idx+=1
    res["lengths"]=full
    res["kraft"]=kraft_sum_1024(full)
    res["max_len"]=max(full) if any(full) else 0
    ok3,err3,mx3,tab3,_,_=build_canonical(full,10)
    if not ok3:
        res["error"]=f"main table fail: {err3} kraft={res['kraft']}"; return res
    res["table"]=tab3; res["table_max"]=mx3
    # decode count payload symbols
    ok4,err4,syms=decode_symbols_roundrobin(lanes_bits, tab3, mx3, count)
    if not ok4:
        res["error"]=f"payload decode fail: {err4}"; res["partial_syms"]=syms; return res
    res["syms"]=syms
    res["error"]=""
    return res

def parse_block_huff(data: bytes, blk, footer):
    """parse all HUFF substreams in decode order. returns (ok, err, details)."""
    from walk import lane_index_info
    base=blk["pos"]; bo=blk["bitstream_offset"]; fo=blk["footer_offset"]
    region=data[base+bo:base+fo]
    trailing=data[base+fo:base+fo+8]
    ok,err,info=parse_lanes(region, trailing)
    if not ok: return False,err,None
    lanes_bits=[Lane(b) for b in info["lane_bytes"]]
    modes=footer["modes"]
    counts=[footer["literal_count"],footer["token_count"],footer["length_count"],footer["distance_count"]]
    names=["literals","tokens","lengths","distances"]
    details={"lane_info":info,"subs":[]}
    for si in range(4):
        if modes[si]==2:
            r=parse_huff_substream(lanes_bits, counts[si], names[si])
            details["subs"].append(r)
            if r.get("error"):
                return False,f"sub {names[si]}: {r['error']}",details
        else:
            details["subs"].append({"name":names[si],"mode":modes[si],"count":counts[si],"skipped":True})
    # note: distance suffix bits pass not parsed here (needs S3.10/11). record lane pos.
    details["lane_pos_end"]=[l.pos for l in lanes_bits]
    details["lane_bits_total"]=[len(b)*8 for b in info["lane_bytes"]]
    return True,"",details
