#!/usr/bin/env python3
# L1 all-RAW runner. 34 cells. pred from PREDICTIONS.md V2.
import sys, os, time, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08")
import forge_decode as F
TMP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap08"
def expected_distinct(dc,dlist):
    out=bytearray()
    out.append(0x41)
    out.extend([0x41]*1900)  # tokA match
    out.extend(range(1,101))  # tokB lits
    out.extend([0x64,0x64])  # tokB match d1 len2
    assert len(out)==2003
    for d in dlist:
        b=len(out)
        # match len2
        for k in range(2):
            out.append(out[b+k-d])
    assert len(out)==2003+2*dc
    return bytes(out)
def expected_alla(ds):
    return b'\x41'*ds

CELLS=[]
# A02..A08
A=[ [9,17],[9,17,10],[9,17,10,18],[9,17,10,18,11],[9,17,10,18,11,19],[9,17,10,18,11,19,12],[9,17,10,18,11,19,12,20] ]
for idx,dl in enumerate(A, start=2):
    CELLS.append((f"A{idx:02d}", "distinct", dl, 2003+2*len(dl), True))
# B09..B16
CELLS.append(("B09","distinct",[9,17,10,18,11,19,12,20,13],2021,True))
for dc in range(10,17):
    dl=[9,17]*(dc//2)+([9] if dc%2 else [])
    CELLS.append((f"B{dc:02d}","alla",dl,2001+2*dc,True))
# C
CELLS.append(("C17","distinct",[9,17,10,18,11,19,12,20,13,21,14,22,15,23,16,24,9],2037,True))
for dc in (24,25,32,33,40,46):
    dl=[9,17]*(dc//2)+([9] if dc%2 else [])
    CELLS.append((f"C{dc:02d}","alla",dl,2001+2*dc,True))
# E (skip E04 HUFFMAN)
CELLS.append(("E01","distinct",[57],2005,True))
CELLS.append(("E02","alla",[60],2003,True))
CELLS.append(("E03","alla",[113],2003,True))
CELLS.append(("E05","alla",[57,113],2005,True))
# F
CELLS.append(("F01","distinct",[2],2005,True))
for did,d in (("F02",4),("F03",6),("F04",8),("F05",10),("F06",12),("F07",14),("F08",16)):
    CELLS.append((did,"alla",[d],2003,True))

print(f"cells {len(CELLS)}")
logpath=os.path.join(TMP,"L1.log")
jf=open(logpath,"w")
jf.write(f"# L1 all-RAW {time.strftime('%Y-%m-%dT%H:%M:%S')} lib={F.LIBP}\n")
npass=0; nfail=0
for cid,kind,dlist,ds_pred,accept_pred in CELLS:
    t0=time.time()
    try:
        if kind=="distinct":
            blk,ds,boff,foff,bs,syms,sufs=F.build_distinct(len(dlist),dlist)
            exp=expected_distinct(len(dlist),dlist)
        else:
            blk,ds,boff,foff,bs,syms,sufs=F.build_alla(len(dlist),dlist)
            exp=expected_alla(ds)
        assert ds==ds_pred, f"ds {ds}!={ds_pred}"
        ret,buf=F.apple_decode(blk,ds)
        dt=time.time()-t0
        if accept_pred:
            if ret!=ds:
                res=f"{cid} FAIL pred ACCEPT {ds} meas REJECT ret={ret} dt={dt:.2f}s boff={boff} foff={foff} bslen={len(bs)}"
                nfail+=1
            else:
                got=F.ctypes.string_at(F.ctypes.addressof(buf),ret)
                if got==exp:
                    # tail hex for distinct
                    tail=got[2003:].hex() if kind=="distinct" else f"allA len {len(got)}"
                    res=f"{cid} PASS pred ACCEPT {ds} meas {ret} bytes OK tail={tail[:64]} dt={dt:.2f}s"
                    npass+=1
                else:
                    # find first diff
                    fd=next((i for i in range(len(exp)) if exp[i]!=got[i]), -1)
                    res=f"{cid} FAIL bytes diff first@{fd} exp={exp[fd:fd+8].hex() if fd>=0 else '?'} got={got[fd:fd+8].hex() if fd>=0 else '?'} dt={dt:.2f}s"
                    nfail+=1
        else:
            if ret==0:
                res=f"{cid} PASS pred REJECT meas 0 dt={dt:.2f}s"
                npass+=1
            else:
                res=f"{cid} FAIL pred REJECT meas {ret} dt={dt:.2f}s"
                nfail+=1
    except Exception as e:
        import traceback
        res=f"{cid} ERROR {e}\n{traceback.format_exc()}"
        nfail+=1
    print(res,flush=True); jf.write(res+"\n"); jf.flush()
jf.write(f"# done pass={npass} fail={nfail}\n"); jf.close()
print(f"done pass={npass} fail={nfail}")
