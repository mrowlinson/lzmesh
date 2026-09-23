import os,subprocess
from mut import parse_file,walk_headers,kraft_sum
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
def test(b,tag):
    mp=os.path.join(d,f"mut_{tag}.lzmesh"); outp=os.path.join(d,f"mut_{tag}.out")
    open(mp,"wb").write(b)
    p=subprocess.run([PROBE,"dec",mp,outp],capture_output=True,text=True)
    try: sz=int(p.stdout.strip().split()[-1])
    except: sz=-1
    # also check content match? for accept cases, compare to original input
    return sz
src=os.path.join(d,"a4_5000.lzmesh")
b0,blks=parse_file(src); blk=blks[0]
recs,_=walk_headers(b0,blk)
lane_bases=[blk["pos"]+blk["bo"]+blk["starts"][i] for i in range(8)]
# search all lenrec bits for tokens + distances for kraft-preserving (1024) with ham>0
for si in [1,2]:
    r=recs[si]
    print(f"=== {r['sub']} used={r['used']}")
    found=[]
    for rec in r["lenrecs"]:
        base=lane_bases[rec["lane"]]
        # try flipping each bit in code (len bits)
        for k in range(rec["len"]):
            bitpos=rec["start"]+k
            ab=base+(bitpos//8); bit=bitpos%8
            bb2=bytearray(b0); bb2[ab]^=(1<<bit)
            open(os.path.join(d,"tmp_kp.bin"),"wb").write(bb2)
            bm2,blm2=parse_file(os.path.join(d,"tmp_kp.bin"))
            try: recm2,_=walk_headers(bm2,blm2[0])
            except: continue
            if len(recm2)<=si: continue
            rm2=recm2[si]
            if "full" not in rm2: continue
            ks=kraft_sum(rm2["full"])
            if ks==1024 and rm2.get("fail") is None:
                # check ham
                ham=sum(1 for a,b in zip(r["full"],rm2["full"]) if a!=b)
                if ham>0:
                    found.append((rec,bitpos,ab,bit,ham,rm2["lens_vals"][:5]))
                    print(f"  PRESERVE i={rec['i']} lane{rec['lane']} start={rec['start']} len={rec['len']} val={rec['val']} flip_off={k} file={ab}:{bit} ham={ham}")
                    if len(found)>=3: break
        if len(found)>=3: break
    # test first preserve
    for idx,(rec,bitpos,ab,bit,ham,_) in enumerate(found[:2]):
        bb2=bytearray(b0); bb2[ab]^=(1<<bit)
        sz=test(bb2,f"kp_{r['sub']}{idx}")
        print(f"  TEST preserve {idx} ham={ham} Apple={sz} {'REJECT' if sz==0 else 'ACCEPT'} off={ab} 0x{b0[ab]:02x}->0x{bb2[ab]:02x}")
        if sz!=0:
            # check content: decode output vs original input?
            orig=open(os.path.join(d,"a4_5000.bin"),"rb").read()
            dec=open(os.path.join(d,f"mut_kp_{r['sub']}{idx}.out"),"rb").read() if sz>0 else b""
            print(f"    orig_len={len(orig)} dec_len={len(dec)} match_prefix={len(os.path.commonprefix([orig,dec])) if dec else 0}")
