#!/usr/bin/env python3
"""B5 harness — own dlopen + own block parser. No other reads."""
import ctypes, os, sys, struct, hashlib, json, time
HERE=os.path.dirname(os.path.abspath(__file__))
LIB="/usr/lib/libcompression.dylib"
lib=ctypes.CDLL(LIB)
lib.compression_encode_buffer.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_encode_buffer.restype=ctypes.c_size_t
lib.compression_decode_buffer.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_decode_buffer.restype=ctypes.c_size_t
E00=0xE00;E01=0xE01;E05=0xE05;E09=0xE09
def xorshift64(state):
    x=state&0xFFFFFFFFFFFFFFFF
    x^=(x<<13)&0xFFFFFFFFFFFFFFFF; x&=0xFFFFFFFFFFFFFFFF
    x^=(x>>7); x^=(x<<17)&0xFFFFFFFFFFFFFFFF; x&=0xFFFFFFFFFFFFFFFF
    return x
def gen_U(n,alpha,seed):
    out=bytearray(n); x=(seed&0xFFFFFFFFFFFFFFFF)|1
    for i in range(n):
        x=xorshift64(x); out[i]=x%alpha
    return bytes(out)
def gen_S256(n,seed):
    out=bytearray(n); x=(seed&0xFFFFFFFFFFFFFFFF)|1
    for i in range(n):
        x=xorshift64(x); r=x%10
        if r<9: out[i]=0x41
        else:
            x=xorshift64(x); out[i]=x%256
    return bytes(out)
TEXT_SENT=b"the quick brown fox jumps over the lazy dog. "
def gen_TEXT(n):
    if n<=0: return b""
    rep=(TEXT_SENT*((n//len(TEXT_SENT))+1))[:n]
    return rep
def gen_RUN(n,ch=b"A"):
    if isinstance(ch,str): ch=ch.encode()
    return ch*n
def gen_PER(n,period):
    if isinstance(period,str): period=period.encode()
    return (period*((n//len(period))+1))[:n]
def parse_blocks(enc):
    """own S2.8 walk. returns list of dicts + end_pos + err"""
    blocks=[]; pos=0; L=len(enc)
    while True:
        if pos>=L: return blocks,pos,"ran-out-no-FF"
        tag=enc[pos]
        if tag==0xFF:
            return blocks,pos,None
        elif tag==0x00:
            if pos+5>L: return blocks,pos,"trunc-raw-hdr"
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            blocks.append({"type":"RAW","pos":pos,"ds":ds,"enc_len":5+ds})
            pos+=5+ds
        elif tag==0x01:
            if pos+9>L: return blocks,pos,"trunc-comp-hdr"
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            bo=struct.unpack_from('<H',enc,pos+5)[0]
            fo=struct.unpack_from('<H',enc,pos+7)[0]
            # footer parse if fits
            fc=None
            if pos+fo+10<=L:
                flags,tk,ln,li,di=struct.unpack_from('<HHHHH',enc,pos+fo)
                fc={"flags":flags,"tok":tk,"len":ln,"lit":li,"dist":di}
            blocks.append({"type":"COMP","pos":pos,"ds":ds,"bo":bo,"fo":fo,"enc_len":fo+10,"footer":fc})
            pos+=fo+10
        else:
            return blocks,pos,f"badtag-{tag:02x}-at-{pos}"
def run_cell(cid, data, algo):
    in_len=len(data)
    # enc buf: in_len + 65536 + 1024
    enc_cap=in_len+65536+1024
    enc_buf=ctypes.create_string_buffer(enc_cap)
    in_buf=ctypes.create_string_buffer(data,len(data)) if len(data)>0 else None
    in_ptr=ctypes.addressof(in_buf) if in_buf else 0
    # ctypes needs void_p; pass address
    # Use string buffers directly
    e=lib.compression_encode_buffer(enc_buf,enc_cap,in_buf if in_buf else None,in_len,None,algo)
    enc_bytes=bytes(enc_buf.raw[:e]) if e>0 else b""
    # decode
    dec_buf=ctypes.create_string_buffer(in_len) if in_len>0 else ctypes.create_string_buffer(1)
    enc_in=ctypes.create_string_buffer(enc_bytes,len(enc_bytes)) if e>0 else None
    d=lib.compression_decode_buffer(dec_buf,in_len,enc_in if enc_in else None,e,None,algo) if e>0 else 0
    dec_bytes=bytes(dec_buf.raw[:d]) if d>0 else b""
    mok=(d==in_len and dec_bytes==data)
    # parse
    blocks,endpos,err=parse_blocks(enc_bytes) if e>0 else ([],0,"no-enc")
    # sums
    sum_ds=sum(b["ds"] for b in blocks) if blocks else 0
    return {"cid":cid,"algo":hex(algo),"in_len":in_len,"enc_len":e,"dec_len":d,"mok":mok,
            "blocks":blocks,"endpos":endpos,"perr":err,"sum_ds":sum_ds,
            "sha":hashlib.sha256(enc_bytes).hexdigest()[:16] if e>0 else "none",
            "enc_head":enc_bytes[:64].hex() if e>0 else "",
            "enc":enc_bytes}
def trap39(L, seed=61):
    """39-trap: p=10000, dist1=1000 len L, p+1 dist2=2000 len 60. Returns bytes."""
    # prefix 10000 random U256
    pre=bytearray(gen_U(10000,256,seed))
    # overwrite source regions to allow crafts
    # source1 at 9000: need 9000:9000+L = 'C'*L, 9000+L='X'
    for i in range(L):
        pre[9000+i]=0x43 # C
    pre[9000+L]=0x58 # X (9000+L <10000 for L<=41? 9041<10000 ok)
    # source2 at 8001: need 8001:8001+L-1='C'*(L-1), 8001+L-1='D', rest pattern for 60
    # source2 len 60: indices 0..59 mapping to pre[8001:8061]
    for i in range(L-1):
        pre[8001+i]=0x43
    pre[8001+L-1]=0x44 # D
    # fill rest of source2 60 with deterministic pattern 'E'+i%26? Use 'E'.. but must be consistent
    for i in range(L,60):
        # pre[8001+i] = 0x45 + (i%26)? Keep simple: 'E'
        pre[8001+i]=0x45 # E
    # mismatch at 60 to stop p+1 match: pre[8061] should differ from input tail end? We'll handle tail.
    # input tail: p at 10000: input[10000:10000+L]='C'*L
    tail=bytearray()
    tail.extend(b"C"*L)
    # input[10000+L]='D' (matches source2[L-1], mismatches source1[L]='X')
    tail.append(0x44)
    # input[10000+L+1:10001+60] must match source2[L:60] (length 60-L)
    # source2[L:60] = pre[8001+L:8061] (since source2 index L corresponds to pre 8001+L)
    # tail currently len L+1 (indices 0..L). Need tail[L+1 : 61] (since total p..p+60 inclusive? p+1 len 60 means bytes 10001..10060 inclusive (60 bytes). Tail from 10000: indices 0..60 inclusive (61 bytes) to cover p..p+60. We have 0..L (L+1 bytes). Need L+1..60.
    for idx in range(L+1,61):
        # tail idx corresponds to input 10000+idx. For p+1 match, source index = idx-1 (since p+1 offset). Source byte = pre[8001+idx-1]
        src_byte=pre[8001+idx-1]
        tail.append(src_byte)
    # Now tail len 61. Ensure p+1 match stops at 60: input[10061] != pre[8061]. Append stop byte + random tail.
    # pre[8061] currently random (from gen). Choose input[10061] different.
    stop_src=pre[8061]
    stop_in=0x00 if stop_src!=0x00 else 0xFF
    tail.append(stop_in)
    # append extra random tail 5000 to allow block formation
    extra=gen_U(5000,256,seed+999)
    full=bytes(pre)+bytes(tail)+extra
    return full
def build_cells():
    cells=[]
    # W1 001-012
    for i,trail in enumerate([60,61,62,63,64,65,66,67,68,69,70,71],start=1):
        cid=f"B5-{i:03d}"
        data=gen_TEXT(20000)+gen_U(trail,256,0xB5)
        cells.append((cid,data,E05,f"W1-trail{trail}"))
    # W2 013-020
    w2=[(13,28000,1),(14,30000,1),(15,31500,1),(16,33000,1),(17,35000,1),(18,31500,2),(19,31500,3),(20,60000,1)]
    for cid_n,n,seed in w2:
        cid=f"B5-{cid_n:03d}"
        data=gen_U(n,3,seed)
        cells.append((cid,data,E05,f"W2-U3-n{n}-s{seed}"))
    # W3 021-028
    w3=[(21,200000,256,7,E05,"U256"),(22,200000,256,7,E00,"U256-E00"),(23,200000,8,7,E05,"U8"),
        (24,200000,4,7,E05,"U4"),(25,200000,3,7,E05,"U3"),(26,None,None,None,E05,"TEXT200k"),
        (27,1000000,3,7,E05,"U3-1M"),(28,1000000,3,7,E09,"U3-1M-L9")]
    for cid_n,n,alpha,seed,algo,tag in w3:
        cid=f"B5-{cid_n:03d}"
        if tag=="TEXT200k": data=gen_TEXT(200000)
        else: data=gen_U(n,alpha,seed)
        cells.append((cid,data,algo,f"W3-{tag}"))
    # W4 029-038
    cells.append(("B5-029",gen_RUN(100000,b"A"),E05,"W4-RUN100k"))
    cells.append(("B5-030",gen_PER(100000,b"ABCDEFGH"),E05,"W4-PER8-100k"))
    cells.append(("B5-031",gen_TEXT(100000),E05,"W4-TEXT100k"))
    cells.append(("B5-032",gen_U(100000,8,11),E05,"W4-U8-100k"))
    cells.append(("B5-033",gen_U(100000,256,11),E05,"W4-U256-100k"))
    cells.append(("B5-034",gen_S256(100000,11),E05,"W4-S256-100k"))
    cells.append(("B5-035",gen_TEXT(50000),E05,"W4-TEXT50k"))
    cells.append(("B5-036",gen_TEXT(100000),E09,"W4-TEXT100k-L9"))
    cells.append(("B5-037",gen_U(100000,3,11),E05,"W4-U3-100k"))
    cells.append(("B5-038",gen_U(100000,3,11),E09,"W4-U3-100k-L9"))
    # W5 039-046
    cells.append(("B5-039",gen_RUN(50000,b"A"),E05,"W5-RUN50k"))
    cells.append(("B5-040",gen_RUN(200000,b"A"),E05,"W5-RUN200k"))
    cells.append(("B5-041",gen_RUN(1000000,b"A"),E05,"W5-RUN1M"))
    cells.append(("B5-042",gen_PER(50000,b"ABCDEFGH"),E05,"W5-PER8-50k"))
    cells.append(("B5-043",gen_PER(200000,b"ABCDEFGH"),E05,"W5-PER8-200k"))
    cells.append(("B5-044",gen_PER(1000000,b"ABCDEFGH"),E05,"W5-PER8-1M"))
    cells.append(("B5-045",gen_PER(200000,b"ABC"),E05,"W5-PER3-200k"))
    cells.append(("B5-046",gen_RUN(50000,b"A")+gen_U(5000,256,99),E05,"W5-RUN50k+U5k"))
    # W6 047-052
    cells.append(("B5-047",gen_U(5000,256,21),E05,"W6-U5k"))
    cells.append(("B5-048",gen_U(20000,256,21),E05,"W6-U20k"))
    cells.append(("B5-049",gen_U(100000,256,21),E05,"W6-U100k"))
    cells.append(("B5-050",gen_U(100000,256,21),E00,"W6-U100k-E00"))
    cells.append(("B5-051",gen_U(1000,256,21),E05,"W6-U1k"))
    cells.append(("B5-052",gen_U(100000,256,22),E05,"W6-U100k-s22"))
    # W7 053-060
    cells.append(("B5-053",gen_S256(50000,31),E05,"W7-S50k-s31"))
    cells.append(("B5-054",gen_S256(50000,32),E05,"W7-S50k-s32"))
    cells.append(("B5-055",gen_TEXT(50000),E05,"W7-TEXT50k"))
    cells.append(("B5-056",gen_TEXT(100000),E05,"W7-TEXT100k"))
    cells.append(("B5-057",gen_TEXT(200000),E05,"W7-TEXT200k"))
    cells.append(("B5-058",gen_TEXT(50000),E09,"W7-TEXT50k-L9"))
    cells.append(("B5-059",gen_S256(100000,31),E05,"W7-S100k-s31"))
    cells.append(("B5-060",gen_TEXT(50000)+gen_U(1000,256,77),E05,"W7-TEXT50k+U1k"))
    # W8 061-068 (E09)
    cells.append(("B5-061",gen_RUN(20000,b"X")+gen_RUN(30,b"X"),E09,"W8-rem30-max20k"))
    cells.append(("B5-062",gen_RUN(20000,b"X")+gen_RUN(39,b"X"),E09,"W8-rem39"))
    cells.append(("B5-063",gen_RUN(20000,b"X")+gen_RUN(40,b"X"),E09,"W8-rem40"))
    cells.append(("B5-064",gen_RUN(20000,b"X")+gen_RUN(100,b"X"),E09,"W8-rem100"))
    cells.append(("B5-065",gen_RUN(16000,b"Y")+gen_RUN(100,b"Y"),E09,"W8-max16k"))
    cells.append(("B5-066",gen_RUN(16383,b"Y")+gen_RUN(100,b"Y"),E09,"W8-max16383"))
    cells.append(("B5-067",gen_RUN(16384,b"Y")+gen_RUN(100,b"Y"),E09,"W8-max16384"))
    cells.append(("B5-068",gen_RUN(17000,b"Y")+gen_RUN(100,b"Y"),E09,"W8-max17k"))
    # W9 069-074
    t30k=gen_TEXT(30000)
    cells.append(("B5-069",t30k,E05,"W9-T30k"))
    cells.append(("B5-070",gen_TEXT(30001),E05,"W9-T30001"))
    # 071: T30k + 'X' (diff last byte vs 070? 070 last byte is TEXT[30000], 071 last byte 'X')
    cells.append(("B5-071",t30k+b"X",E05,"W9-T30k+X"))
    u30k=gen_U(30000,3,41)
    cells.append(("B5-072",u30k,E05,"W9-U3-30k"))
    # 073: U3 30001 same seed prefix? gen_U(30001) prefix same as gen_U(30000) for first 30000? Yes sequential.
    cells.append(("B5-073",gen_U(30001,3,41),E05,"W9-U3-30001"))
    # 074: flip last byte
    lb=u30k[-1]; flip=(lb+1)%3
    cells.append(("B5-074",u30k[:-1]+bytes([flip]),E05,"W9-U3-30k-fliplast"))
    # W10 075-084
    cells.append(("B5-075",gen_U(500000,3,51),E01,"W10-U3-500k-E01"))
    cells.append(("B5-076",gen_U(500000,3,51),E05,"W10-U3-500k-E05"))
    cells.append(("B5-077",gen_U(200000,2,51),E01,"W10-U2-200k-E01"))
    cells.append(("B5-078",gen_U(200000,2,51),E05,"W10-U2-200k-E05"))
    cells.append(("B5-079",trap39(38,61),E05,"W10-trap38"))
    cells.append(("B5-080",trap39(39,61),E05,"W10-trap39"))
    cells.append(("B5-081",trap39(40,61),E05,"W10-trap40"))
    cells.append(("B5-082",trap39(41,61),E05,"W10-trap41"))
    cells.append(("B5-083",gen_TEXT(100000),E05,"W10-TEXT100k-E05-dup")) # dup of 031 for L9 compare? Actually need both; 083 E05, need E09 compare via 036. Keep as E05 rerun for stability.
    # For 084 need U3 E05 vs E09: use 037/038 already. Make 084 E09 rerun? To have pair, make 084 U3 E09? But 038 already. Make 084 TEXT E09? 036 already. Instead make 084 = U3 100k E05 seed61 (new seed for L9 pair? Need both legs. Simpler: 084 = gen_U(100000,3,61) E05, and compare with extra? Hmm. Let's make 083/084 as fresh L9-dynamic pair on new seed:
    # Override 083/084 to be pair:
    cells[-1]=("B5-083",gen_U(100000,3,61),E05,"W10-U3-100k-s61-E05")
    cells.append(("B5-084",gen_U(100000,3,61),E09,"W10-U3-100k-s61-E09"))
    return cells
def main():
    cells=build_cells()
    print(f"cells={len(cells)}")
    out_path=os.path.join(HERE,"results.jsonl")
    log_path=os.path.join(HERE,"run.log")
    # truncate
    open(out_path,'w').close(); open(log_path,'w').close()
    nfail=0
    t0=time.time()
    for cid,data,algo,tag in cells:
        try:
            r=run_cell(cid,data,algo)
            enc=r.pop("enc")  # don't json enc bytes
            # proxy spend
            # per-block proxy = tok+lit+len+5*dist? Actually S5.4d: (len+lit+tok+5*dist)/16>0xf40 ; proxy spend per block = len+lit+tok+5*dist
            for b in r["blocks"]:
                if b["type"]=="COMP" and b.get("footer"):
                    f=b["footer"]; b["proxy"]=f["len"]+f["lit"]+f["tok"]+5*f["dist"]
            r["tag"]=tag
            # write json (blocks contain ints)
            with open(out_path,'a') as f: f.write(json.dumps(r)+"\n")
            # log line
            nb=len(r["blocks"]); ty=",".join(b["type"][0]+str(b["ds"]) for b in r["blocks"][:6])
            if len(r["blocks"])>6: ty+=f"+{len(r['blocks'])-6}more"
            # footer first block
            f0=""
            if r["blocks"] and r["blocks"][0]["type"]=="COMP" and r["blocks"][0].get("footer"):
                ff=r["blocks"][0]["footer"]; f0=f" tok={ff['tok']} len={ff['len']} lit={ff['lit']} dist={ff['dist']} fl={ff['flags']:04x} px={r['blocks'][0].get('proxy')}"
            line=f"{cid} {tag} algo={r['algo']} in={r['in_len']} enc={r['enc_len']} dec={r['dec_len']} mok={'PASS' if r['mok'] else 'FAIL'} nb={nb} [{ty}] sum={r['sum_ds']} end={r['endpos']} err={r['perr']} sha={r['sha']}{f0}"
            print(line,flush=True)
            with open(log_path,'a') as lf: lf.write(line+"\n")
            if not r["mok"]: nfail+=1
        except Exception as ex:
            import traceback
            print(f"{cid} EXC {ex}\n{traceback.format_exc()}",flush=True)
            with open(log_path,'a') as lf: lf.write(f"{cid} EXC {ex}\n")
            nfail+=1
    dt=time.time()-t0
    print(f"done nfail={nfail} dt={dt:.1f}s")
    with open(log_path,'a') as lf: lf.write(f"done nfail={nfail} dt={dt:.1f}s\n")
if __name__=="__main__":
    main()
