#!/usr/bin/env python3
import sys, os, time, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08")
import forge_decode as F
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08"
# (cid, sb, low, suf, pred_accept)
CELLS=[
 ("W29s1l0",29,0,1,True),
 ("W29s1l1",29,1,1,True),
 ("W29s0l7",29,7,0,False),
 ("W30s1l0",30,0,1,True),
 ("W31s2l0",31,0,2,True),
 ("L29maxFIX",29,7,536870911,False),
]
logpath=os.path.join(TMP,"ADDENDUM.log")
jf=open(logpath,"w")
jf.write(f"# addendum {time.strftime('%Y-%m-%dT%H:%M:%S')}\n")
npass=0; nfail=0
for cid,sb,low,suf,pred_acc in CELLS:
    t0=time.time()
    try:
        sym=(sb<<3)|low
        d64=(8<<sb)+low+8*suf-7
        dprime=(low+8*suf-7)%(1<<32)  # u32 wrap hypothesis (8<<sb ==0 mod 2^32 for sb>=29)
        # forge small carrier alla ds=2003
        lits=b'\x41'; toks=b'\x07\x20'; lens_bytes=b'\xff\xc7\x07\x00\x00'
        ds=2003
        blk,boff,foff,bs=F.build_block(ds,lits,toks,lens_bytes,bytes([sym]),[(sb,suf)],0)
        ret,buf=F.apple_decode(blk,4096)
        dt=time.time()-t0
        if pred_acc:
            if ret!=ds:
                res=f"{cid} FAIL pred ACCEPT {ds} meas {ret} d64={d64} d'={dprime} sym={sym:02x} sb={sb} suf={suf}"
                nfail+=1
            else:
                got=F.ctypes.string_at(F.ctypes.addressof(buf),ret)
                ok=all(x==0x41 for x in got)
                res=f"{cid} {'PASS' if ok else 'FAIL bytes'} ACCEPT {ret} d64={d64} d'={dprime} allA={ok} dt={dt:.2f}s"
                npass+=1 if ok else nfail.__iadd__(1)
                if not ok: nfail+=1; npass-=1
        else:
            if ret==0:
                res=f"{cid} PASS REJECT 0 d64={d64} d'={dprime} sym={sym:02x} dt={dt:.2f}s"
                npass+=1
            else:
                res=f"{cid} FAIL pred REJECT meas {ret} d64={d64} d'={dprime}"
                nfail+=1
    except Exception as e:
        import traceback
        res=f"{cid} ERROR {e}\n{traceback.format_exc()}"
        nfail+=1
    print(res,flush=True); jf.write(res+"\n"); jf.flush()
jf.write(f"# done pass={npass} fail={nfail}\n"); jf.close()
print(f"done pass={npass} fail={nfail}")
