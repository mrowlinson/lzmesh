import struct, subprocess, sys
R="/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0,R+"/port/tests/battery"); sys.path.insert(0,R+"/tmp/m1")
from battery import corpus_for_seed
from takedec_m1 import decode_takes2
ORACLE=[R+"/tmp/portrepo/oracle_probe"]
def enc(d,e):
    p=subprocess.run(ORACLE+["enc",e],input=d,capture_output=True,timeout=300); return p.stdout
def blks(b):
    out=[];offs=[];p=0
    while p<len(b):
        if b[p]==0xFF: break
        if b[p]==0x00:
            import struct as S; ds=S.unpack_from("<I",b,p+1)[0];out.append(("RAW",ds));offs.append((p,5+ds));p+=5+ds
        elif b[p]==0x01:
            import struct as S; ds,bo,fo=S.unpack_from("<IHH",b,p+1);out.append(("COMP",ds,bo,fo));offs.append((p,fo+10));p+=fo+10
        else: break
    return out,offs
def get(seed,want):
    for iid,b in corpus_for_seed(seed,"full"):
        if want in iid: return bytes(b),iid
def lcp(a,i,j,n=400):
    k=0
    while k<n and i+k<len(a) and j+k<len(a) and a[i+k]==a[j+k]: k+=1
    return k
for seed,want,sel in [(11,"n4097-alphabet","e09"),(1,"n100000-sparse","e01")]:
    d,iid=get(seed,want)
    o=enc(d,sel); ot,oo=blks(o)
    print("==",iid,sel,[(x[0],x[1]) for x in ot])
    base=0
    for bi,(typ,*rest) in enumerate(ot):
        if typ!="COMP": base+=rest[0]; continue
        p0,l0=oo[bi]
        tk=decode_takes2(o[p0:p0+l0+1])["takes"]
        print(" blk%d base=%d ds=%d ntakes=%d"%(bi,base,rest[0],len(tk)))
        for off in (0,1,-1,2):
            bad=0; tot=0
            cpos=1
            for (run,mlen,dd,isnew,slot) in tk:
                m0=base+cpos+run+off  # 0-based candidate
                if m0-dd>=0 and m0+mlen<=len(d):
                    tot+=1
                    if lcp(d,m0,m0-dd,mlen+2)<mlen: bad+=1
                cpos+=run+mlen
            print("   off=%d checked=%d bad=%d"%(off,tot,bad))
        base+=rest[0]
