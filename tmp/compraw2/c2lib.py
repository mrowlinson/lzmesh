"""c2lib — compraw2 shared helpers. sea/island gen + harness run + block parse."""
import os, subprocess, hashlib, struct
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw2"
ENC=os.path.join(ROOT,"compraw2_enc")
LOGS=os.path.join(ROOT,"logs")
TOTAL=8192
SEED=0xC0FFEE
def gen_sea(seed=SEED, n=TOTAL):
    from random import Random
    r=Random(seed)
    return bytes(r.getrandbits(8) for _ in range(n))
SEA_CACHE={}
def sea(seed=SEED):
    if seed not in SEA_CACHE: SEA_CACHE[seed]=gen_sea(seed)
    return SEA_CACHE[seed]
def plant(sea_bytes, pos, island: bytes):
    b=bytearray(sea_bytes); b[pos:pos+len(island)]=island; return bytes(b)
def island_bytes(kind, size, seed_extra=0):
    from random import Random
    if kind=="A": return b"A"*size
    if kind=="ZERO": return b"\x00"*size
    if kind=="FF": return b"\xff"*size
    if kind=="AB": return (b"AB"* ((size+1)//2))[:size]
    if kind=="ABC": return (b"ABC"* ((size+2)//3))[:size]
    if kind=="INCR": return bytes(i%256 for i in range(size))
    if kind=="RAND":
        r=Random(0x1234+seed_extra); return bytes(r.getrandbits(8) for _ in range(size))
    if kind=="COPY":
        # copy from sea start (matchable elsewhere)
        s=sea(); return s[100:100+size]
    raise ValueError(kind)
def run_cell(name, data: bytes, algo=0xE05, subdir="logs"):
    d=os.path.join(ROOT, subdir); os.makedirs(d, exist_ok=True)
    inp=os.path.join(d, name+".bin"); out=os.path.join(d, name+".lz"); log=os.path.join(d, name+".log")
    open(inp,"wb").write(data)
    p=subprocess.run([ENC, inp, out, hex(algo)], capture_output=True, text=True, timeout=30)
    txt=(p.stdout or "")+(p.stderr or "")
    open(log,"w").write(f"cmd: {ENC} {inp} {out} {hex(algo)}\nrc={p.returncode}\n"+txt)
    enc=b""
    if os.path.exists(out): enc=open(out,"rb").read()
    info=parse_stream(enc)
    # parse harness line
    h={}
    for tok in txt.replace("\n"," ").split():
        if tok.startswith("enc="): h["enc"]=tok
        if tok.startswith("dec="): h["dec"]=tok
        if tok.startswith("match="): h["match"]=tok
        if tok.startswith("enc_scratch="): h["esz"]=tok
        if tok.startswith("dec_scratch="): h["dsz"]=tok
    h["sha8"]=hashlib.sha256(enc).hexdigest()[:16] if enc else "-"
    return {"name":name,"enc":enc,"info":info,"hout":txt.strip().splitlines()[:6],"h":h,"log":log}
def parse_stream(enc: bytes):
    # returns dict: blocks list, verdict, enc_len, head16, footer str
    n=len(enc); pos=0; blocks=[]; ok=True
    while pos<n:
        tag=enc[pos]
        if tag==0xFF:
            blocks.append(("END",pos,1)); pos+=1; break
        elif tag==0x00:
            if pos+5>n: ok=False; break
            ds=struct.unpack_from("<I",enc,pos+1)[0]
            blocks.append(("RAW",pos,5+ds,ds)); pos+=5+ds
        elif tag==0x01:
            if pos+9>n: ok=False; break
            ds=struct.unpack_from("<I",enc,pos+1)[0]
            bo=struct.unpack_from("<H",enc,pos+5)[0]; fo=struct.unpack_from("<H",enc,pos+7)[0]
            blocks.append(("COMP",pos,fo+10,ds,bo,fo))
            pos+=fo+10
        else:
            blocks.append((f"BAD{tag:02x}",pos,0)); ok=False; break
    exact=(pos==n)
    # verdict: single-block? tags string
    tags="+".join(b[0] for b in blocks)
    head=enc[:16].hex(" ") if n else "-"
    foot=""
    for b in blocks:
        if b[0]=="COMP":
            _,po,bl,ds,bo,fo=b
            if po+fo+10<=n:
                fl,tc,lc,litc,dc=struct.unpack_from("<HHHHH",enc,po+fo)
                foot=f"flags=0x{fl:04x} t={tc} l={lc} L={litc} d={dc} bo={bo} fo={fo} blen={bl} ds={ds}"
            else: foot="footer-trunc"
    # single-block verdict CE/RE
    v="?"
    if len(blocks)==2 and blocks[0][0]=="RAW" and blocks[1][0]=="END": v="R"
    elif len(blocks)==2 and blocks[0][0]=="COMP" and blocks[1][0]=="END": v="C"
    elif len(blocks)==1 and blocks[0][0]=="END": v="EMPTY"
    else: v="MULTI:"+tags
    return {"blocks":blocks,"tags":tags,"verdict":v,"exact":exact,"endpos":pos,"elen":n,"head":head,"foot":foot}
def fmt_cell(r):
    i=r["info"]; h=r["h"]
    return f'{r["name"]} enc={i["elen"]} v={i["verdict"]} tags={i["tags"]} {i["foot"]} sha={h.get("sha8","-")} {h.get("match","")} head={i["head"]}'
