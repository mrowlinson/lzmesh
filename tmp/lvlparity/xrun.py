#!/usr/bin/env python3
"""xrun — supplementary X cells (POST-HOC exploratory, NOT pre-predicted).
reason: M-series + T-01/02/05/06/09/10/11 all landed raw (enc=in+6), masking token-level
thresholds. X cells force compressed blocks via anchor matches, then probe boundaries.
also: LIT-08 retest (only L9!=L5 cell) + single-match raw->compressed flip scan.
levels: E00,E01,E05,E09 only (reject set already proven 402/402 zeros + scratch 0).
"""
import os, subprocess, time

ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvlparity"
CELLS=ROOT+"/cells"; ENC=ROOT+"/enc"; DEC=ROOT+"/dec"; PROBE=ROOT+"/lvlprobe"
os.makedirs(CELLS,exist_ok=True)

def xs(seed,n):
    x=seed&0xFFFFFFFF or 0x12345678
    o=bytearray()
    for _ in range(n):
        x^=(x<<13)&0xFFFFFFFF; x&=0xFFFFFFFF; x^=(x>>17); x^=(x<<5)&0xFFFFFFFF; x&=0xFFFFFFFF
        o.append((x>>9)&0xFF)
    return bytes(o)

def copy_from(buf, dist, ln):
    b=bytearray(buf); pos=len(b)
    for i in range(ln): b.append(b[pos-dist+i])
    return bytes(b)

def gen():
    X={}
    # X-A08/X-A09: anchor 64B@D8 forces compression; probe 8/9B@D512 tests minmatch in-block
    for nm,PL in (("X-A08",8),("X-A09",9)):
        b=xs(200,512); b=copy_from(b,8,64); b+=xs(201,32)
        pos=len(b); src=pos-512
        b=bytearray(b)
        for i in range(PL): b.append(b[src+i])
        b+=xs(202,64); X[nm]=bytes(b)
    # X-F*: single-match flip scan L @D512 (random dict, no anchor)
    for L in (16,24,32,48):
        b=xs(210,512); b=copy_from(b,512,L); b+=xs(211,64); X[f"X-F{L:02d}"]=b
    # X-LIT8B: alpha-4 2048B (LIT-08 retest, bigger)
    raw=xs(5,2048); X["X-LIT8B"]=bytes(v%4 for v in raw)
    # X-LIT2B: alpha-2 1024B (binary source, Huffman stress)
    raw=xs(6,1024); X["X-LIT2B"]=bytes(v&1 for v in raw)
    # X-BE7/X-BE8: anchor-forced + backward-extendable 7/8
    for nm,XL in (("X-BE7",7),("X-BE8",8)):
        Xc=xs(220,XL); S=xs(221,16)
        base=bytearray(xs(222,512))
        base=bytearray(copy_from(bytes(base),8,64))  # anchor
        base+=xs(223,32)
        p=len(base)+XL; D=128
        base[p-D-XL:p-D]=Xc; base[p-D:p-D+16]=S
        cell=bytes(base)+Xc+S+bytes([(S[-1]+1)&0xFF])+xs(224,64)
        X[nm]=cell
    return X

def run_probe(alg,inp,enc,decp):
    r=subprocess.run([PROBE,alg,inp,enc,decp],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=60)
    return (r.stdout.strip() if r.returncode==0 else "ERR "+r.stderr.strip())

def main():
    t0=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
    X=gen()
    print(f"xcells: {len(X)} start={t0}")
    for cid,d in sorted(X.items()): open(f"{CELLS}/{cid}.bin","wb").write(d)
    with open(ROOT+"/runsX.log","w") as log:
        log.write(f"# X runs start={t0}\ncell\tlevel\tin_len\tenc_len\tdec_len\tmok\tfnv_in\tfnv_enc\tfnv_dec\tess\tdss\n")
        for cid in sorted(X):
            for lv in ("E00","E01","E05","E09"):
                out=run_probe(lv,f"{CELLS}/{cid}.bin",f"{ENC}/{cid}_{lv}.bin",f"{DEC}/{cid}_{lv}.bin")
                log.write(f"{cid}\t{lv}\t{out}\n"); log.flush()
            print("done",cid)
    open(ROOT+"/CHECKPOINT-runsX.done","w").write(f"X done {t0}\n")

if __name__=="__main__": main()
