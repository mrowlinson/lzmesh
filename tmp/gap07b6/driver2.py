#!/usr/bin/env python3
"""gap07b6 driver2 Phase2 — S/Z/T/Q/R. Own parser. Logs cells2/full2."""
import os, subprocess, hashlib, random, struct
ROOT=os.path.dirname(os.path.abspath(__file__))
WORK=os.path.join(ROOT,"work")
HARNESS=os.path.join(ROOT,"harness")
CELLS_LOG=os.path.join(ROOT,"cells2.log")
FULL_LOG=os.path.join(ROOT,"full2.log")
BASE=16384; C0c=16385
os.makedirs(WORK,exist_ok=True)

def prng_bytes(seed,n): return random.Random(seed).randbytes(n)
def ones(n): return b"\x41"*n
def zeros(n): return b"\x00"*n
def c0fill(n): return b"\xC0"*n
def per8(n):
    pat=b"ABCDEFGH"; return (pat*((n+7)//8))[:n]
def text_bytes(n):
    pat=b"The quick brown fox jumps over the lazy dog. "
    return (pat*((n+len(pat)-1)//len(pat)))[:n]
def text_shift(n,off=7):
    t=text_bytes(n+off); return t[off:off+n]

def parse_blocks(enc: bytes):
    blocks=[]; pos=0; n=len(enc); err=""
    while True:
        if pos>=n: err=f"no-FF pos={pos}"; break
        tag=enc[pos]
        if tag==0xFF:
            pos+=1
            if pos!=n: err=f"trailing {pos}!={n}"
            break
        elif tag==0x00:
            if pos+5>n: err="raw trunc"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            el=5+ds
            if pos+el>n: err=f"raw over {ds}"; break
            blocks.append({"tag":0,"pos":pos,"ds":ds,"enclen":el})
            pos+=el
        elif tag==0x01:
            if pos+9>n: err="comp trunc"; break
            ds=struct.unpack_from('<I',enc,pos+1)[0]
            bo=struct.unpack_from('<H',enc,pos+5)[0]
            fo=struct.unpack_from('<H',enc,pos+7)[0]
            el=fo+10
            if pos+el>n: err=f"comp over fo={fo}"; break
            fpos=pos+fo
            flags,tok,ln,lit,dist=struct.unpack_from('<HHHHH',enc,fpos)
            m=((flags&7),((flags>>3)&7),((flags>>6)&7),((flags>>9)&7)); res=(flags>>12)&15
            blocks.append({"tag":1,"pos":pos,"ds":ds,"enclen":el,"bo":bo,"fo":fo,"flags":flags,
                           "tok":tok,"ln":ln,"lit":lit,"dist":dist,"m":m,"res":res,"fpos":fpos})
            pos+=el
        else: err=f"badtag {tag:#x}"; break
        if len(blocks)>20: err="many"; break
    return blocks,pos,err

def run_cell(cid,sel,data,note=""):
    in_p=os.path.join(WORK,f"{cid}.bin"); enc_p=os.path.join(WORK,f"{cid}.enc"); dec_p=os.path.join(WORK,f"{cid}.dec")
    with open(in_p,"wb") as f: f.write(data)
    cmd=[HARNESS,f"{sel:X}",in_p,enc_p,dec_p]
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=60)
        out=(r.stdout or "").strip()+" | "+(r.stderr or "").strip(); rc=r.returncode
    except Exception as ex: out=f"EXC {ex}"; rc=99
    try:
        with open(enc_p,"rb") as f: enc=f.read()
    except: enc=b""
    try:
        with open(dec_p,"rb") as f: dec=f.read()
    except: dec=b""
    mokh=-1; fb=-1
    try:
        for p in out.split("|")[0].split():
            if p.startswith("mok="): mokh=int(p.split("=")[1])
            elif p.startswith("fallback="): fb=int(p.split("=")[1])
    except: pass
    blocks,endp,perr=parse_blocks(enc) if enc else ([],0,"empty")
    sumds=sum(b["ds"] for b in blocks)
    mok2=1 if (len(dec)==len(data) and dec==data) else 0
    sha=hashlib.sha256(enc).hexdigest()[:8] if enc else "empty"
    nb=len(blocks)
    if blocks:
        b0=blocks[0]
        if b0["tag"]==0: fb_str=f"R ds={b0['ds']} el={b0['enclen']}"
        else: fb_str=f"C ds={b0['ds']} el={b0['enclen']} bo={b0['bo']} fo={b0['fo']} fl={b0['flags']:04x} m={b0['m']} tok={b0['tok']} ln={b0['ln']} lit={b0['lit']} dis={b0['dist']}"
    else: fb_str="none"
    rest=""
    if len(blocks)>1:
        rest=" SB:" + ",".join([f"{'R' if b['tag']==0 else 'C'}{b['ds']}/{b['enclen']}" + (f"/{b['flags']:04x}" if b['tag']==1 else "") for b in blocks[1:]])
    line=f"{cid} sel={sel:X} n={len(data)} enc={len(enc)} NB={nb} FB[{fb_str}]{rest} sumds={sumds} dec={len(dec)} mokH={mokh} mokP={mok2} fb={fb} sha={sha} rc={rc} perr={perr or 'ok'} note={note}"
    hexhead=enc[:48].hex(" ") if enc else ""
    full=f"=== {cid} ===\ncmd={' '.join(cmd)}\nstdout={out} rc={rc}\n{line}\nenc_head48={hexhead}\nblocks={[(b['tag'],b['ds'],b['enclen']) for b in blocks]}\n\n"
    with open(CELLS_LOG,"a") as f: f.write(line+"\n")
    with open(FULL_LOG,"a") as f: f.write(full)
    print(line,flush=True)
    return {"cid":cid,"blocks":blocks,"enc":enc,"mok":mok2}

def main():
    for p in (CELLS_LOG,FULL_LOG):
        try: os.remove(p)
        except: pass
    E00=0xE00; E01=0xE01; E05=0xE05
    print("## Phase S PRNG 2..59",flush=True)
    for n in range(2,60):
        run_cell(f"S{n:02d}",E00,prng_bytes(1,n),f"n={n}")
    print("## Phase Z ONES 2..59",flush=True)
    for n in range(2,60):
        run_cell(f"Z{n:02d}",E00,ones(n),f"run n={n}")
    print("## Phase T TEXT C0c+d",flush=True)
    for d in range(2,60):
        n=C0c+d
        run_cell(f"T{d:02d}",E00,text_bytes(n),f"d={d} n={n}")
    print("## Phase Q origin compressible",flush=True)
    n0=BASE+20; baseT=text_bytes(n0)
    def tail3(b,t): return b[:-3]+t
    run_cell("Q01",E00,tail3(baseT,b"\x00\x00\x00"),"tail3-00")
    run_cell("Q02",E00,tail3(baseT,b"\xff\xff\xff"),"tail3-FF")
    run_cell("Q03",E00,tail3(baseT,b"\xC0\xC0\xC0"),"tail3-C0")
    b4=bytearray(baseT); b4[:1024]=b"\xC0"*1024; run_cell("Q04",E00,bytes(b4),"head1K-C0")
    def rins(b,so,do,ln):
        bb=bytearray(b); bb[do:do+ln]=bytes(bb[so:so+ln]); return bytes(bb)
    run_cell("Q05",E00,rins(baseT,100,8192,9),"9B-8K")
    run_cell("Q06",E00,rins(baseT,100,8192,8),"8B-8K")
    run_cell("Q07",E00,rins(baseT,100,8192,10),"10B-8K")
    run_cell("Q08",E00,rins(baseT,100,n0-9,9),"9B-tail")
    run_cell("Q09",E05,rins(baseT,100,8192,9),"9B-E05")
    run_cell("Q10",E05,rins(baseT,100,8192,8),"8B-E05")
    zb=bytearray(zeros(n0)); zb[-3:]=b"ABC"; run_cell("Q11",E00,bytes(zb),"ZERO-tailABC")
    zb2=bytearray(zeros(n0)); zb2[:1024]=prng_bytes(7,1024); run_cell("Q12",E00,bytes(zb2),"ZERO-headPRNG")
    run_cell("Q13",E00,tail3(per8(n0),b"\x00\x00\x00"),"PER8-tail00")
    cb=bytearray(c0fill(n0)); cb[-3:]=b"\x00\x00\x00"; run_cell("Q14",E00,bytes(cb),"C0-tail00")
    run_cell("Q15",E00,text_shift(n0,7),"TEXT-shift7")
    run_cell("Q16",E01,baseT,"TEXT-E01")
    qb17=bytearray(baseT); qb17[:1024]=prng_bytes(1,1024); run_cell("Q17",E00,bytes(qb17),"PRNG-head-TEXT-rest")
    # Q18: 1K TEXT + rest PRNG
    q18=text_bytes(1024)+prng_bytes(1,n0-1024); run_cell("Q18",E00,q18,"TEXT-head-PRNG-rest")
    qb19=bytearray(prng_bytes(1,n0)); qb19[:1024]=b"\xC0"*1024; run_cell("Q19",E00,bytes(qb19),"O06-dup")
    run_cell("Q20",E05,prng_bytes(1,50000),"PRNG50K-E05")
    print("## Phase R multi",flush=True)
    run_cell("R01",E00,text_bytes(100000),"TEXT100K")
    run_cell("R02",E00,text_bytes(200000),"TEXT200K")
    run_cell("R03",E00,zeros(200000),"ZERO200K")
    run_cell("R04",E00,zeros(100000),"ZERO100K")
    run_cell("R05",E00,text_bytes(49153),"49153-exact")
    run_cell("R06",E00,text_bytes(49154),"49154-plus1")
    run_cell("R07",E00,text_bytes(16385),"16385-exact")
    run_cell("R08",E00,text_bytes(16386),"16386-plus1")
    run_cell("R09",E00,text_bytes(70000),"TEXT70K")
    run_cell("R10",E00,prng_bytes(1,16385),"PRNG16385")
    print("## DONE2",flush=True)

if __name__=="__main__": main()
