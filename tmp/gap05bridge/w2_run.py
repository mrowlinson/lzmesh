# w2_run.py — W2 30-cell battery. encodes + parses + round-trips.
import os, random, subprocess, json
from parse import parse_stream
OUT="cells/w2"; os.makedirs(OUT,exist_ok=True)
WORDS="the quick brown fox jumps over lazy dog lzmesh huffman match distance token literal ".split()
def text(n,seed):
    r=random.Random(seed); b=bytearray()
    while len(b)<n:
        w=r.choice(WORDS); b+=w.encode()+b" "
        if len(b)%256<8: b+=bytes([seed&0xFF])
    return bytes(b[:n])
def randb(n,seed):
    r=random.Random(seed); return bytes(r.randrange(256) for _ in range(n))
def zeros(n): return b"\x00"*n
def binpat(n,seed):
    return bytes([(i*7+seed)%16 for i in range(n)])
def run_cell(cid, data, sel):
    ib=f"{OUT}/{cid}.in"; ob=f"{OUT}/{cid}.out"; sc=f"{OUT}/{cid}.escr"
    open(ib,"wb").write(data)
    r=subprocess.run(["./enc",ib,ob,f"{sel:x}",sc],capture_output=True,text=True)
    encline=r.stdout.splitlines()[0] if r.stdout else "?"
    out=open(ob,"rb").read()
    try:
        blocks,end=parse_stream(out)
        ps=[]
        for b in blocks:
            if b[0]=="COMP":
                _,pos,ds,boff,foff,rr=b
                ps.append(f"ds={ds} modes={rr['modes']} counts={rr['counts']} ib={rr.get('ib')} lanes={rr.get('lanelens')} pad_ok={rr.get('pad_ok')} huffmax={[h[1]['tmax'] for h in rr.get('huff',[])]} err={rr.get('parse_err')}")
            elif b[0]=="RAW": ps.append(f"RAW ds={b[2]}")
            else: ps.append("END")
    except Exception as e: ps=[f"PARSE-ERR {e!r}"]
    # round-trip: decode out, compare to in
    d=subprocess.run(["./dec",ob,ib],capture_output=True,text=True)
    mok=d.stdout.splitlines()[0] if d.stdout else "?"
    # encoder scratch stats
    try:
        es=open(sc,"rb").read() if os.path.exists(sc) else b""
        nz=sum(1 for x in es if x!=0)
    except: nz=-1
    # decoder scratch stale: decode with zeroed scratch dump
    dscr=f"{OUT}/{cid}.dscr"
    subprocess.run(["./dec",ob,ib,dscr],capture_output=True)
    try:
        dsb=open(dscr,"rb").read()
        dnz=sum(1 for x in dsb if x!=0)
        didx=[i for i,x in enumerate(dsb) if x!=0]
        dext=(min(didx),max(didx)) if didx else (-1,-1)
    except: dnz=-1; dext=(-1,-1)
    return {"enc":encline,"outlen":len(out),"blocks":ps,"rt":mok,"escr_nz":nz,"dscr_nz":dnz,"dscr_ext":dext}
cells={}
# R
cells["R00"]=(randb(1024,0),0xE05); cells["R01"]=(zeros(1024),0xE05)
cells["R02"]=(text(4096,0),0xE05); cells["R03"]=(randb(10240,0),0xE05)
cells["R04"]=(randb(100,0),0xE05); cells["R05"]=(randb(500,0),0xE05)
cells["R06"]=(randb(2048,0),0xE05); cells["R07"]=(randb(8192,0),0xE05)
cells["R08"]=(text(4096,0),0xE00)
# R09 determinism: run twice
# R10 null scratch
# T
cells["T00"]=(text(4096,0),0xE05); cells["T01"]=(randb(4096,0),0xE05)
cells["T02"]=(zeros(4096),0xE05); cells["T03"]=(binpat(4096,3),0xE05)
cells["T04"]=(text(4096,0),0xE00); cells["T05"]=(text(4096,0),0xE01)
cells["T06"]=(text(4096,0),0xE09); cells["T07"]=(text(4096,1),0xE05)
cells["T08"]=(text(200000,0),0xE05); cells["T09"]=(randb(200000,0),0xE05)
# Q single-match
base=randb(20000,7)
for i,D in enumerate([256,1024,4096,16384]):
    b=bytearray(base); P=18000
    b[P:P+100]=b[P-D:P-D+100]
    cells[f"Q0{i}"]=(bytes(b),0xE05)
# Q swap
for i,seed in [(4,11),(5,11),(6,22),(7,22)]:
    A=text(1024,seed); B=randb(1024,seed)
    cells[f"Q0{i}"]=(A+B if i in (4,6) else B+A,0xE05)
log=["# W2 LOG — BEHAV-FORGE-B (30 cells). Flushed post-run.",""]
for cid,(data,sel) in sorted(cells.items()):
    r=run_cell(cid,data,sel)
    log.append(f"## {cid} sel=0x{sel:x} inlen={len(data)} {r['enc']} outlen={r['outlen']} rt={r['rt']} escr_nz={r['escr_nz']} dscr_nz={r['dscr_nz']} dscr_ext={r['dscr_ext']}")
    for b in r["blocks"][:6]: log.append(f"  {b}")
    log.append("")
# R09: second encode of R02 input, compare
a=open(f"{OUT}/R02.out","rb").read(); sa=open(f"{OUT}/R02.escr","rb").read()
open(f"{OUT}/R09.in","wb").write(text(4096,0))
subprocess.run(["./enc",f"{OUT}/R09.in",f"{OUT}/R09.out","e05",f"{OUT}/R09.escr"],capture_output=True)
b=open(f"{OUT}/R09.out","rb").read(); sb=open(f"{OUT}/R09.escr","rb").read()
log.append(f"## R09 determinism out_ident={a==b} scr_ident={sa==sb} outlen={len(b)}")
log.append("")
# R10: null scratch
subprocess.run(["./enc",f"{OUT}/R09.in",f"{OUT}/R10.out","e05","none", "1"],capture_output=True)
c=open(f"{OUT}/R10.out","rb").read()
log.append(f"## R10 null-vs-explicit same={a==c} nulllen={len(c)}")
log.append("")
# R11: residue — compare R00 escr vs R04 escr structure + lane pads from parses
log.append("## R11 rollback-residue: see per-cell escr_nz + pad_ok above; verdict in GAP05BRIDGE (needs lane-byte forensics).")
open("waves/W2-LOG.md","w").write("\n".join(log))
print("wrote W2-LOG", len(log), "lines")
