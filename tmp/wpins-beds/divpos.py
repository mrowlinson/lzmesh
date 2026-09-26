import struct, subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery"); sys.path.insert(0, R + "/tmp/m1")
from battery import corpus_for_seed
from takedec_m1 import decode_takes2
ORACLE=[R+"/tmp/portrepo/oracle_probe"]; PORT=[R+"/tmp/wt-w-pins/port/port_cli"]
def enc(cli,d,e):
    p=subprocess.run(cli+["enc",e],input=d,capture_output=True,timeout=300)
    assert p.returncode==0; return p.stdout
def blks(b):
    out=[];offs=[];p=0
    while p<len(b):
        if b[p]==0xFF: break
        if b[p]==0x00:
            ds=struct.unpack_from("<I",b,p+1)[0];out.append(("RAW",ds));offs.append((p,5+ds));p+=5+ds
        elif b[p]==0x01:
            ds,bo,fo=struct.unpack_from("<IHH",b,p+1);out.append(("COMP",ds,bo,fo));offs.append((p,fo+10));p+=fo+10
        else: break
    return out,offs
def get(seed,want):
    for iid,b in corpus_for_seed(seed,"full"):
        if want in iid: return bytes(b),iid
    raise AssertionError(want)
def lcp(a,i,j,n=300):
    k=0
    while k<n and i+k<len(a) and j+k<len(a) and a[i+k]==a[j+k]: k+=1
    return k
for seed,want,sel,tn in [(1,"n100000-sparse","e01",1146),(11,"n4097-alphabet","e09",105),(6,"n65536-alphabet","e09",326),(16,"n9999-alphabet","e09",71)]:
    d,iid=get(seed,want)
    o=enc(ORACLE,d,sel); p=enc(PORT,d,sel)
    ot,oo=blks(o); pt,po=blks(p)
    # find div blk: first blk where takes differ
    for bi in range(min(len(oo),len(po))):
        if ot[bi][0]!="COMP": continue
        op0,ol0=oo[bi]; pp0,pl0=po[bi]
        oa=decode_takes2(o[op0:op0+ol0+1])["takes"]; pa=decode_takes2(p[pp0:pp0+pl0+1])["takes"]
        # absolute base: sum of ds of prior blks
        base=sum(x[1] for x in ot[:bi])
        cpos=1
        for i,(x,y) in enumerate(zip(oa,pa)):
            if x!=y:
                print("%s %s blk%d base=%d t%d cpos=%d o%s p%s"%(iid,sel,bi,base,i,cpos,x,y))
                # absolute input pos: base + cpos (cpos is 1-based within block? verify: cpos starts 1)
                for tag,(run,mlen,dd,_,_) in (("o",x),("p",y)):
                    apos=base+cpos+run  # 0-based validated (mapcheck 713/713)
                    print("   %s run=%d len=%d d=%d m0=%d lcp@match=%d byteC=%02x byteCmD=%02x"%(
                        tag,run,mlen,dd,apos,lcp(d,apos,apos-dd),d[apos],d[apos-dd]))
                break
            cpos+=x[0]+x[1]
        else:
            continue
        break
