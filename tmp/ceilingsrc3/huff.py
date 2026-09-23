import struct, math
def reverse_bits(c,L):
    r=0
    for i in range(L):
        r=(r<<1)|((c>>i)&1)
    # above reverses? need bit-reverse L bits: bit i of c -> bit L-1-i of r?
    # Standard: reverse MSB<->LSB. Our loop: r builds from LSB of c upwards, shifting left.
    # After L iters, r has bits of c reversed. Check L=3 c=0b101(5): i0 b1 ->r1, i1 b0->r2, i2 b1->r5. 5 reversed 3 bits =101=5. OK.
    # L=2 c=0b01(1): i0 b1->r1, i1 b0->r2 (10). 01 reversed =10. OK.
    return r
def canon(lengths):
    # lengths: list len N, values 0..10. Returns dict sym->(code,L), max_len, first_code
    maxl=max(lengths) if lengths else 0
    cnt=[0]*(maxl+1)
    for L in lengths:
        if L: cnt[L]+=1
    code=0
    first={}
    for ln in range(1,maxl+1):
        prev=cnt[ln-1] if ln-1 < len(cnt) else 0
        code=(code+prev)<<1
        first[ln]=code
    nxt=dict(first)
    codes={}
    for s,L in enumerate(lengths):
        if L:
            codes[s]=(nxt[L],L)
            nxt[L]+=1
    return codes,maxl
def kraft_ok(lengths):
    from fractions import Fraction
    return sum(Fraction(1,1<<L) for L in lengths if L)==1
class LaneWr:
    def __init__(self):
        self.bits=0
        self.data=bytearray()
    def write(self,val,n):
        for b in range(n):
            bit=(val>>b)&1
            pos=self.bits+b
            bi=pos//8
            while len(self.data)<=bi:
                self.data.append(0)
            if bit:
                self.data[bi]|=(1<<(pos%8))
        self.bits+=n
    def blob(self):
        return bytes(self.data)
def build_huff_region(substreams):
    # substreams: list of dict {count, data(list of syms), lengths(256 list), meta(11 list)}
    # returns region bytes, lane_blobs, index_bits, etc.
    lanes=[LaneWr() for _ in range(8)]
    for ss in substreams:
        N=ss["count"]; data=ss["data"]; L=ss["lengths"]; M=ss["meta"]
        assert kraft_ok(L), "main kraft"
        assert kraft_ok(M), "meta kraft"
        # group bitmap
        gb=0
        for g in range(32):
            if any(L[8*g+i]!=0 for i in range(8)):
                # transmit group if any nonzero? Or must transmit all groups with nonzero.
                gb|=(1<<g)
        # allow caller override to include extra zero groups? No, minimal.
        ss["group_bitmap"]=gb
        used=8*bin(gb).count("1")
        # meta codes
        mcodes,_=canon(M)
        # main codes
        codes,_=canon(L)
        # header to lane0: 11x3 meta lens
        for i in range(11):
            lanes[0].write(M[i],3)
        lanes[0].write(gb,32)
        # packed lengths round-robin
        lens_list=[]
        for g in range(32):
            if (gb>>g)&1:
                for i in range(8):
                    lens_list.append(L[8*g+i])
        assert len(lens_list)==used
        for i,v in enumerate(lens_list):
            lane=i%8
            c,l=mcodes[v]
            lanes[lane].write(reverse_bits(c,l),l)
        # data round-robin
        for i,s in enumerate(data):
            lane=i%8
            c,l=codes[s]
            lanes[lane].write(reverse_bits(c,l),l)
    blobs=[l.blob() for l in lanes]
    maxb=max(len(b) for b in blobs) if blobs else 0
    if maxb==0:
        ib=1
    else:
        ib=math.floor(math.log2(maxb))+1
    if ib<1: ib=1
    if ib>23: raise ValueError("index_bits>23")
    idx_size=max(4,(7*ib+12)//8)
    payload=b"".join(blobs)
    ps=len(payload)
    idx=bytearray(idx_size)
    # pack lane0..6 lens
    for i in range(7):
        v=len(blobs[i])
        bitpos=i*ib
        for b in range(ib):
            if (v>>b)&1:
                p=bitpos+b
                idx[p//8]|=(1<<(p%8))
    idx[-1]|=((ib<<3)&0xF8)
    region=payload+bytes(idx)
    return region,blobs,ib,idx_size
def test_small():
    # 1-symbol tok: token 0xEE, dummy 0xEF same group 29 (232..239: 0xE8..0xEF)
    L=[0]*256
    L[0xEE]=1; L[0xEF]=1
    M=[0]*11
    M[0]=1; M[1]=1
    print("kraft main",kraft_ok(L),"meta",kraft_ok(M))
    ss={"count":1,"data":[0xEE],"lengths":L,"meta":M}
    reg,blobs,ib,isz=build_huff_region([ss])
    print("blobs",[len(b) for b in blobs],"ib",ib,"isz",isz,"reglen",len(reg))
    print("gb",hex(ss["group_bitmap"]))
    # decode check: simulate lane0 header read
    # lane0 bits: first 33 = meta lens
    b0=blobs[0]
    v=0
    for i in range(11):
        # read 3 bits LSB-first at bit i*3
        bitpos=i*3
        byte=b0[bitpos//8] if bitpos//8 < len(b0) else 0
        # may span bytes
        # crude: assemble u32
        lo=bitpos//8
        word=int.from_bytes(b0[lo:lo+4].ljust(4,b"\x00"),"little")
        val=(word>>((bitpos%8)))&7
        print(f"meta[{i}]={val} exp {M[i]}")
if __name__=="__main__":
    test_small()
