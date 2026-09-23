#!/usr/bin/env python3
# gap07b34 probe harness — own dlopen + own block parser. terse.
import ctypes, os, sys, struct, hashlib, csv, time
HERE=os.path.dirname(os.path.abspath(__file__))
LIB="/usr/lib/libcompression.dylib"
lib=ctypes.CDLL(LIB)
lib.compression_encode_buffer.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_encode_buffer.restype=ctypes.c_size_t
lib.compression_decode_buffer.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_decode_buffer.restype=ctypes.c_size_t
try:
    lib.compression_decode_scratch_buffer_size.argtypes=[ctypes.c_int]
    lib.compression_decode_scratch_buffer_size.restype=ctypes.c_size_t
    lib.compression_encode_scratch_buffer_size.argtypes=[ctypes.c_int]
    lib.compression_encode_scratch_buffer_size.restype=ctypes.c_size_t
except Exception as e:
    print("scratch-size sym missing",e)
E00=0xE00; E01=0xE01; E05=0xE05; E09=0xE09
def lcg_bytes(n,seed):
    x=seed & 0x7fffffff
    out=bytearray(n)
    for i in range(n):
        x=(1103515245*x+12345)&0x7fffffff
        out[i]=(x>>16)&0xff
    return bytes(out),x
def gen(P,TOTAL,seed,prefix=0):
    if P==0:
        b,_=lcg_bytes(TOTAL,seed^0x12345)
        return bytes(b)
    base,_=lcg_bytes(P,seed)
    tail_len=TOTAL-prefix
    if tail_len<0: raise ValueError("prefix>TOTAL")
    tail=(base*((tail_len+P-1)//P))[:tail_len] if tail_len>0 else b""
    if prefix>0:
        head,_=lcg_bytes(prefix,seed^0x9e37)
        return bytes(head)+bytes(tail)
    return bytes(tail)
def gen_run(n,byte=0x41):
    return bytes([byte])*n
def enc_dec(inp,algo):
    n=len(inp)
    dst_sz=n+4096 if n>0 else 64
    dst=ctypes.create_string_buffer(dst_sz)
    src=ctypes.create_string_buffer(bytes(inp),len(inp) if len(inp)>0 else 1)
    # handle empty: pass dummy ptr + size 0
    elib=lib.compression_encode_buffer(dst,dst_sz,src if n>0 else None,n,None,algo)
    enc=bytes(dst.raw[:elib]) if elib>0 else b""
    # decode exact
    dec_ok=False; dlen=0; dec=b""
    if elib>0:
        out=ctypes.create_string_buffer(n if n>0 else 1)
        esrc=ctypes.create_string_buffer(enc,len(enc))
        dlen=lib.compression_decode_buffer(out,n if n>0 else 0,esrc,elib,None,algo)
        dec=bytes(out.raw[:dlen]) if dlen>0 else b""
        dec_ok=(dlen==n and dec==bytes(inp))
    return elib,enc,dlen,dec,dec_ok
def parse_blocks(enc):
    # S2.8 walk. returns list of dicts + endpos + err
    pos=0; blocks=[]; L=len(enc); err=""
    while True:
        if pos>=L:
            err=f"no-END pos={pos} L={L}"; break
        tag=enc[pos]
        if tag==0xFF:
            if pos!=L-1: err=f"END-not-final pos={pos} L={L}"
            pos+=1; break
        elif tag==0x00:
            if pos+5>L: err="trunc-raw-hdr"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            blocks.append({"tag":0,"pos":pos,"ds":ds,"enc_len":5+ds,"type":"raw"})
            pos+=5+ds
        elif tag==0x01:
            if pos+9>L: err="trunc-comp-hdr"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            bo=struct.unpack_from('<H',enc,pos+5)[0]
            fo=struct.unpack_from('<H',enc,pos+7)[0]
            blocks.append({"tag":1,"pos":pos,"ds":ds,"bo":bo,"fo":fo,"enc_len":fo+10,"type":"comp"})
            # footer decode if present
            try:
                fp=pos+fo
                fl,tk,ln,li,dc=struct.unpack_from('<HHHHH',enc,fp)
                blocks[-1].update({"flags":fl,"tok":tk,"lnc":ln,"lit":li,"dist":dc,
                  "m_lit":fl&7,"m_tok":(fl>>3)&7,"m_len":(fl>>6)&7,"m_dist":(fl>>9)&7,"res":(fl>>12)&15})
            except Exception as e:
                blocks[-1]["footer_err"]=str(e)
            pos+=fo+10
        else:
            err=f"badtag {tag:#x} at {pos}"; break
        if len(blocks)>100000:
            err="too-many-blocks"; break
    return blocks,pos,err
def cell_run(cid, inp, algo=E05, pred_enc=None, extra_decode_tests=False):
    t0=time.time()
    elib,enc,dlen,dec,ok=enc_dec(inp,algo)
    blocks,endpos,perr=parse_blocks(enc) if elib>0 else ([],0,"empty-enc")
    nB=len(blocks); sumds=sum(b.get("ds",0) for b in blocks)
    walk_ok=(perr=="" and sumds==len(inp) and (len(enc)>0 and enc[-1]==0xFF))
    b0=blocks[0] if blocks else {}
    # determinism spot: re-encode
    elib2,enc2,_,_,_=enc_dec(inp,algo)
    det=(enc==enc2)
    h=hashlib.sha256(enc).hexdigest()[:16] if enc else "-"
    row={"cid":cid,"algo":f"{algo:#x}","TOTAL":len(inp),"enc":elib,"nB":nB,"B1":b0.get("ds",""),
      "eB1":b0.get("enc_len",""),"type0":b0.get("type",""),"flags":b0.get("flags",""),
      "modes":f"{b0.get('m_lit','')}/{b0.get('m_tok','')}/{b0.get('m_len','')}/{b0.get('m_dist','')}" if b0.get("type")=="comp" else "",
      "tok":b0.get("tok",""),"lnc":b0.get("lnc",""),"lit":b0.get("lit",""),"dist":b0.get("dist",""),
      "take":round(b0.get("tok",0)/b0.get("ds",1),6) if b0.get("type")=="comp" and b0.get("ds") else "",
      "MOK":int(ok),"WALK":int(walk_ok),"DET":int(det),"sha":h,"perr":perr,
      "pred_enc":pred_enc if pred_enc is not None else "",
      "dt_ms":int((time.time()-t0)*1000)}
    # extra decode tests for overrun guard
    xtra=""
    if extra_decode_tests and elib>0 and len(inp)>0:
        n=len(inp)
        esrc=ctypes.create_string_buffer(enc,len(enc))
        # dst-1
        o1=ctypes.create_string_buffer(n)
        r1=lib.compression_decode_buffer(o1,n-1,esrc,elib,None,algo)
        p1=bytes(o1.raw[:r1])==bytes(inp[:r1]) if r1>0 else (r1==0)
        # dst+64, check beyond untouched (fill 0xCC)
        o2=ctypes.create_string_buffer(n+64)
        for i in range(n,n+64): o2[i]=0xCC
        r2=lib.compression_decode_buffer(o2,n+64,esrc,elib,None,algo)
        beyond=bytes(o2.raw[n:n+64])
        xtra=f"dst-1:ret={r1} prefix_ok={int(p1)}; dst+64:ret={r2} beyond_intact={int(beyond==bytes([0xCC])*64)}"
        row["xtra"]=xtra
    else:
        row["xtra"]=""
    # head hex for transcript (first 32B)
    row["head"]=enc[:32].hex(" ") if enc else ""
    return row,enc,inp
FIELDS=["cid","algo","TOTAL","enc","nB","B1","eB1","type0","flags","modes","tok","lnc","lit","dist","take","MOK","WALK","DET","sha","perr","pred_enc","dt_ms","xtra","head"]
def write_csv(path,rows):
    with open(path,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        w.writeheader()
        for r in rows: w.writerow({k:r.get(k,"") for k in FIELDS})
if __name__=="__main__":
    print("harness selftest")
    print("dec_scratch E05:",lib.compression_decode_scratch_buffer_size(E05))
    print("enc_scratch E05:",lib.compression_encode_scratch_buffer_size(E05))
    for n in [0,1,2,22]:
        r,e,i=cell_run(f"self-{n}",gen_run(n))
        print(r)
