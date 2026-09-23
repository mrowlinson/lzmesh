#!/usr/bin/env python3
"""bothesc builder: craft RAW-mode compressed blocks with both-escape tokens"""
import struct, math, os
OUT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/bothesc"
def dist_encode(d):
    v=d+7
    sb=math.floor(math.log2(v))-3
    low3=v&7
    if sb>0:
        suffix=(v>>3)&((1<<sb)-1)
    else:
        suffix=0
        sb=0
    sym=(sb<<3)|low3
    return sym,sb,suffix
def build_bitstream(lane_payloads):
    # lane_payloads: list of 8 bytes objects
    assert len(lane_payloads)==8
    lens=[len(p) for p in lane_payloads]
    maxlane=max(lens)
    if maxlane==0:
        return b""
    index_bits=math.floor(math.log2(maxlane))+1
    assert 1<=index_bits<=23
    index_size=max(4,(7*index_bits+12)//8)
    # pack fields 0..6
    total_bits=index_size*8
    idx=0
    for i in range(7):
        idx|=(lens[i]&((1<<index_bits)-1))<<(i*index_bits)
    # set index_bits in top5 of final byte
    # final byte is bits (index_size-1)*8 .. index_size*8-1, top5 = bits +3..+7 within byte
    # clear top5 then OR
    fb_off=(index_size-1)*8
    # clear bits fb_off+3..fb_off+7
    mask=((1<<5)-1)<<(fb_off+3)
    idx&=~mask
    idx|=(index_bits&0x1F)<<(fb_off+3)
    index_bytes=idx.to_bytes(index_size,'little')
    payload=b"".join(lane_payloads)
    return payload+index_bytes
def build_block(decoded_size, literals:bytes, tokens:bytes, length_bytes:bytes, dist_syms:bytes, bitstream:bytes, flags=0):
    byte_region=literals+tokens+length_bytes+dist_syms
    bitstream_offset=9+len(byte_region)
    footer_offset=bitstream_offset+len(bitstream)
    assert bitstream_offset>=9 and bitstream_offset<=footer_offset
    assert footer_offset<decoded_size, f"C6 fail footer={footer_offset} dec={decoded_size}"
    hdr=struct.pack("<B I H H",0x01,decoded_size,bitstream_offset,footer_offset)
    ftr=struct.pack("<H H H H H",flags,len(tokens),len(length_bytes),len(literals),len(dist_syms))
    # distance_count is number of distances = len(dist_syms) for RAW (1 byte per distance symbol)
    stream=hdr+byte_region+bitstream+ftr+b"\xff"
    return stream,{"bitstream_offset":bitstream_offset,"footer_offset":footer_offset,"byte_region_len":len(byte_region),"bitstream_len":len(bitstream)}
def lit_bytes(first,run,fill=0x42):
    # first byte + run bytes of fill (or pattern)
    return bytes([first]+[fill]*run)
def write_case(name,stream,meta):
    p=os.path.join(OUT,f"{name}.bin")
    open(p,"wb").write(stream)
    open(p+".meta","w").write(str(meta)+"\n")
    print(f"{name}: len={len(stream)} meta={meta} hex={stream.hex(' ')}")
    return p
# positive control: S3.13 worked example bytes (from allowed spec)
s313=bytes.fromhex("01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff")
write_case("control_s313",s313,{"note":"S3.13 A*16777216"})
# baseline: no-escape single token, rep0, lit=1 len code 0 -> match len 2
# lit_run=1, match=2, total=1+1+2=4, literal_count=2
# NOTE C6: footer_offset < decoded_size fails for tiny dec (footer~12). Use larger match to satisfy C6.
# Use lit=2, len=6 -> match=8, total=1+2+8=11, footer~12? still fail. Need decoded>footer.
# Minimal footer with 1 tok: 9+lit+1+0=9+3+1=13? footer=13. Need dec>13. Use lit=2,len=6,match=8,total=11 fail.
# Use lit=2, len escape short extra=20 -> match=29, total=1+2+29=32, lit_count=3, len_count=1, byte_region=3+1+1=5, footer=14, 14<32 ok.
if __name__=="__main__":
    pass
