#!/usr/bin/env python3
# L2 runner. sb24..31. huge ACCEPT + REJECT + small-carrier arithmetic.
import sys, os, time, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08")
import forge_decode as F
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08"
# cells: (cid, d, legal, small_carrier, pred_accept)
CELLS=[
 ("G24a",134217721,True,False,True),
 ("G24b",268435448,True,False,True),
 ("G24c",200000000,True,False,True),
 ("G24d",134217721,False,False,False),
 ("H25a",268435449,True,False,True),
 ("H25b",536870904,True,False,True),
 ("H25c",400000000,True,False,True),
 ("H25d",268435449,False,False,False),
 ("I26a",536870905,True,False,True),
 ("I26b",1073741816,True,False,True),
 ("I26c",800000000,True,False,True),
 ("I26d",536870905,False,False,False),
 ("J27a",1073741817,True,False,True),
 ("J27b",2147483640,True,False,True),
 ("J27c",1500000000,True,False,True),
 ("J27d",1073741817,False,False,False),
 ("K28a",2147483641,True,False,True),
 ("K28b",2147483642,True,False,True),
 ("K28c",2147483643,True,False,True),
 ("K28d",2147483644,True,False,True),
 ("K28e",2147483645,True,False,True),
 ("K28f",2147483646,False,False,False),  # special: ds=MAX, bytes=MAX-2 (see below)
 ("L29min",4294967289,False,True,False),
 ("L29max",8589934599,False,True,False),
 ("L30min",8589934585,False,True,False),
 ("L30max",17179869175,False,True,False),
 ("L31min",17179869177,False,True,False),
 ("L31max",34359738359,False,True,False),
 ("L29low7",4294967296,False,True,False),
 ("L31mid",17179869185,False,True,False),
]
logpath=os.path.join(TMP,"L2.log")
jf=open(logpath,"w")
jf.write(f"# L2 {time.strftime('%Y-%m-%dT%H:%M:%S')} lib={F.LIBP}\n")
npass=0; nfail=0
for cid,d,legal,small,pred_acc in CELLS:
    t0=time.time()
    try:
        if cid=="K28f":
            # ds=MAX, L=MAX-3? bytes=MAX-2. L=2147483645-1? ds=MAX=2147483647 => L=ds-3=2147483644.
            # bytes_so_far=1+L=2147483645 <d=2147483646 => C13 reject.
            L=2147483644; extra=L-9
            lens_bytes=b'\xff'+struct.pack('<I',extra)
            lits=b'\x41'; toks=b'\x07\x20'
            s,sb,sf=F.d_encode(d)
            ds=2147483647
            blk,boff,foff,bs=F.build_block(ds,lits,toks,lens_bytes,bytes([s]),[(sb,sf)],0)
        else:
            blk,ds,boff,foff,bs,s,sb,sf=F.build_l2(d,legal=legal,small_carrier=small)
        # decode
        # for huge, dst=ds (exact). for small-carrier REJECT, dst=4096 (>ds=2003)
        dst_size=ds if not small else 4096
        # sanity: sym/sb
        sym_exp,sb_exp,suf_exp=F.d_encode(d)
        assert s==sym_exp if cid!="K28f" else True
        ret,buf=F.apple_decode(blk,dst_size)
        dt=time.time()-t0
        if pred_acc:
            if ret!=ds:
                res=f"{cid} FAIL pred ACCEPT {ds} meas ret={ret} d={d} sym={sym_exp:02x} sb={sb_exp} suf={suf_exp} dt={dt:.1f}s"
                nfail+=1
            else:
                # verify all-A via sha (chunked) + first/last 16
                first=F.ctypes.string_at(F.ctypes.addressof(buf),16).hex()
                last=F.ctypes.string_at(F.ctypes.addressof(buf)+ds-16,16).hex()
                # sha for <=600M full, else sampled? do full chunked sha always (1MB chunks, 2G=2048 iters, ok)
                sha_got=F.sha_buf(buf,ds)
                sha_exp=F.sha_allA(ds)
                ok=(sha_got==sha_exp and first=="41"*16 and last=="41"*16)
                if ok:
                    res=f"{cid} PASS ACCEPT {ds} d={d} sym={sym_exp:02x} sb={sb_exp} sha={sha_got[:16]}.. dt={dt:.1f}s"
                    npass+=1
                else:
                    res=f"{cid} FAIL bytes sha_got={sha_got[:16]} sha_exp={sha_exp[:16]} first={first} last={last} dt={dt:.1f}s"
                    nfail+=1
        else:
            if ret==0:
                # arithmetic note for L: d>MAX?
                arith=f"d={d} MAX=2147483647 d>MAX={d>2147483647}" if small else f"d={d} ds={ds} bytes={ds-2 if cid!='K28f' else 2147483645}"
                res=f"{cid} PASS REJECT 0 ({arith}) sym={sym_exp:02x} sb={sb_exp} dt={dt:.1f}s"
                npass+=1
            else:
                res=f"{cid} FAIL pred REJECT meas {ret} d={d} dt={dt:.1f}s"
                nfail+=1
        # free ASAP
        del buf
    except Exception as e:
        import traceback
        res=f"{cid} ERROR {e}\n{traceback.format_exc()}"
        nfail+=1
    print(res,flush=True); jf.write(res+"\n"); jf.flush()
jf.write(f"# done pass={npass} fail={nfail}\n"); jf.close()
print(f"done pass={npass} fail={nfail}")
