#!/usr/bin/env python3
"""compraw9 run: gen inputs + encode + walk. terse logs."""
import csv, hashlib, os, random, struct, subprocess, sys, zlib
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw9"
ENC=os.path.join(ROOT,"compraw9_enc")
PRED=os.path.join(ROOT,"PREDICTED.csv")
WORK=os.path.join(ROOT,"work")
LOG=os.path.join(ROOT,"RUN9.log")
MEAS=os.path.join(ROOT,"MEASURED.csv")
os.makedirs(WORK,exist_ok=True)

def gen(total,p,s,seed):
    r=random.Random(seed)
    b=bytearray(r.getrandbits(8) for _ in range(total))
    for i in range(s):
        if 0 <= p+i < total:
            b[p+i]=0x41
    return bytes(b)

def walk(buf):
    """return (blocks, end_ok, err). blocks=[(tag,dec,boff,foff,blen,foot?)]"""
    pos=0; n=len(buf); blocks=[]
    while True:
        if pos>=n: return blocks,False,"oob"
        tag=buf[pos]
        if tag==0xFF:
            if pos!=n-1: return blocks,False,"trail"
            return blocks,True,""
        elif tag==0x00:
            if pos+5>n: return blocks,False,"raw-hdr"
            dec=struct.unpack_from('<I',buf,pos+1)[0]
            blen=5+dec
            if pos+blen>n: return blocks,False,"raw-ovr"
            blocks.append(("RAW",dec,None,None,blen,None,pos))
            pos+=blen
        elif tag==0x01:
            if pos+9>n: return blocks,False,"comp-hdr"
            dec=struct.unpack_from('<I',buf,pos+1)[0]
            boff=struct.unpack_from('<H',buf,pos+5)[0]
            foff=struct.unpack_from('<H',buf,pos+7)[0]
            blen=foff+10
            if pos+blen>n: return blocks,False,"comp-ovr"
            foot=None
            if True:
                fp=pos+foff
                if fp+10>pos+blen: return blocks,False,"foot-oob"
                fl,tc,lc,lic,dc=struct.unpack_from('<HHHHH',buf,fp)
                foot=(fl,tc,lc,lic,dc)
            blocks.append(("COMP",dec,boff,foff,blen,foot,pos))
            pos+=blen
        else:
            return blocks,False,f"badtag{tag:02x}"

def sea_feats(total,p,s,seed,raw):
    # 3-runs in sea (outside island), boundary-41, island-end run extension
    feats=[]
    # boundary byte after island
    if p+s < total:
        v=raw[p+s]
        feats.append(f"down0={v:02x}")
        if v==0x41: feats.append("BOUND41")
    else:
        feats.append("down0=END")
    # preceding byte
    if p>0:
        feats.append(f"up0={raw[p-1]:02x}")
    else:
        feats.append("up0=NONE(P0)")
    # count 3-runs outside island
    cnt=0; first=None
    i=0
    while i+2<total:
        # skip island interior
        if p<=i and i+2<p+s:
            i=p+s; continue
        if raw[i]==raw[i+1]==raw[i+2]:
            # ensure run not overlapping island
            if not (p<=i+2 and i<p+s):
                cnt+=1
                if first is None: first=(i,raw[i])
        i+=1
    feats.append(f"3runs={cnt}")
    if first: feats.append(f"first3@{first[0]}:{first[1]:02x}")
    return " ".join(feats)

rows=list(csv.DictReader(open(PRED)))
out_lines=[]
meas_rows=[]
logf=open(LOG,"w")
def log(s):
    logf.write(s+"\n"); print(s,flush=True)

log(f"run9 start cells={len(rows)} seed=400")
for r in rows:
    cid=r["id"]; total=int(r["TOTAL"]); p=int(r["P"]); s=int(r["S"]); seed=int(r["seed"]); algo=r["algo"]
    pred_T2=int(r["pred_T2"]); pred_v=r["pred_verdict"]; pred_n=int(r["pred_n"])
    raw=gen(total,p,s,seed)
    binp=os.path.join(WORK,f"{cid}.bin")
    lzp=os.path.join(WORK,f"{cid}.{algo}.lz")
    open(binp,"wb").write(raw)
    # encode
    cp=subprocess.run([ENC,algo,binp,lzp],capture_output=True,text=True)
    if cp.returncode!=0:
        log(f"{cid} ENC-FAIL rc={cp.returncode} err={cp.stderr.strip()}")
        continue
    try: ret=int(cp.stdout.strip().split()[0])
    except: ret=-1
    try: enc=open(lzp,"rb").read()
    except: enc=b""
    n=len(enc)
    sha=hashlib.sha256(enc).hexdigest()[:8] if enc else "--------"
    crc=f"{zlib.crc32(enc)&0xffffffff:08x}" if enc else "--------"
    blocks,end_ok,err=walk(enc) if enc else ([],False,"empty")
    # verdict classify
    if len(blocks)==1 and end_ok:
        v=blocks[0][0]
        dec=blocks[0][1]
    elif len(blocks)>1 and end_ok:
        v=f"MULTI{len(blocks)}"
        dec=sum(b[1] for b in blocks)
    else:
        v=f"BAD({err})"
        dec=-1
    # footer str for single COMP
    fstr=""
    if len(blocks)==1 and blocks[0][0]=="COMP":
        fl,tc,lc,lic,dc=blocks[0][5]
        boff=blocks[0][2]; foff=blocks[0][3]
        fstr=f"fl{fl:04x} t{tc} ln{lc} lit{lic} dis{dc} bo{boff} fo{foff}"
    # RAW check payload==input?
    rawid=""
    if v=="RAW" and len(blocks)==1:
        bpos=blocks[0][6]
        pay=enc[bpos+5:bpos+5+dec]
        rawid="ID1" if pay==raw else "ID0"
    feats=sea_feats(total,p,s,seed,raw)
    vhit="VHIT" if v==pred_v else "VMISS"
    shit="SHIT" if n==pred_n else f"SMISS{n-pred_n:+d}"
    line=f"{cid} T{total}P{p}S{s}{algo} pred{pred_v}{pred_n} -> {v}{n} {sha} {fstr} {rawid} {vhit}/{shit} | {feats}"
    log(line)
    meas_rows.append({"id":cid,"TOTAL":total,"P":p,"S":s,"seed":seed,"algo":algo,
        "pred_verdict":pred_v,"pred_n":pred_n,"pred_T2":pred_T2,
        "meas_verdict":v,"meas_n":n,"ret":ret,"sha8":sha,"crc32":crc,
        "foot":fstr,"end_ok":end_ok,"walk_err":err,"rawid":rawid,
        "vhit":vhit,"shit":shit,"feats":feats})
# determinism subset 3x
log("--- determinism 3x subset ---")
for cid in ["a03","a13","b05","c02","d01","d02"]:
    # find row
    rr=[x for x in rows if x["id"]==cid]
    if not rr: continue
    r=rr[0]; total=int(r["TOTAL"]); p=int(r["P"]); s=int(r["S"]); seed=int(r["seed"]); algo=r["algo"]
    binp=os.path.join(WORK,f"{cid}.bin")
    hashes=[]
    for k in range(3):
        lzp=os.path.join(WORK,f"{cid}.{algo}.det{k}.lz")
        cp=subprocess.run([ENC,algo,binp,lzp],capture_output=True,text=True)
        try: enc=open(lzp,"rb").read()
        except: enc=b""
        hashes.append(hashlib.sha256(enc).hexdigest()[:8]+f":{len(enc)}")
    stable="STABLE" if hashes[0]==hashes[1]==hashes[2] else "UNSTABLE"
    log(f"{cid} det {hashes} {stable}")

# write MEASURED.csv
with open(MEAS,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(meas_rows[0].keys()))
    w.writeheader(); w.writerows(meas_rows)
log(f"run9 done meas={MEAS}")
logf.close()
