#!/usr/bin/env python3
"""walk + footer + lane-index parse for huffsecond. terse."""
import struct, subprocess, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
HUFFDEC=os.path.join(HERE,"huffdec")

def run_enc(inp: bytes, alg=0xE05):
    a=os.path.join(HERE,"_t_in.bin"); b=os.path.join(HERE,"_t_out.lzm")
    open(a,"wb").write(inp)
    p=subprocess.run([HUFFDEC,"--encode",a,b,"--alg",hex(alg)],capture_output=True,text=True)
    if "ACCEPT" in p.stdout:
        return open(b,"rb").read(), p.stdout.strip(), p.stderr.strip()
    return None, p.stdout.strip(), p.stderr.strip()

def run_dec(data: bytes, alg=0xE05):
    a=os.path.join(HERE,"_t_din.lzm"); b=os.path.join(HERE,"_t_dout.bin")
    open(a,"wb").write(data)
    # remove stale out
    try: os.remove(b)
    except: pass
    p=subprocess.run([HUFFDEC,"--decode",a,b,"--alg",hex(alg)],capture_output=True,text=True)
    out=None
    if os.path.exists(b):
        out=open(b,"rb").read()
    ok="ACCEPT" in p.stdout
    n=0
    try: n=int(p.stdout.strip().split()[1])
    except: pass
    return ok, n, out, p.stdout.strip(), p.stderr.strip()

def walk(data: bytes):
    """return (clean, blocks, err). blocks: list of dicts."""
    blocks=[]; pos=0; n=len(data)
    if n==0: return False, blocks, "empty"
    while True:
        if pos>=n: return False, blocks, f"pos {pos} >= len {n} no END"
        tag=data[pos]
        if tag==0xFF:
            if pos!=n-1: return False, blocks, f"END at {pos} not last (len {n})"
            blocks.append({"pos":pos,"tag":0xFF,"len":1})
            return True, blocks, ""
        elif tag==0x00:
            if pos+5>n: return False, blocks, f"raw hdr trunc at {pos}"
            ds=struct.unpack_from("<I",data,pos+1)[0]
            bl=5+ds
            if pos+bl>n: return False, blocks, f"raw overrun pos {pos} ds {ds} len {n}"
            blocks.append({"pos":pos,"tag":0,"decoded_size":ds,"len":bl})
            pos+=bl
        elif tag==0x01:
            if pos+9>n: return False, blocks, f"comp hdr trunc at {pos}"
            ds=struct.unpack_from("<I",data,pos+1)[0]
            bo=struct.unpack_from("<H",data,pos+5)[0]
            fo=struct.unpack_from("<H",data,pos+7)[0]
            bl=fo+10
            if pos+bl>n: return False, blocks, f"comp overrun pos {pos} fo {fo} len {n}"
            blocks.append({"pos":pos,"tag":1,"decoded_size":ds,"bitstream_offset":bo,"footer_offset":fo,"len":bl})
            pos+=bl
        else:
            return False, blocks, f"bad tag 0x{tag:02x} at {pos}"

def parse_footer(data: bytes, blk):
    if blk["tag"]!=1: return None
    base=blk["pos"]; fo=blk["footer_offset"]
    off=base+fo
    flags,tc,lc,litc,dc=struct.unpack_from("<HHHHH",data,off)
    modes=[(flags>>(3*i))&7 for i in range(4)]
    return {"flags":flags,"token_count":tc,"length_count":lc,"literal_count":litc,"distance_count":dc,"modes":modes}

def lane_index_info(data: bytes, blk):
    if blk["tag"]!=1: return None
    base=blk["pos"]; bo=blk["bitstream_offset"]; fo=blk["footer_offset"]
    rs=fo-bo
    if rs<=0: return {"region_size":0,"empty":True}
    last=data[base+fo-1]
    ib=last>>3
    idx_size=max(4,(7*ib+12)//8) if ib else max(4,(0+12)//8)
    return {"region_size":rs,"index_bits":ib,"index_size":idx_size,"payload_size":rs-idx_size,"last_byte":last}

if __name__=="__main__":
    import sys
    p=sys.argv[1]
    d=open(p,"rb").read()
    clean,blks,err=walk(d)
    print(f"clean={clean} err={err} blocks={len(blks)} len={len(d)}")
    for b in blks:
        print(b)
        if b["tag"]==1:
            print(" footer",parse_footer(d,b))
            print(" lane",lane_index_info(d,b))
