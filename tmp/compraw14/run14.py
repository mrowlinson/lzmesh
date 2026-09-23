#!/usr/bin/env python3
# run14.py — compraw14 fresh-grid run. TOTAL8192, sea Random(400), island 0x41.
# Black-box encoder ONLY via ./enc (dlopen). Decode via ./dec for sanity.
import random, struct, subprocess, os, csv, hashlib, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ENC=os.path.join(HERE,"enc"); DEC=os.path.join(HERE,"dec"); WORK=os.path.join(HERE,"work")
TOTAL=8192
CELLS=[(2050,40),(2125,40),(2175,40),(2225,40),(2275,40),(2325,40),(2375,40),(2425,40),(2475,40),(2525,40),(2575,40),(2625,40),(2675,40),(2725,40),(2775,40),(2825,40),(2875,40),(2250,80),(2500,80)]
def gen(P,S):
    r=random.Random(400)
    sea=bytes(r.getrandbits(8) for _ in range(TOTAL))
    b=bytearray(sea)
    for i in range(P,P+S): b[i]=0x41
    return bytes(b)
def walk(data):
    # returns (ok, nblk, tags, raw_sum, details, term_ok)
    pos=0; nblk=0; raws=0; det=[]
    n=len(data)
    while True:
        if pos>=n: return (False,nblk,None,raws,det,False)
        tag=data[pos]
        if tag==0xFF:
            term_ok=(pos==n-1)
            return (term_ok and True,nblk,None,raws,det,term_ok)
        elif tag==0x00:
            if pos+5>n: return (False,nblk,None,raws,det,False)
            raw=struct.unpack_from('<I',data,pos+1)[0]
            raws+=raw; nblk+=1; det.append(('RAW',pos,raw))
            pos+=5+raw
        elif tag==0x01:
            if pos+9>n: return (False,nblk,None,raws,det,False)
            raw=struct.unpack_from('<I',data,pos+1)[0]
            f1=struct.unpack_from('<H',data,pos+5)[0]
            f2=struct.unpack_from('<H',data,pos+7)[0]
            raws+=raw; nblk+=1; det.append(('COMP',pos,raw,f1,f2))
            # KICKOFF: advances by 10+second
            pos+=10+f2
        else:
            return (False,nblk,None,raws,det,False)
def walk9(data):
    pos=0; nblk=0; raws=0; det=[]
    n=len(data)
    while True:
        if pos>=n: return (False,nblk,raws,det,False)
        tag=data[pos]
        if tag==0xFF:
            return (pos==n-1,nblk,raws,det,pos==n-1)
        elif tag==0x00:
            if pos+5>n: return (False,nblk,raws,det,False)
            raw=struct.unpack_from('<I',data,pos+1)[0]
            raws+=raw; nblk+=1; det.append(('RAW',pos,raw))
            pos+=5+raw
            if pos>n: return (False,nblk,raws,det,False)
        elif tag==0x01:
            if pos+9>n: return (False,nblk,raws,det,False)
            raw=struct.unpack_from('<I',data,pos+1)[0]
            f1=struct.unpack_from('<H',data,pos+5)[0]
            f2=struct.unpack_from('<H',data,pos+7)[0]
            raws+=raw; nblk+=1; det.append(('COMP',pos,raw,f1,f2))
            pos+=9+f2
            if pos>n: return (False,nblk,raws,det,False)
        else:
            return (False,nblk,raws,det,False)
def main():
    os.makedirs(WORK,exist_ok=True)
    rows=[]
    for (P,S) in CELLS:
        inp=gen(P,S)
        inpath=os.path.join(WORK,f"in_{P}_{S}.bin")
        lzpath=os.path.join(WORK,f"out_{P}_{S}.lz")
        decpath=os.path.join(WORK,f"dec_{P}_{S}.bin")
        open(inpath,'wb').write(inp)
        e=subprocess.run([ENC,inpath,lzpath,"x"],capture_output=True,text=True)
        if e.returncode!=0:
            print(f"P{P} S{S} ENCFAIL rc={e.returncode} {e.stdout} {e.stderr}",flush=True)
            rows.append((P,S,0,"ENCFAIL",0,"","",0,""))
            continue
        # parse len=
        ln_out=e.stdout.strip()
        # len=NNN
        try: elen=int(ln_out.split('=')[1])
        except: elen=os.path.getsize(lzpath)
        data=open(lzpath,'rb').read()
        assert len(data)==elen, f"{P} {S} len mismatch {len(data)} vs {elen}"
        tag0=data[0]
        vb="COMP" if tag0==0x01 else ("RAW" if tag0==0x00 else f"TAG{tag0:02x}")
        ok,nblk,_,raws,det,tok=walk(data)
        ok9,nblk9,raws9,det9,tok9=walk9(data)
        # decode
        d=subprocess.run([DEC,lzpath,decpath],capture_output=True,text=True)
        try: dlen=int(d.stdout.strip().split('=')[1])
        except: dlen=-1
        decok=False; match=False
        try:
            decb=open(decpath,'rb').read()
            decok=(dlen==TOTAL and len(decb)==TOTAL)
            match=(decb==inp)
        except: pass
        sha=hashlib.sha256(data).hexdigest()[:12]
        # footer probe: for COMP single-block, dump tail
        foot=""
        if vb=="COMP" and ok and nblk==1:
            # block at 0: f2 payload size? header 9? payload = data[9:9+f2]? footer = last bytes?
            _,_,praw,f1,f2=det[0]
            # try header 9 vs 10
            # total len = 10+f2 (per KICKOFF incl term) => f2 = len-10
            # check
            foot=f"raw{praw} f1{f1} f2{f2} len10={elen-10==f2} len9={elen-9-1==f2}"
        print(f"P{P} S{S} len{elen} {vb} walk10:{ok}/n{nblk}/raw{raws} walk9:{ok9}/n{nblk9} dec{dlen} match{int(match)} sha{sha} {foot}",flush=True)
        rows.append((P,S,elen,vb,ok,nblk,raws,dlen,int(match),sha,foot))
    # write csv
    with open(os.path.join(HERE,"MEASURED14.csv"),"w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["P","S","len","vb","walk10","nblk","rawsum","dec","match","sha","foot"])
        w.writerows(rows)
if __name__=="__main__":
    main()
