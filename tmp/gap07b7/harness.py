#!/usr/bin/env python3
# gap07b7 own dlopen harness + own block parser. No spec code copied. Behavior from Part A S2/S4.
import ctypes, hashlib, json, os, struct, sys, time
HERE=os.path.dirname(os.path.abspath(__file__))
LIB="/usr/lib/libcompression.dylib"
lib=ctypes.CDLL(LIB)
lib.compression_encode_buffer.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_encode_buffer.restype=ctypes.c_size_t
lib.compression_decode_buffer.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
lib.compression_decode_buffer.restype=ctypes.c_size_t
lib.compression_encode_scratch_buffer_size.argtypes=[ctypes.c_int]
lib.compression_encode_scratch_buffer_size.restype=ctypes.c_size_t
lib.compression_decode_scratch_buffer_size.argtypes=[ctypes.c_int]
lib.compression_decode_scratch_buffer_size.restype=ctypes.c_size_t
E00=0xE00;E01=0xE01;E05=0xE05;E09=0xE09

def xrand(n,seed):
    x=seed&0xffffffff or 1
    out=bytearray()
    while len(out)<n:
        x^=(x<<13)&0xffffffff; x&=0xffffffff
        x^=(x>>17); x&=0xffffffff
        x^=(x<<5)&0xffffffff; x&=0xffffffff
        out+=struct.pack('<I',x)
    return bytes(out[:n])

SENT=b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "
def textbytes(n):
    rep=(SENT*((n//len(SENT))+1))[:n]
    return rep

def perbytes(n,pat):
    return (pat*((n//len(pat))+1))[:n]

def sha(b): return hashlib.sha256(b).hexdigest()[:16]

def hexhead(b,n=64):
    h=b[:n].hex(' ')
    if len(b)>n: h+=f" ...(+{len(b)-n}B)"
    return h

def encode(src,alg):
    dstlen=len(src)+65536+64
    dst=ctypes.create_string_buffer(dstlen)
    # ctypes c_char_p from bytes needs buffer; use string buffers
    sbuf=ctypes.create_string_buffer(src,len(src) if src else 1)
    # empty input: pass dummy ptr + size 0
    sptr=ctypes.cast(sbuf,ctypes.c_char_p)
    n=lib.compression_encode_buffer(dst,dstlen,sptr,len(src),None,alg)
    return n,bytes(dst.raw[:n]) if n>0 else (n,b"")

def decode(enc,dstcap,alg):
    dst=ctypes.create_string_buffer(dstcap if dstcap>0 else 1)
    ebuf=ctypes.create_string_buffer(enc,len(enc) if enc else 1)
    eptr=ctypes.cast(ebuf,ctypes.c_char_p)
    n=lib.compression_decode_buffer(dst,dstcap,eptr,len(enc),None,alg)
    return n,bytes(dst.raw[:n]) if n>0 else (n,b"")

def parse_walk(enc):
    # own S2.8 walk. returns dict blocks/endpos/sumds/ok/err
    blocks=[]; pos=0; L=len(enc); err=None
    while True:
        if pos>=L: err=f"no-terminator pos={pos} L={L}"; break
        tag=enc[pos]
        if tag==0xFF:
            pos+=1; break
        elif tag==0x00:
            if pos+5>L: err="raw-hdr-trunc"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            blocks.append({"type":"R","pos":pos,"ds":ds,"len":5+ds})
            pos+=5+ds
        elif tag==0x01:
            if pos+9>L: err="comp-hdr-trunc"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            boff=struct.unpack_from('<H',enc,pos+5)[0]
            foff=struct.unpack_from('<H',enc,pos+7)[0]
            blen=foff+10
            b={"type":"C","pos":pos,"ds":ds,"boff":boff,"foff":foff,"len":blen,"S":ds-foff-5}
            # footer if present
            if pos+foff+10<=L:
                fl=pos+foff
                flags,tok,ln,lit,dist=struct.unpack_from('<HHHHH',enc,fl)
                b["footer"]={"flags":flags,"tok":tok,"len":ln,"lit":lit,"dist":dist}
            blocks.append(b)
            pos+=blen
        else:
            err=f"badtag {tag:#x} at {pos}"; break
        if pos>L: err="overrun"; break
    sumds=sum(b["ds"] for b in blocks)
    ok=(err is None and pos==L)
    return {"blocks":blocks,"endpos":pos,"L":L,"sumds":sumds,"trailing":L-pos,"ok":ok,"err":err}

def forge_Sneg(ds):
    # builder per PREDICT B01-B06. foff=16 always, br7B.
    assert 16<=ds<=21
    extra=ds-10
    br=bytes([0x41,0x07,0xFF])+struct.pack('<I',extra)
    assert len(br)==7
    hdr=bytes([0x01])+struct.pack('<IHH',ds,16,16)
    footer=struct.pack('<HHHHH',0x0009,1,5,1,0)
    blk=hdr+br+footer
    assert len(blk)==26
    return blk+bytes([0xFF])

def run_cell(cid,src,alg,pred,mode="enc"):
    t0=time.time()
    rec={"id":cid,"alg":hex(alg),"n":len(src),"pred":pred,"mode":mode}
    if mode=="enc":
        en,enc=encode(src,alg)
        rec["enc_len"]=en; rec["enc_sha"]=sha(enc) if en else "-"
        rec["enc_hex"]=hexhead(enc,48)
        w=parse_walk(enc) if en else {"blocks":[],"endpos":0,"L":0,"sumds":0,"trailing":0,"ok":False,"err":"enc0"}
        rec["walk"]=[f"{b['type']}{b['ds']}" + (f"/foff{b['foff']}/S{b['S']}" if b['type']=='C' else "") for b in w["blocks"]]+["FF"]
        rec["walk_ok"]=w["ok"]; rec["walk_err"]=w["err"]; rec["sumds"]=w["sumds"]; rec["trailing"]=w["trailing"]
        rec["blocks"]=w["blocks"]
        if en>0:
            dn,dec=decode(enc,len(src),alg)
            rec["dec_len"]=dn
            rec["mok"]=(dn==len(src) and dec==src)
            if not rec["mok"]:
                # find first diff
                nd=min(len(dec),len(src))
                fd=next((i for i in range(nd) if dec[i]!=src[i]),nd)
                rec["firstdiff"]=fd
        else:
            rec["dec_len"]=0; rec["mok"]=False
    else: # forge decode cell: src is the forged stream, ds known
        enc=src
        w=parse_walk(enc)
        rec["walk"]=[f"{b['type']}{b['ds']}"+(f"/foff{b['foff']}/S{b['S']}" if b['type']=='C' else "") for b in w["blocks"]]+["FF"]
        rec["enc_len"]=len(enc); rec["enc_hex"]=enc.hex(' '); rec["enc_sha"]=sha(enc)
        rec["blocks"]=w["blocks"]; rec["walk_ok"]=w["ok"]; rec["walk_err"]=w["err"]; rec["sumds"]=w["sumds"]
        ds=w["blocks"][0]["ds"] if w["blocks"] else 0
        dn,dec=decode(enc,ds,alg)
        rec["dec_len"]=dn
        # expected plaintext: 'A'*ds
        exp=b"A"*ds
        rec["mok"]=(dn==ds and dec==exp)
        rec["dec_hex"]=hexhead(dec,32) if dn else "-"
    rec["ms"]=round((time.time()-t0)*1000,1)
    return rec

def main():
    out=[]; log=[]
    def emit(s):
        print(s,flush=True); log.append(s)
    emit(f"# gap07b7 run start {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())} lib={LIB}")
    emit(f"# scratch dec E05={lib.compression_decode_scratch_buffer_size(E05)} enc E05={lib.compression_encode_scratch_buffer_size(E05)}")
    # Group A
    Acells=[
        ("A01",xrand(100,1),E05,"[R100]+FF enc106 MOK"),
        ("A02",xrand(500,1),E05,"[R500]+FF enc506 MOK"),
        ("A03",xrand(1000,1),E05,"[R1000]+FF enc1006 MOK"),
        ("A04",xrand(5000,1),E05,"[R5000]+FF enc5006 MOK"),
        ("A05",xrand(9500,1),E05,"[R9500]+FF enc9506 MOK"),
        ("A06",xrand(9503,1),E05,"[R9503]+FF enc9509 MOK"),
        ("A07",xrand(10000,1),E05,"[R10000]+FF enc10006 MOK"),
        ("A08",xrand(22028,1),E05,"[R22028]+FF enc22034 MOK"),
        ("A09",xrand(1000,1),E00,"[R1000]+FF enc1006 MOK"),
        ("A10",xrand(10000,1),E00,"[R10000]+FF enc10006 MOK"),
        ("A11",xrand(1000,2),E01,"[R1000]+FF enc1006 MOK"),
        ("A12",xrand(10000,2),E09,"[R10000]+FF enc10006 MOK"),
        ("A13",perbytes(1000,b"ABCDEFGH"),E05,"[C1000] enc<1000 MOK"),
        ("A14",perbytes(10000,b"ABCDEFGH"),E05,"[C..] enc<10000 MOK"),
        ("A15",textbytes(5000),E05,"[C..] enc<5000 MOK"),
        ("A16",textbytes(50000),E05,"multi-C enc<50000 MOK"),
    ]
    # A17-A20 embedded matches
    base=xrand(1000,3)
    for cid,L in [("A17",8),("A18",9),("A19",12),("A20",40)]:
        b=bytearray(base); b[500:500+L]=b[100:100+L]
        pred="[R1000]+FF enc1006 MOK" if L==8 else "[C1000] enc<1006 MOK"
        Acells.append((cid,bytes(b),E05,pred))
    for cid,src,alg,pred in Acells:
        r=run_cell(cid,src,alg,pred,"enc"); out.append(r)
        emit(f"{cid} enc={r['enc_len']} walk={' '.join(r['walk'])} wok={r['walk_ok']} sum={r['sumds']} dec={r.get('dec_len')} mok={r.get('mok')} sha={r['enc_sha']}")
    # Group B forges
    for cid,ds,pred in [("B01",21,"ACCEPT dec21 MOK"),("B02",20,"ACCEPT dec20 MOK"),("B03",19,"ACCEPT dec19 MOK"),("B04",18,"ACCEPT dec18 MOK"),("B05",17,"ACCEPT dec17 MOK"),("B06",16,"REJECT dec0")]:
        f=forge_Sneg(ds)
        r=run_cell(cid,f,E05,pred,"dec"); out.append(r)
        emit(f"{cid} ds={ds} D={16-ds+5} dec={r['dec_len']} mok={r['mok']} bytes={r['enc_hex']}")
    # B07: match sweep min-S
    emit("# B07 sweep start")
    minS=None; mincell=None; b07mok=True; b07n=0
    for s in range(10,30):
        for L in [9,12,20,40,60]:
            b=bytearray(xrand(1000,s)); b[500:500+L]=b[100:100+L]
            en,enc=encode(bytes(b),E05)
            w=parse_walk(enc)
            dn,dec=decode(enc,1000,E05)
            mok=(dn==1000 and dec==bytes(b))
            b07mok=b07mok and mok; b07n+=1
            for blk in w["blocks"]:
                if blk["type"]=="C":
                    if minS is None or blk["S"]<minS: minS=blk["S"]; mincell=(s,L,en,w["blocks"])
    rb07={"id":"B07","alg":hex(E05),"n":1000,"pred":"all C S>=1, MOK all","mode":"sweep","cells":b07n,"minS":minS,"mincell":str(mincell)[:300],"mok_all":b07mok}
    out.append(rb07); emit(f"B07 cells={b07n} minS={minS} mok_all={b07mok} mincell={str(mincell)[:200]}")
    # B08 text sweep
    emit("# B08 sweep start")
    minS=None; b08mok=True; b08n=0
    for n in [1000,5000,10000,20000]:
        for rep in range(5):
            src=textbytes(n+rep)
            en,enc=encode(src,E05); w=parse_walk(enc)
            dn,dec=decode(enc,len(src),E05); b08mok=b08mok and (dn==len(src) and dec==src); b08n+=1
            for blk in w["blocks"]:
                if blk["type"]=="C" and (minS is None or blk["S"]<minS): minS=blk["S"]
    out.append({"id":"B08","pred":"all C S>=1","mode":"sweep","cells":b08n,"minS":minS,"mok_all":b08mok})
    emit(f"B08 cells={b08n} minS={minS} mok_all={b08mok}")
    # B09 per sweep
    emit("# B09 sweep start")
    minS=None; b09mok=True; b09n=0
    for pat in [b"ABCDEFGH",b"ABCD",b"A"*1+b"B"*7]:
        for n in [1000,5000,10000,20000]:
            src=perbytes(n,pat)
            en,enc=encode(src,E05); w=parse_walk(enc)
            dn,dec=decode(enc,len(src),E05); b09mok=b09mok and (dn==len(src) and dec==src); b09n+=1
            for blk in w["blocks"]:
                if blk["type"]=="C" and (minS is None or blk["S"]<minS): minS=blk["S"]
    out.append({"id":"B09","pred":"all C S>=1","mode":"sweep","cells":b09n,"minS":minS,"mok_all":b09mok})
    emit(f"B09 cells={b09n} minS={minS} mok_all={b09mok}")
    # B10 pure rand
    emit("# B10 sweep start")
    b10ok=True; b10rows=[]
    for n in [1000,5000,10000,32000,64000]:
        src=xrand(n,7); en,enc=encode(src,E05); w=parse_walk(enc)
        dn,dec=decode(enc,n,E05); mok=(dn==n and dec==src)
        single=(len(w["blocks"])==1 and w["blocks"][0]["type"]=="R" and en==n+6)
        b10ok=b10ok and mok and single
        b10rows.append((n,en,single,mok))
    out.append({"id":"B10","pred":"[R]+FF enc=n+6 all","mode":"sweep","rows":str(b10rows),"ok":b10ok})
    emit(f"B10 rows={b10rows} ok={b10ok}")
    # Group C
    R1=xrand(5120,21); R2=xrand(5120,22)
    Ccells=[("C01",20000),("C02",20001),("C03",19999),("C04",10000),("C05",10001),("C06",5000),("C07",5001),("C08",1000),("C09",1001)]
    for cid,m in Ccells:
        src=R1+b"A"*m+R2
        r=run_cell(cid,src,E05,"[R,C,R]+FF MOK","enc"); out.append(r)
        emit(f"{cid} m={m} n={len(src)} enc={r['enc_len']} walk={' '.join(r['walk'])} dec={r.get('dec_len')} mok={r.get('mok')}")
    src=R1+textbytes(8000)+R2
    r=run_cell("C10",src,E05,"[R,C,R]+FF MOK","enc"); out.append(r)
    emit(f"C10 n={len(src)} enc={r['enc_len']} walk={' '.join(r['walk'])} mok={r.get('mok')}")
    # Group D
    for cid,n in [("D01",70000),("D02",75000),("D03",80000),("D04",80033),("D05",80034),("D06",80035),("D07",85000),("D08",100000)]:
        src=textbytes(n)
        pred={ "D01":"3blk","D02":"3blk","D03":"3blk","D04":"3blk","D05":"4blk flip","D06":"4blk","D07":"4blk","D08":"4-5blk"}[cid]
        r=run_cell(cid,src,E05,pred+" MOK","enc"); out.append(r)
        emit(f"{cid} n={n} enc={r['enc_len']} nblk={len(r['blocks'])} walk={' '.join(r['walk'])} mok={r.get('mok')}")
    # Group E
    for cid,n in [("E01",9500),("E02",9501),("E03",9502),("E04",9503),("E05",9504),("E06",9505)]:
        src=xrand(n,31)
        r=run_cell(cid,src,E05,f"[R]+FF enc{n+6} MOK","enc"); out.append(r)
        emit(f"{cid} n={n} enc={r['enc_len']} walk={' '.join(r['walk'])} mok={r.get('mok')}")
    for cid,isl in [("E07",500),("E08",1000),("E09",2000),("E10",5000),("E11",10000),("E12",20000)]:
        src=xrand(9000,32)+b"A"*isl+xrand(9000,33)
        pred="[R]+FF collapse MOK" if isl<=2000 else "multi kept enc<n MOK"
        r=run_cell(cid,src,E05,pred,"enc"); out.append(r)
        emit(f"{cid} isl={isl} n={len(src)} enc={r['enc_len']} walk={' '.join(r['walk'])} mok={r.get('mok')}")
    # write outputs
    with open(os.path.join(HERE,"results.jsonl"),"w") as f:
        for r in out: f.write(json.dumps(r)+"\n")
    with open(os.path.join(HERE,"run.log"),"w") as f:
        f.write("\n".join(log)+"\n")
    emit(f"# gap07b7 run end cells={len(out)}")
if __name__=="__main__":
    main()
