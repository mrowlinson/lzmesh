import random, subprocess, os, struct, math, csv
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw13"
ENC=os.path.join(ROOT,"enc")
WORK=os.path.join(ROOT,"work")
TOTAL=8192
S=40
ALGO="0xE05"
TS=TOTAL-S  # 8152
C0=8214  # TOTAL+22

def sea_bytes(total):
    r=random.Random(400)
    return bytearray(r.getrandbits(8) for _ in range(total))

SEA=sea_bytes(TOTAL)

def mk_input(P):
    b=bytearray(SEA)
    for i in range(P,P+S):
        b[i]=0x41
    p=os.path.join(WORK,f"p{P}.bin")
    open(p,"wb").write(b)
    return p

def encode(P):
    inp=os.path.join(WORK,f"p{P}.bin")
    out=os.path.join(WORK,f"p{P}.lz")
    if not os.path.exists(inp):
        mk_input(P)
    cp=subprocess.run([ENC,inp,out,ALGO],capture_output=True,text=True)
    if cp.returncode!=0:
        raise RuntimeError(f"enc fail P{P}: {cp.stderr}")
    ln=int(cp.stdout.strip())
    data=open(out,"rb").read()
    assert len(data)==ln, f"len mismatch {len(data)} vs {ln}"
    return data

def walk(data):
    pos=0
    n=len(data)
    blocks=[]
    dec_sum=0
    while True:
        if pos>=n:
            return {"ok":False,"why":"oob","blocks":blocks}
        tag=data[pos]
        if tag==0xFF:
            ok=(pos==n-1)
            return {"ok":ok,"end":pos,"nblk":len(blocks),"dec":dec_sum,"blocks":blocks,"why":"" if ok else "trail"}
        elif tag==0x00:
            if pos+5>n: return {"ok":False,"why":"raw-hdr","blocks":blocks}
            ds=struct.unpack_from("<I",data,pos+1)[0]
            blocks.append(("RAW",pos,ds))
            dec_sum+=ds
            pos+=5+ds
        elif tag==0x01:
            if pos+9>n: return {"ok":False,"why":"comp-hdr","blocks":blocks}
            ds=struct.unpack_from("<I",data,pos+1)[0]
            bso=struct.unpack_from("<H",data,pos+5)[0]
            fo=struct.unpack_from("<H",data,pos+7)[0]
            blocks.append(("COMP",pos,ds,bso,fo))
            dec_sum+=ds
            pos+=fo+10
        else:
            return {"ok":False,"why":f"badtag {tag:02x}@{pos}","blocks":blocks}

def parse_comp(data,b):
    _,pos,ds,bso,fo=b
    fpos=pos+fo
    flags,tok,lnc,lit,dist=struct.unpack_from("<HHHHH",data,fpos)
    return {"ds":ds,"bso":bso,"fo":fo,"flags":flags,"tok":tok,"ln":lnc,"lit":lit,"dist":dist}

def m_round(P):
    m=int(math.floor(P/250.0+0.5))
    if m<1: m=1
    return m

def pre_pred(P,m):
    r=(-P)%m
    return r if r!=0 else m

def is_half(P):
    x=P/250.0
    return abs(x-math.floor(x)-0.5)<1e-9

def cell(P):
    data=encode(P)
    ln=len(data)
    w=walk(data)
    ok=w["ok"] and w["dec"]==TOTAL
    vb="?"
    meas={}
    if len(w["blocks"])==1:
        if w["blocks"][0][0]=="COMP":
            vb="COMP"
            meas=parse_comp(data,w["blocks"][0])
        else:
            vb="RAW"
    else:
        vb=f"MULTI{len(w['blocks'])}"
    m=m_round(P)
    pp=pre_pred(P,m)
    ln_pred=11
    Cp=C0+pp+ln_pred
    T2p=Cp-S
    vp="COMP" if T2p<=TOTAL+1 else "RAW"
    # measured
    Cmeas=(ln+S) if vb=="COMP" else None
    pre_meas=None
    ln_meas=None
    off=None
    Cchk=None
    if vb=="COMP":
        ln_meas=meas["ln"]
        lit=meas["lit"]
        pre_meas=lit-TS
        Cchk=C0+pre_meas+ln_meas
        off=pre_meas-pp
    verdict="HIT" if vb==vp else "MISS"
    # EXCEEDS?
    exc=""
    if pre_meas is not None and pre_meas>m:
        exc="EXCEEDS"
    return {"P":P,"m":m,"half":is_half(P),"pp":pp,"Cp":Cp,"T2p":T2p,"vp":vp,
            "len":ln,"vb":vb,"walk":ok,"Cmeas":Cmeas,"pre":pre_meas,"lnm":ln_meas,
            "Cchk":Cchk,"off":off,"verdict":verdict,"exc":exc,"meas":meas,"w":w}

if __name__=="__main__":
    import sys
    plist=list(map(int,sys.argv[1:])) if len(sys.argv)>1 else []
    out_csv=os.path.join(ROOT,"MEASURED13.csv")
    log=os.path.join(ROOT,"RUN13.log")
    rows=[]
    with open(log,"a") as lg:
        for i,P in enumerate(plist):
            c=cell(P)
            rows.append(c)
            lg.write(f"P{P} m{c['m']}{'H' if c['half'] else ''} pp{c['pp']} Cp{c['Cp']} T2p{c['T2p']} vp{c['vp']} len{c['len']} vb{c['vb']} walk{c['walk']} Cmeas{c['Cmeas']} pre{c['pre']} ln{c['lnm']} Cchk{c['Cchk']} off{c['off']} {c['verdict']} {c['exc']} tok{(c['meas'].get('tok') if c['meas'] else 'NA')} dist{(c['meas'].get('dist') if c['meas'] else 'NA')} flags{(hex(c['meas'].get('flags')) if c['meas'] else 'NA')}\n")
            lg.flush()
            if (i+1)%3==0:
                print(f"ckpt {i+1}/{len(plist)} P{P} {c['verdict']} off{c['off']}",flush=True)
    # append csv
    hdr=["P","m","half","pp","Cp","T2p","vp","len","vb","walk","Cmeas","pre","lnm","Cchk","off","verdict","exc"]
    need_hdr=not os.path.exists(out_csv)
    with open(out_csv,"a",newline="") as f:
        w=csv.DictWriter(f,fieldnames=hdr,extrasaction="ignore")
        if need_hdr: w.writeheader()
        for c in rows: w.writerow(c)
    print(f"done {len(rows)}")
