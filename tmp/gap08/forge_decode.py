#!/usr/bin/env python3
# gap08 forge+decode harness. own code, no Apple headers. dlopen libcompression via ctypes.
import ctypes, os, sys, hashlib, struct, math, time, json
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08"
ALG=0xE05
# load Apple libcompression via dlopen (no dir listing)
lib=None
for p in ("/usr/lib/libcompression.dylib","libcompression.dylib"):
    try:
        lib=ctypes.CDLL(p)
        LIBP=p
        break
    except Exception as e:
        continue
if lib is None:
    print("FAIL dlopen libcompression"); sys.exit(2)
# signatures: size_t compression_decode_buffer(uint8_t*,size_t,const uint8_t*,size_t,void*,int)
lib.compression_decode_buffer.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_decode_buffer.restype=ctypes.c_size_t

def d_encode(d):
    v=d+7
    sb=v.bit_length()-1-3
    low=v&7
    suf=(v>>3)&((1<<sb)-1) if sb>0 else 0
    sym=(sb<<3)|low
    return sym,sb,suf
def d_decode(sym,suf):
    sb=sym>>3; low=sym&7
    return (8<<sb)+low+8*suf-7

def build_bitstream(suffixes):
    # suffixes list (sb,suf)
    if not suffixes or all(sb==0 for sb,_ in suffixes):
        return b''
    lanes=[[] for _ in range(8)]
    for i,(sb,suf) in enumerate(suffixes):
        lan=i%8
        for b in range(sb):
            lanes[lan].append((suf>>b)&1)
    lane_bytes=[]
    for bits in lanes:
        bl=len(bits); bytelen=(bl+7)//8
        out=bytearray(bytelen)
        for idx,bit in enumerate(bits):
            if bit: out[idx//8]|=1<<(idx%8)
        lane_bytes.append(bytes(out))
    max_lane=max(len(b) for b in lane_bytes)
    ib=max_lane.bit_length()  # floor log2 +1
    assert 1<=ib<=23, f"ib {ib} max {max_lane}"
    index_size=max(4,(7*ib+12)//8)
    payload=b''.join(lane_bytes)
    index=bytearray(index_size)
    for i in range(7):
        f=len(lane_bytes[i])
        for b in range(ib):
            if (f>>b)&1:
                pos=i*ib+b
                index[pos//8]|=1<<(pos%8)
    index[-1]|=ib<<3
    return payload+bytes(index)

def build_block(ds,lits,toks,lens_bytes,syms,suffixes,flags=0):
    byte_region=lits+toks+lens_bytes+syms
    bitstream=build_bitstream(suffixes)
    boff=9+len(byte_region)
    foff=boff+len(bitstream)
    assert boff>=9 and boff<=foff, "C4/C5"
    assert foff<ds, f"C6 foff {foff} ds {ds}"
    assert len(toks)>0, "C8"
    footer=struct.pack('<HHHHH',flags,len(toks),len(lens_bytes),len(lits),len(syms))
    blk=struct.pack('B',0x01)+struct.pack('<I',ds)+struct.pack('<H',boff)+struct.pack('<H',foff)+byte_region+bitstream+footer
    assert len(blk)==foff+10
    return blk+b'\xff',boff,foff,bitstream

def apple_decode(src_bytes,dst_size):
    src_buf=ctypes.create_string_buffer(src_bytes,len(src_bytes))
    dst_buf=ctypes.create_string_buffer(dst_size)
    # scratch NULL
    ret=lib.compression_decode_buffer(dst_buf,dst_size,src_buf,len(src_bytes),None,ALG)
    return ret,dst_buf

def sha_allA(n):
    h=hashlib.sha256(); chunk=b'\x41'*1048576
    rem=n
    while rem>0:
        c=min(rem,1048576)
        if c==1048576: h.update(chunk)
        else: h.update(b'\x41'*c)
        rem-=c
    return h.hexdigest()
def sha_buf(buf,n):
    h=hashlib.sha256(); off=0
    while off<n:
        c=min(n-off,1048576)
        h.update(ctypes.string_at(ctypes.addressof(buf)+off,c))
        off+=c
    return h.hexdigest()

def check_allA_small(buf,n):
    b=ctypes.string_at(ctypes.addressof(buf),n)
    return all(x==0x41 for x in b), b[:16].hex(), b[-16:].hex() if n>=16 else b.hex()

# builders
def build_distinct(dc,dlist):
    assert len(dlist)==dc
    lits=b'\x41'+bytes(range(1,101))
    toks=b'\x07\xc0'+b'\x20'*dc
    lens_bytes=b'\xff\x63\x07\x00\x00\x61'
    syms=bytearray(); sufs=[]
    for d in dlist:
        s,sb,sf=d_encode(d); syms.append(s); sufs.append((sb,sf))
    ds=2003+2*dc
    blk,boff,foff,bs=build_block(ds,lits,toks,lens_bytes,bytes(syms),sufs,0)
    return blk,ds,boff,foff,bs,syms,sufs
def build_alla(dc,dlist):
    assert len(dlist)==dc
    lits=b'\x41'; toks=b'\x07'+b'\x20'*dc; lens_bytes=b'\xff\xc7\x07\x00\x00'
    syms=bytearray(); sufs=[]
    for d in dlist:
        s,sb,sf=d_encode(d); syms.append(s); sufs.append((sb,sf))
    ds=2001+2*dc
    blk,boff,foff,bs=build_block(ds,lits,toks,lens_bytes,bytes(syms),sufs,0)
    return blk,ds,boff,foff,bs,syms,sufs
def build_l2(d,legal=True,small_carrier=False):
    if small_carrier:
        # alla carrier ds=2003, dc=1 huge d (REJECT)
        lits=b'\x41'; toks=b'\x07\x20'; lens_bytes=b'\xff\xc7\x07\x00\x00'
        s,sb,sf=d_encode(d)
        ds=2003
        blk,boff,foff,bs=build_block(ds,lits,toks,lens_bytes,bytes([s]),[(sb,sf)],0)
        return blk,ds,boff,foff,bs,s,sb,sf
    if legal:
        L=d-1; extra=L-9
        assert extra>=255
        lens_bytes=b'\xff'+struct.pack('<I',extra)
        lits=b'\x41'; toks=b'\x07\x20'
        s,sb,sf=d_encode(d)
        ds=d+2
        blk,boff,foff,bs=build_block(ds,lits,toks,lens_bytes,bytes([s]),[(sb,sf)],0)
        return blk,ds,boff,foff,bs,s,sb,sf
    else:
        # illegal: bytes=d-1 (prefix L=d-2)
        L=d-2; extra=L-9
        lens_bytes=b'\xff'+struct.pack('<I',extra)
        lits=b'\x41'; toks=b'\x07\x20'
        s,sb,sf=d_encode(d)
        ds=d+1
        blk,boff,foff,bs=build_block(ds,lits,toks,lens_bytes,bytes([s]),[(sb,sf)],0)
        return blk,ds,boff,foff,bs,s,sb,sf

if __name__=="__main__":
    print(f"lib {LIBP} loaded")
