import random, subprocess, os, struct
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw13"
ENC=os.path.join(ROOT,"enc")
WORK=os.path.join(ROOT,"work")
TOTAL=8192
ALGO="0xE05"
def sea_bytes(total):
    r=random.Random(400)
    return bytearray(r.getrandbits(8) for _ in range(total))
SEA=sea_bytes(TOTAL)
def mk(P,S,tag):
    b=bytearray(SEA)
    for i in range(P,P+S):
        b[i]=0x41
    p=os.path.join(WORK,f"p{P}_{tag}.bin")
    open(p,"wb").write(b)
    return p
def enc_file(inp,out):
    cp=subprocess.run([ENC,inp,out,ALGO],capture_output=True,text=True)
    assert cp.returncode==0, cp.stderr
    ln=int(cp.stdout.strip())
    data=open(out,"rb").read()
    assert len(data)==ln
    return data
def walk(data):
    pos=0; n=len(data); blocks=[]; dec=0
    while True:
        tag=data[pos]
        if tag==0xFF:
            return {"ok":pos==n-1,"nblk":len(blocks),"dec":dec,"blocks":blocks}
        elif tag==0x00:
            ds=struct.unpack_from("<I",data,pos+1)[0]
            blocks.append(("RAW",pos,ds)); dec+=ds; pos+=5+ds
        elif tag==0x01:
            ds=struct.unpack_from("<I",data,pos+1)[0]
            bso=struct.unpack_from("<H",data,pos+5)[0]
            fo=struct.unpack_from("<H",data,pos+7)[0]
            blocks.append(("COMP",pos,ds,bso,fo)); dec+=ds; pos+=fo+10
        else:
            return {"ok":False}
def parse(data,b):
    _,pos,ds,bso,fo=b
    fpos=pos+fo
    flags,tok,lnc,lit,dist=struct.unpack_from("<HHHHH",data,fpos)
    return {"ds":ds,"bso":bso,"fo":fo,"flags":flags,"tok":tok,"ln":lnc,"lit":lit,"dist":dist}
if __name__=="__main__":
    import sys
    # args: P S [tag]
    P=int(sys.argv[1]); S=int(sys.argv[2]); tag=sys.argv[3] if len(sys.argv)>3 else f"S{S}"
    inp=mk(P,S,tag)
    out=os.path.join(WORK,f"p{P}_{tag}.lz")
    data=enc_file(inp,out)
    ln=len(data)
    w=walk(data)
    print(f"P{P} S{S} len{ln} walk{w['ok']} nblk{w['nblk']} dec{w['dec']}")
    if w["nblk"]==1 and w["blocks"][0][0]=="COMP":
        m=parse(data,w["blocks"][0])
        pre=m["lit"]-(TOTAL-S)
        C=ln+S
        Cchk=8214+pre+m["ln"]
        print(f"COMP tok{m['tok']} ln{m['ln']} lit{m['lit']} dist{m['dist']} flags{hex(m['flags'])} pre{pre} C{C} Cchk{Cchk} bso{m['bso']} fo{m['fo']}")
    else:
        print("RAW")
