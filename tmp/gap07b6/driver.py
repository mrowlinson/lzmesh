#!/usr/bin/env python3
"""gap07b6 driver — own block parser + cell runner. Writes only under tmp/gap07b6/."""
import os, sys, subprocess, hashlib, random, struct

ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, "work")
HARNESS = os.path.join(ROOT, "harness")
CELLS_LOG = os.path.join(ROOT, "cells.log")
FULL_LOG = os.path.join(ROOT, "full.log")
BASE = 16384

os.makedirs(WORK, exist_ok=True)

def prng_bytes(seed, n):
    return random.Random(seed).randbytes(n)

def zeros(n): return b"\x00"*n
def ones(n): return b"\x41"*n
def c0fill(n): return b"\xC0"*n
def per8(n):
    pat = b"ABCDEFGH"
    return (pat*((n+7)//8))[:n]
def text_bytes(n):
    pat = b"The quick brown fox jumps over the lazy dog. "
    return (pat*((n+len(pat)-1)//len(pat)))[:n]

def tail3_override(base: bytes, tail: bytes):
    assert len(tail)==3 and len(base)>=3
    return base[:-3]+tail

def repeat_insert(base: bytes, src_off: int, dst_off: int, ln: int):
    b = bytearray(base)
    seg = bytes(b[src_off:src_off+ln])
    b[dst_off:dst_off+ln] = seg
    return bytes(b)

def parse_blocks(enc: bytes):
    """Own S2.8 walk. Returns (blocks, end_pos, err). blocks: list of dicts."""
    blocks=[]; pos=0; n=len(enc); err=""
    while True:
        if pos>=n:
            err=f"no-FF ran-out pos={pos} n={n}"; break
        tag=enc[pos]
        if tag==0xFF:
            pos+=1
            if pos!=n:
                err=f"trailing after FF pos={pos} n={n}"
            break
        elif tag==0x00:
            if pos+5>n:
                err=f"raw hdr trunc pos={pos}"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            enclen=5+ds
            if pos+enclen>n:
                err=f"raw overrun pos={pos} ds={ds} n={n}"; break
            blocks.append({"tag":0,"pos":pos,"ds":ds,"enclen":enclen})
            pos+=enclen
        elif tag==0x01:
            if pos+9>n:
                err=f"comp hdr trunc pos={pos}"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            bo=struct.unpack_from('<H',enc,pos+5)[0]
            fo=struct.unpack_from('<H',enc,pos+7)[0]
            enclen=fo+10
            if pos+enclen>n:
                err=f"comp overrun pos={pos} fo={fo} n={n}"; break
            fpos=pos+fo
            if fpos+10>pos+enclen:
                err=f"footer outside pos={pos} fo={fo}"; break
            flags,tok,ln,lit,dist=struct.unpack_from('<HHHHH',enc,fpos)
            m_lit=flags&7; m_tok=(flags>>3)&7; m_len=(flags>>6)&7; m_dis=(flags>>9)&7; res=(flags>>12)&15
            blocks.append({"tag":1,"pos":pos,"ds":ds,"enclen":enclen,"bo":bo,"fo":fo,
                           "flags":flags,"tok":tok,"ln":ln,"lit":lit,"dist":dist,
                           "m":(m_lit,m_tok,m_len,m_dis),"res":res,"fpos":fpos})
            pos+=enclen
        else:
            err=f"badtag {tag:#x} pos={pos}"; break
        if len(blocks)>50:
            err="too-many-blocks"; break
    return blocks,pos,err

def run_cell(cid, sel, data: bytes, note=""):
    in_p=os.path.join(WORK,f"{cid}.bin")
    enc_p=os.path.join(WORK,f"{cid}.enc")
    dec_p=os.path.join(WORK,f"{cid}.dec")
    with open(in_p,"wb") as f: f.write(data)
    cmd=[HARNESS,f"{sel:X}",in_p,enc_p,dec_p]
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
        out=(r.stdout or "").strip()+" | "+(r.stderr or "").strip()
        rc=r.returncode
    except Exception as ex:
        out=f"EXC {ex}"; rc=99
    # read enc/dec
    try:
        with open(enc_p,"rb") as f: enc=f.read()
    except: enc=b""
    try:
        with open(dec_p,"rb") as f: dec=f.read()
    except: dec=b""
    # parse harness stdout: enc_len=.. dec_len=.. fallback=.. mok=..
    h_enc=h_dec=fb=mokh=-1
    try:
        parts=out.split("|")[0].split()
        for p in parts:
            if p.startswith("enc_len="): h_enc=int(p.split("=")[1])
            elif p.startswith("dec_len="): h_dec=int(p.split("=")[1])
            elif p.startswith("fallback="): fb=int(p.split("=")[1])
            elif p.startswith("mok="): mokh=int(p.split("=")[1])
    except: pass
    blocks,endp,perr=parse_blocks(enc) if enc else ([],0,"empty-enc")
    sumds=sum(b["ds"] for b in blocks)
    mok2=1 if (len(dec)==len(data) and dec==data) else 0
    # note: harness dec file contains dec_len bytes; if mok, dec==data
    # if harness fallback, sel used for decode differs; still MOK counts
    sha=hashlib.sha256(enc).hexdigest()[:8] if enc else "empty"
    nb=len(blocks)
    fb_str="none"
    sb_str="none"
    o_raw="NA"; o_enc="NA"
    if blocks:
        b0=blocks[0]
        if b0["tag"]==0:
            fb_str=f"R ds={b0['ds']} el={b0['enclen']}"
        else:
            fb_str=(f"C ds={b0['ds']} el={b0['enclen']} bo={b0['bo']} fo={b0['fo']} "
                    f"fl={b0['flags']:04x} m={b0['m']} tok={b0['tok']} ln={b0['ln']} lit={b0['lit']} dis={b0['dist']} res={b0['res']}")
        if len(data)>BASE:
            o_raw=b0["ds"]-BASE
            o_enc=b0["enclen"]-BASE
    if len(blocks)>1:
        b1=blocks[1]
        if b1["tag"]==0: sb_str=f"R ds={b1['ds']} el={b1['enclen']}"
        else: sb_str=f"C ds={b1['ds']} el={b1['enclen']} fl={b1['flags']:04x}"
        if len(blocks)>2:
            sb_str+=f" +{len(blocks)-2}more"
    line=(f"{cid} sel={sel:X} n={len(data)} enc={len(enc)} NB={nb} FB[{fb_str}] SB[{sb_str}] "
          f"sumds={sumds} dec={len(dec)} mokH={mokh} mokP={mok2} fb={fb} Oraw={o_raw} Oenc={o_enc} "
          f"sha={sha} rc={rc} perr={perr or 'ok'} note={note}")
    # full log: hex head + footer
    hexhead=enc[:64].hex(" ") if enc else ""
    foot=""
    if blocks and blocks[0]["tag"]==1:
        fpos=blocks[0]["pos"]+blocks[0]["fo"]
        foot=enc[fpos:fpos+10].hex(" ") if fpos+10<=len(enc) else "short"
    full=(f"=== {cid} ===\ncmd={' '.join(cmd)}\nstdout={out} rc={rc}\n{line}\nenc_head64={hexhead}\n"
          f"fb_footer={foot}\n")
    # also dump all blocks ds/enclen
    if blocks:
        full+=f"blocks={[(b['tag'],b['ds'],b['enclen']) for b in blocks]} endp={endp} enclen={len(enc)}\n"
    with open(CELLS_LOG,"a") as f: f.write(line+"\n")
    with open(FULL_LOG,"a") as f: f.write(full+"\n")
    print(line,flush=True)
    return {"cid":cid,"sel":sel,"n":len(data),"enc_len":len(enc),"NB":nb,"blocks":blocks,
            "sumds":sumds,"dec_len":len(dec),"mok":mok2,"mokH":mokh,"Oraw":o_raw,"Oenc":o_enc,
            "sha":sha,"perr":perr,"enc":enc}

def main():
    # fresh logs
    for p in (CELLS_LOG,FULL_LOG):
        try: os.remove(p)
        except: pass
    E00=0xE00; E01=0xE01; E05=0xE05
    results={}
    # Phase E: BASE+2..+59 PRNG seed1 E00
    print("## Phase E E00 BASE+2..59",flush=True)
    for d in range(2,60):
        cid=f"E{d:02d}"
        n=BASE+d
        data=prng_bytes(1,n)
        r=run_cell(cid,E00,data,note=f"d={d}")
        results[cid]=r
    # compute C0: FB.ds of E20 (or median of E phase FB.ds where NB>=1)
    ds_list=[results[f"E{d:02d}"]["blocks"][0]["ds"] for d in range(2,60) if results[f"E{d:02d}"]["blocks"]]
    # median
    sds=sorted(ds_list)
    C0=sds[len(sds)//2] if sds else BASE
    # most common?
    import collections
    cnt=collections.Counter(ds_list)
    C0_mode=cnt.most_common(1)[0][0] if cnt else C0
    print(f"## C0 median={C0} mode={C0_mode} uniq={sorted(cnt.items())[:10]} total_uniq={len(cnt)}",flush=True)
    with open(FULL_LOG,"a") as f: f.write(f"## C0 median={C0} mode={C0_mode} counter={dict(cnt)}\n")
    C0=C0_mode
    # Phase O
    print("## Phase O origin",flush=True)
    n0=BASE+20
    base_prng=prng_bytes(1,n0)
    run_cell("O01",E00,tail3_override(base_prng,b"\x00\x00\x00"),"tail3-00")
    run_cell("O02",E00,tail3_override(base_prng,b"\xff\xff\xff"),"tail3-FF")
    run_cell("O03",E00,tail3_override(base_prng,b"AAA"),"tail3-41")
    run_cell("O04",E00,tail3_override(base_prng,b"\xC0\xC0\xC0"),"tail3-C0")
    run_cell("O05",E00,c0fill(n0),"c0-full")
    h1k=c0fill(1024)+prng_bytes(1,n0)[1024:]
    # ensure len n0: prng base already n0, replace head
    b1=bytearray(base_prng); b1[:1024]=b"\xC0"*1024; h1k=bytes(b1)
    run_cell("O06",E00,h1k,"c0-head1K")
    run_cell("O07",E00,prng_bytes(1,BASE+16),"n-4-minus")
    run_cell("O08",E00,prng_bytes(1,BASE+24),"n-4-plus")
    # 9B variants: copy 9B from off100 to off8192
    o09=repeat_insert(base_prng,100,8192,9)
    run_cell("O09",E00,o09,"9B-at-8K")
    o10=repeat_insert(base_prng,100,8192,8)
    run_cell("O10",E00,o10,"8B-at-8K")
    o11=repeat_insert(base_prng,100,8192,10)
    run_cell("O11",E00,o11,"10B-at-8K")
    # tail 9B: copy from 100 to n-9
    o12=repeat_insert(base_prng,100,n0-9,9)
    run_cell("O12",E00,o12,"9B-at-tail")
    run_cell("O13",E05,o09,"9B-E05-ctrl")
    run_cell("O14",E05,o10,"8B-E05-ctrl")
    ztail=bytearray(zeros(n0)); ztail[-3:]=b"ABC"; run_cell("O15",E00,bytes(ztail),"zero-tail3")
    run_cell("O16",E00,text_bytes(n0),"text-base")
    run_cell("O17",E00,per8(n0),"per8-base")
    run_cell("O18",E00,prng_bytes(2,n0),"seed2")
    run_cell("O19",E00,prng_bytes(3,n0),"seed3")
    run_cell("O20",E01,base_prng,"E01-same")
    # Phase C
    print("## Phase C content/trigger",flush=True)
    run_cell("C01",E00,zeros(n0),"ZERO-E00")
    run_cell("C02",E05,zeros(n0),"ZERO-E05")
    run_cell("C03",E00,ones(n0),"ONES-E00")
    run_cell("C04",E05,ones(n0),"ONES-E05")
    run_cell("C05",E00,text_bytes(n0),"TEXT-E00")
    run_cell("C06",E05,text_bytes(n0),"TEXT-E05")
    run_cell("C07",E00,prng_bytes(1,n0),"PRNG-E00-dupE20")
    run_cell("C08",E05,prng_bytes(1,n0),"PRNG-E05")
    run_cell("C09",E00,per8(n0),"PER8-E00")
    run_cell("C10",E05,per8(n0),"PER8-E05")
    run_cell("C11",E00,zeros(50000),"ZERO-50K-E00")
    run_cell("C12",E00,prng_bytes(1,50000),"PRNG-50K-E00")
    run_cell("C13",E00,text_bytes(50000),"TEXT-50K-E00")
    run_cell("C14",E00,prng_bytes(1,100000),"PRNG-100K-E00")
    run_cell("C15",E05,prng_bytes(1,100000),"PRNG-100K-E05")
    run_cell("C16",E00,prng_bytes(1,100),"small100-PRNG")
    run_cell("C17",E00,zeros(100),"small100-ZERO")
    run_cell("C18",E00,ones(22),"small22-ONES")
    run_cell("C19",E00,ones(21),"small21-ONES")
    # C20 adaptive: n=C0
    run_cell("C20",E00,prng_bytes(1,C0),f"n=C0={C0}")
    # Phase P
    print("## Phase P predictor",flush=True)
    run_cell("P01",E00,prng_bytes(9,n0),"seed9")
    run_cell("P02",E00,text_bytes(n0),"text")
    run_cell("P03",E00,prng_bytes(1,32768+BASE+20),"FB+SB+tail")
    run_cell("P04",E00,prng_bytes(1,BASE*2),"2xBASE")
    run_cell("P05",E00,prng_bytes(1,C0+1),f"n=C0+1={C0+1}")
    run_cell("P06",E00,prng_bytes(1,C0),f"n=C0={C0}-dupC20-diffseed1same")
    run_cell("P07",E00,zeros(n0),"ZERO")
    run_cell("P08",E00,prng_bytes(99,n0),"seed99")
    run_cell("P09",E00,prng_bytes(1,70000),"70K")
    run_cell("P10",E00,prng_bytes(1,200000),"200K")
    print("## DONE",flush=True)

if __name__=="__main__":
    main()
