import os,subprocess
from mut import parse_file,walk_headers,kraft_sum
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
def setb(buf,base,start,nbits,val):
    for i in range(nbits):
        bit=(val>>i)&1
        ab=base+((start+i)//8); b=(start+i)%8
        if bit: buf[ab]|=(1<<b)
        else: buf[ab]&=~(1<<b)&0xFF
def test(b,tag):
    mp=os.path.join(d,f"mut_{tag}.lzmesh"); outp=os.path.join(d,f"mut_{tag}.out")
    open(mp,"wb").write(b)
    p=subprocess.run([PROBE,"dec",mp,outp],capture_output=True,text=True)
    try: sz=int(p.stdout.strip().split()[-1])
    except: sz=-1
    return sz
src=os.path.join(d,"a4_5000.lzmesh")
b0,blks=parse_file(src); blk=blks[0]
recs,_=walk_headers(b0,blk)
lane0_base=blk["pos"]+blk["bo"]+blk["starts"][0]
def meta_kraft(m): return sum(1<<(10-l) for l in m if l)
for r in recs:
    sub=r["sub"]; s0=r["lane0_start"]; meta=r["meta"]
    print(f"== {sub} {meta}")
    cands=[]
    for idx in range(11):
        for v in range(8):
            if v==meta[idx]: continue
            nm=list(meta); nm[idx]=v
            ks=meta_kraft(nm)
            if ks==1024 and max(nm)>=6:
                cands.append((idx,v,nm))
    print(f"  kraft-preserving with max>=6: {len(cands)}")
    for idx,v,nm in cands[:3]:
        bb=bytearray(b0)
        setb(bb,lane0_base,s0+idx*3,3,v)
        # check our walk: meta should be valid, but main may break (since meta changed, lens decode differently)
        open(os.path.join(d,"tmp_meta67.bin"),"wb").write(bb)
        bm,blm=parse_file(os.path.join(d,"tmp_meta67.bin"))
        try: recm,_=walk_headers(bm,blm[0])
        except Exception as e:
            print(f"    idx{idx}->{v} walk exc {e}"); continue
        # find sub
        rm=None
        for x in recm:
            if x["sub"]==sub:
                rm=x; break
        if rm is None:
            print(f"    idx{idx}->{v} no rec (earlier fail)"); continue
        print(f"    idx{idx} {meta[idx]}->{v} meta_msg={rm.get('meta_msg')} main_msg={rm.get('main_msg')} fail={rm.get('fail')} main_max={rm.get('main_max')}")
        sz=test(bb,f"meta67_{sub}{idx}{v}")
        print(f"      Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'}")
