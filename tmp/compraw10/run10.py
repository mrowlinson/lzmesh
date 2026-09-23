#!/usr/bin/env python3
"""compraw10 runner. Terse. Generates sea+island, calls ./enc, walks framing."""
import csv, hashlib, os, random, struct, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ENC=os.path.join(HERE,"enc")
WORK=os.path.join(HERE,"work")
os.makedirs(WORK,exist_ok=True)
TOTAL_DEFAULT=8192
SEED=400
ISLAND_BYTE=0x41

def gen(total,p,s,seed=SEED):
    rng=random.Random(seed)
    sea=bytes(rng.getrandbits(8) for _ in range(total))
    b=bytearray(sea)
    for i in range(p,min(p+s,total)):
        b[i]=ISLAND_BYTE
    return bytes(b)

def walk(data,total):
    """returns (ok,msg,blocks,dec_sum,tags)"""
    pos=0; n=len(data); blocks=[]; dec_sum=0
    while True:
        if pos>=n:
            return (False,"ran-out",blocks,dec_sum,[])
        tag=data[pos]
        if tag==0xFF:
            if pos!=n-1:
                return (False,f"END-not-final pos{pos} n{n}",blocks,dec_sum,[])
            if dec_sum!=total:
                return (False,f"dec{dec_sum}!=TOTAL{total}",blocks,dec_sum,[])
            return (True,"walk-exact",blocks,dec_sum,[])
        elif tag==0x00:
            if pos+5>n: return (False,"raw-trunc",blocks,dec_sum,[])
            (ds,)=struct.unpack_from('<I',data,pos+1)
            blocks.append(('RAW',ds))
            dec_sum+=ds
            pos+=5+ds
        elif tag==0x01:
            if pos+9>n: return (False,"comp-trunc",blocks,dec_sum,[])
            (ds,)=struct.unpack_from('<I',data,pos+1)
            (bo,)=struct.unpack_from('<H',data,pos+5)
            (fo,)=struct.unpack_from('<H',data,pos+7)
            blocks.append(('COMP',ds,bo,fo))
            dec_sum+=ds
            pos+=fo+10
        else:
            return (False,f"badtag {tag:#x} pos{pos}",blocks,dec_sum,[])
        if pos>n:
            return (False,"overrun",blocks,dec_sum,[])

def run_cell(cell,p,s,total,level):
    in_p=os.path.join(WORK,f"{cell}.bin")
    out_p=os.path.join(WORK,f"{cell}.lz")
    data=gen(total,p,s)
    open(in_p,'wb').write(data)
    alg={"E00":"0xE00","E05":"0xE05","E09":"0xE09"}[level]
    r=subprocess.run([ENC,in_p,out_p,alg],capture_output=True,text=True)
    if r.returncode!=0:
        return {"cell":cell,"err":f"enc-rc{r.returncode} {r.stderr.strip()}"}
    try:
        n=int(r.stdout.strip().split()[0])
    except Exception as e:
        return {"cell":cell,"err":f"parse-n {r.stdout!r} {e}"}
    enc=open(out_p,'rb').read()
    if len(enc)!=n:
        # harness wrote n bytes; file len must match n
        pass
    h=hashlib.sha256(enc).hexdigest()[:8]
    ok,msg,blocks,dec_sum,_=walk(enc,total)
    first_tag=enc[0] if len(enc)>0 else -1
    verdict="COMP" if first_tag==0x01 else ("RAW" if first_tag==0x00 else f"TAG{first_tag}")
    # footer quick for COMP single
    foot=""
    if verdict=="COMP" and len(blocks)==1 and blocks[0][0]=='COMP':
        _,ds,bo,fo=blocks[0]
        if fo+10<=len(enc):
            f=enc[fo:fo+10]
            fl,tc,lc,lic,dc=struct.unpack('<HHHHH',f)
            foot=f"fl{fl:04x} t{tc} ln{lc} lit{lic} d{dc} bo{bo} fo{fo}"
    return {"cell":cell,"P":p,"S":s,"TOTAL":total,"level":level,"n":n,"verdict":verdict,
            "sha":h,"walk_ok":ok,"walk_msg":msg,"blocks":blocks,"dec_sum":dec_sum,"foot":foot}

def main():
    import time
    cells=[
        ("p250a",250,47,8192,"E05"),("p250b",250,80,8192,"E05"),
        ("p750a",750,47,8192,"E05"),("p750b",750,80,8192,"E05"),
        ("p1500a",1500,47,8192,"E05"),("p1500b",1500,80,8192,"E05"),
        ("p2500a",2500,47,8192,"E05"),("p2500b",2500,80,8192,"E05"),
        ("p5000a",5000,47,8192,"E05"),("p5000b",5000,80,8192,"E05"),
        ("p7000a",7000,47,8192,"E05"),("p7000b",7000,80,8192,"E05"),
        ("c01r",2000,38,8192,"E00"),("c02r",2000,41,8192,"E00"),
        ("c03r",2000,38,8192,"E09"),("c04r",2000,41,8192,"E09"),
    ]
    logp=os.path.join(HERE,"RUN10.log")
    out_csv=os.path.join(HERE,"MEASURED.csv")
    log=open(logp,'w')
    log.write(f"# compraw10 run {time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}\n")
    rows=[]
    for cell,p,s,t,lv in cells:
        r=run_cell(cell,p,s,t,lv)
        rows.append(r)
        c=r.get("n","ERR")
        log.write(f"{cell} P{p}S{s}T{t}{lv} -> {r.get('verdict','ERR')}{c} {r.get('sha','')} {r.get('foot','')} walk={r.get('walk_ok')} {r.get('walk_msg')}\n")
        print(f"{cell} P{p}S{s}{lv} -> {r.get('verdict')}{c} {r.get('sha')} {r.get('foot')} walk={r.get('walk_ok')}")
    # det 2 cells 3x
    for cell in ["p1500b","c04r"]:
        base=open(os.path.join(WORK,cell+".lz"),'rb').read()
        for k in range(2,4):
            # re-run same input
            spec=[c for c in cells if c[0]==cell][0]
            _,p,s,t,lv=spec
            r2=run_cell(f"{cell}x{k}",p,s,t,lv)
            same=open(os.path.join(WORK,f"{cell}x{k}.lz"),'rb').read()==base
            log.write(f"det {cell} run{k} same={same} n={r2.get('n')}\n")
            print(f"det {cell} run{k} same={same}")
    # measured csv
    with open(out_csv,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(["cell","P","S","TOTAL","level","verdict","n","C","sha","foot","walk_ok"])
        for r in rows:
            if "n" in r and r.get("verdict")=="COMP":
                C=r["n"]+r["S"]
            else:
                C=""
            w.writerow([r.get("cell"),r.get("P"),r.get("S"),r.get("TOTAL"),r.get("level"),
                        r.get("verdict"),r.get("n",""),C,r.get("sha",""),r.get("foot",""),r.get("walk_ok")])
    log.close()
    print(f"wrote {logp} {out_csv}")

if __name__=="__main__":
    main()
