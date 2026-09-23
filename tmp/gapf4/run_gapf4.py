#!/usr/bin/env python3
"""run_gapf4.py — own driver. Builds cells, encodes via own dlopen harness, parses own, MOK, scores vs guess."""
import os, sys, subprocess, hashlib, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gapf4_gen as G
import gapf4_parse as P
import guess_cost as C

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "gapf4_probe")
WORK = os.path.join(HERE, "cells")
LOGS = os.path.join(HERE, "logs")
os.makedirs(WORK, exist_ok=True); os.makedirs(LOGS, exist_ok=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout, r.stderr

def kv(out):
    d = {}
    for tok in out.replace("\n", " ").split():
        if "=" in tok:
            k, v = tok.split("=", 1); d[k] = v
    return d

def fnv_hex(b):
    h = 14695981039346656037
    for x in b: h = ((h ^ x) * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return "%016x" % h

CELLS = []
def A(cid, dN, dF, Lf, level=0xE09):
    sbc, sbn = C.sb(dN), C.sb(dF)
    preds = C.predict_all(7, Lf-1, dN, dF)
    CELLS.append({"id": cid, "kind": "ln7", "dN": dN, "dF": dF, "Lf": Lf, "level": level,
                  "len_cur": 7, "len_next": Lf-1, "pred_H0_skip": preds["H0"], "preds": preds})
def Bshort(cid, dFar, dNear, L, level=0xE05):
    preds = C.predict_all(7, L, dFar, dNear)
    CELLS.append({"id": cid, "kind": "short", "dFar": dFar, "dNear": dNear, "L": L, "level": level,
                  "len_cur": 7, "len_next": L, "pred_H0_skip": preds["H0"], "preds": preds})
def Bln7(cid, dN, dF, Lf, level=0xE05):
    A(cid, dN, dF, Lf, level)
def Ssingle(cid, d, L, level):
    CELLS.append({"id": cid, "kind": "single", "d": d, "L": L, "level": level})

# Group A (deck)
A("A01",200,1048576,11); A("A02",200,1048576,12); A("A03",200,1048576,13); A("A04",200,1048576,14)
A("A05",200,1048568,12); A("A06",200,1048568,13)
A("A07",20,1048568,13); A("A08",20,1048569,13)
A("A09",20,1048575,13); A("A10",20,1048576,13)
A("A11",100,1048576,12); A("A12",100,1048576,13)
A("A13",200,2097152,12); A("A14",200,2097152,13)
A("A15",100,2097152,12); A("A16",100,2097152,13)
A("A17",40,1048576,12); A("A18",40,1048576,13)
A("A19",40,2097152,13); A("A20",40,2097152,14)
A("A21",20,2097152,13); A("A22",20,2097152,14)
A("A23",40,2097144,13); A("A24",40,2097145,13)
A("A25",5000,1048568,11); A("A26",5000,1048569,11)
A("A27",5000,65536,10); A("A28",5000,65535,10)
A("A29",200,1048576,13,0xE05); A("A30",200,1048576,12,0xE05)
A("A31",200,70000,11); A("A32",200,70000,12)
A("A33",200,150000,11); A("A34",200,150000,12)
A("A35",200,600000,12); A("A36",200,600000,13)
Ssingle("A-C1",1048576,13,0xE09); Ssingle("A-C2",2097152,13,0xE09)
Ssingle("A-C3",1048569,13,0xE09); Ssingle("A-C4",200,7,0xE09)
# Group B short
Bshort("B01",1048576,10,4); Bshort("B02",1048576,10,5); Bshort("B03",1048576,10,6); Bshort("B04",1048576,10,3)
Bshort("B05",2097152,5,5); Bshort("B06",2097152,10,5); Bshort("B07",1048576,40,5); Bshort("B08",1048576,200,5)
Bshort("B09",5000,10,5); Bshort("B10",5000,10,6)
Bln7("B11",1000,8184,10,0xE05); Bln7("B12",1000,8185,10,0xE05); Bln7("B13",1000,8184,9,0xE05)
Bln7("B14",1000,5000,10,0xE05); Bln7("B15",100,5000,11,0xE05); Bln7("B16",100,5000,10,0xE05)
Bln7("B17",5000,60000,10,0xE05); Bln7("B18",5000,70000,10,0xE05)
Bln7("B19",20,5000,11,0xE05); Bln7("B20",20,5000,12,0xE05)
Bln7("B21",20,70000,12,0xE05); Bln7("B22",20,70000,13,0xE05)
Bshort("B23",1048576,10,7); Bshort("B24",1048576,10,8)
Bshort("B25",2097152,5,4); Bshort("B26",2097152,5,6)
Bshort("B27",10,1048576,7); Bshort("B28",1048576,10,7)
Ssingle("B29",1048576,7,0xE05); Ssingle("B30",10,5,0xE05)
Bln7("B31",40,5000,11,0xE05); Bln7("B32",40,5000,10,0xE05); Bln7("B33",40,6000,11,0xE05)
Bshort("B34",1048576,10,5,0xE09); Bshort("B35",2097152,5,5,0xE09)
Ssingle("B36a",5000,7,0xE05); Ssingle("B36b",1000,7,0xE05)

def build_single(d, L, seed, tail_len=5):
    import gapf4_gen as G2
    rng = G2.xorshift64star((seed ^ d ^ (L*0x12345)) & 0xFFFFFFFFFFFFFFFF)
    Ptn = bytes(G2.rand_bytes_nonzero(rng, L))
    N = d + L + tail_len
    b = bytearray(N)
    b[0:L] = Ptn; b[d:d+L] = Ptn
    b[d+L] = 0x58  # break longer
    return bytes(b), {"d": d, "L": L, "N": N}

def build_short_swap(dCurNear, dNextFar, lenCur, lenNext, tail_len=5, seed=0xC0FFEE):
    """Swap layout: cur cheap near, next expensive far. p=dNextFar. cur copy at p-dCur, next copy at p+1-dNext(~1)."""
    import gapf4_gen as G2
    Lq = max(lenCur, 1 + lenNext)
    rng = G2.xorshift64star((seed ^ (dCurNear*0x27D4EB2D) ^ (dNextFar*0x165667B1) ^ (lenNext*0x85EBCA6B)) & 0xFFFFFFFFFFFFFFFF)
    Q = bytearray(G2.rand_bytes_nonzero(rng, Lq))
    if Q[0] == Q[1]:
        Q[1] ^= 0xFF
        if Q[1] == 0: Q[1] = 1
    p = dNextFar
    N = p + Lq + tail_len
    b = bytearray(N)
    # next copy (far) at p+1-dNextFar = 1
    ns = p + 1 - dNextFar
    assert ns >= 1, "swap ns"
    b[ns:ns+lenNext] = Q[1:1+lenNext]
    # cur copy (near) at p-dCurNear
    cs = p - dCurNear
    b[cs:cs+lenCur] = Q[0:lenCur]
    # query at p
    b[p:p+Lq] = Q
    # gap between cur copy end and query: [cs+lenCur .. p-1] random (avoid zeros-run new)
    ga0, ga1 = cs+lenCur, p
    if ga1 > ga0:
        rb = G2.rand_bytes_nonzero(rng, ga1-ga0)
        b[ga0:ga1] = rb
        if b[p-1] == Q[0]:
            b[p-1] ^= 0xFF
            if b[p-1]==0: b[p-1]=1
    # tail break far longer: next lenNext at p+1, after query tail vs after far sea? tail[0] non-zero.
    b[p+Lq] = 0x58
    meta={"kind":"short-swap","dCur":dCurNear,"dNext":dNextFar,"lenCur":lenCur,"lenNext":lenNext,
          "p":p,"N":N,"sbCur":G2.sb(dCurNear),"sbNext":G2.sb(dNextFar),
          "Dsb":G2.sb(dNextFar)-G2.sb(dCurNear),"Dlen":lenNext-lenCur}
    return bytes(b), meta

def main(only=None):
    # build probe binary
    rc, out, err = run(["xcrun","clang","-g","-O0","-o",PROBE,os.path.join(HERE,"gapf4_probe.c"),"-ldl"])
    print("build probe rc",rc,err.strip()[:200])
    if rc != 0: sys.exit(1)
    # smoke
    for name, data in [("empty",b""),("A",b"A"),("AB",b"AB"),("S313",b"A"*16777216)]:
        if only and "SMOKE" not in only: break
        if name=="S313" and only and "S313" not in str(only): continue
        p = os.path.join(WORK,f"smoke_{name}.bin"); open(p,"wb").write(data)
        q = p+".lz"
        rc,o,e = run([PROBE,"enc","0xE05",p,q])
        print("smoke",name,rc,o.strip(),e.strip()[:100])
        if name=="S313":
            if rc==0 and os.path.exists(q):
                h=hashlib.sha256(open(q,'rb').read()).hexdigest()
                print("S313 sha",h,"expect 4a6f5581...")
    results=[]
    for c in CELLS:
        cid=c["id"]
        if only and not any(cid.startswith(x) for x in only if x!="SMOKE"):
            # only filter by prefix list
            pass
        if only and only!=["ALL"] and "SMOKE" not in only:
            # if only given as list of ids/prefixes, skip non-matching
            if not any(cid==x or cid.startswith(x) for x in only):
                continue
        t0=time.time()
        seed = 0xC0FFEE + int(''.join(ch for ch in cid if ch.isdigit()) or 0, 10) if any(ch.isdigit() for ch in cid) else 0xC0FFEE
        # stable seed per id
        seed = int(hashlib.sha256(cid.encode()).hexdigest()[:8],16)
        try:
            if c["kind"]=="ln7":
                ib, meta = G.build_ln7(c["dN"], c["dF"], c["Lf"], seed=seed)
                dN, dF, Lf = c["dN"], c["dF"], c["Lf"]
                exp_take_dist, exp_take_len = dN, 7
                exp_skip_dist, exp_skip_len = dF, Lf-1
            elif c["kind"]=="short":
                if c["id"]=="B27":
                    ib, meta = build_short_swap(c["dFar"], c["dNear"], 7, c["L"], seed=seed)
                    # B27: cur cheap (dFar=10), next expensive (dNear=1M). TAKE=>dFar len7, SKIP=>dNear len L.
                    exp_take_dist, exp_take_len = c["dFar"], 7
                    exp_skip_dist, exp_skip_len = c["dNear"], c["L"]
                else:
                    ib, meta = G.build_short(c["dFar"], c["dNear"], 7, c["L"], seed=seed)
                    # TAKE(cur)=far len7; SKIP(next)=near len L.
                    exp_take_dist, exp_take_len = c["dFar"], 7
                    exp_skip_dist, exp_skip_len = c["dNear"], c["L"]
            else:
                tl = 50 if c["id"]=="B30" else 5
                ib, meta = build_single(c["d"], c["L"], seed, tail_len=tl)
                exp_take_dist, exp_take_len = c["d"], c["L"]
                exp_skip_dist, exp_skip_len = None, None
            in_p=os.path.join(WORK,f"{cid}.bin"); lz_p=in_p+".lz"; dec_p=in_p+".dec"
            open(in_p,"wb").write(ib)
            lv=c.get("level",0xE05)
            rc,o,e=run([PROBE,"enc",hex(lv),in_p,lz_p])
            d=kv(o); enc=int(d.get("enc","0")); efnv=d.get("fnv","-")
            row={"id":cid,"kind":c["kind"],"level":hex(lv),"in_n":len(ib),"enc":enc,"enc_fnv":efnv,
                 "pred_H0_skip":bool(c.get("pred_H0_skip",False)),"preds":c.get("preds"),
                 "meta":meta,"enc_rc":rc,"enc_err":e.strip()[:200]}
            if enc==0:
                row["verdict"]="ENC0"; row["mok"]=0
                results.append(row); logrow(row); continue
            lz=open(lz_p,"rb").read()
            row["lz_sha12"]=hashlib.sha256(lz).hexdigest()[:12]
            # walk
            blocks,ok,err=P.walk(lz)
            row["walk"]=ok; row["walk_err"]=err
            row["nblocks"]=len(blocks)
            # parse comp blocks
            comps=[]
            huff_any=False
            for bl in blocks:
                if bl[0]=="comp":
                    _,pos,ds,bo,fo=bl
                    cp=P.parse_comp(lz,pos,ds,bo,fo)
                    comps.append(cp)
                    if cp.get("huffman"): huff_any=True
            row["huffman_any"]=huff_any
            row["comp_summary"]=[{"pos":x["pos"],"ds":x["ds"],"flags":hex(x["flags"]),"modes":x["modes"],
                "tc":x["tc"],"lc":x["lc"],"litc":x["litc"],"dc":x["dc"],"ib":x.get("ib"),
                "lanes":x.get("lane_lens"),"ok":x.get("ok"),"err":x.get("err","")} for x in comps]
            # find intended token: sole new_dist with dist in {exp_take_dist, exp_skip_dist}
            found=None; allnew=[]
            for cp in comps:
                if not cp.get("ok") or cp.get("huffman"): continue
                try:
                    sufs=P.dist_suffixes(lz,cp)
                except Exception as ex:
                    row.setdefault("parse_err",[]).append(f"suf:{ex}"); continue
                try:
                    dsyms=cp["subs"][3]
                    dists=P.dists_decode(dsyms,sufs)
                except Exception as ex:
                    row.setdefault("parse_err",[]).append(f"d:{ex}"); continue
                try:
                    info,err2=P.tokens_replay(cp,sufs)
                except Exception as ex:
                    row.setdefault("parse_err",[]).append(f"tok:{ex}"); continue
                if info is None:
                    row.setdefault("parse_err",[]).append(f"tok:{err2}"); continue
                for t in info["toks"]:
                    if t["new"]==1:
                        allnew.append((t["dist"],t["mlen"],t["byte"],cp["pos"],t["idx"]))
                        if t["dist"] in (exp_take_dist,exp_skip_dist):
                            # prefer EXACT len (TAKE len7 or SKIP len expected); extras are far-remainder shorts (len5/6 vs 11/12)
                            # take last exact; else last matching (OTHER)
                            cand={"dist":t["dist"],"mlen":t["mlen"],"byte":t["byte"],
                                   "lit_run":t["lit_run"],"pos":cp["pos"],"tidx":t["idx"],
                                   "info":info,"dists":dists,"sufs":sufs,"syms":list(dsyms)}
                            exact = (t["dist"]==exp_take_dist and t["mlen"]==exp_take_len) or \
                                    (exp_skip_dist is not None and t["dist"]==exp_skip_dist and t["mlen"]==exp_skip_len)
                            if exact:
                                found=cand; found["_exact"]=True
                            elif found is None or not found.get("_exact"):
                                found=cand
            row["allnew"]=allnew[:12]
            if found:
                if found["dist"]==exp_take_dist and found["mlen"]==exp_take_len:
                    row["meas"]="TAKE"; row["meas_skip"]=False
                elif exp_skip_dist is not None and found["dist"]==exp_skip_dist and found["mlen"]==exp_skip_len:
                    row["meas"]="SKIP"; row["meas_skip"]=True
                else:
                    row["meas"]=f"OTHER d{found['dist']} L{found['mlen']}"
                    row["meas_skip"]=None
                row["found"]= {k:(v if k not in ("info","dists","sufs","syms") else str(v)[:300]) for k,v in found.items()}
            else:
                row["meas"]="MISS"; row["meas_skip"]=None
            # decode MOK
            rc2,o2,e2=run([PROBE,"dec",lz_p,dec_p,str(len(ib))])
            d2=kv(o2); dec=int(d2.get("dec","0"))
            mok=0
            if dec==len(ib) and os.path.exists(dec_p):
                mok=1 if open(dec_p,"rb").read()==ib else 0
            row["dec"]=dec; row["mok"]=mok; row["dec_fnv"]=d2.get("fnv","-")
            # score H0
            if row.get("meas_skip") is not None:
                row["H0_hit"]=(row["meas_skip"]==row["pred_H0_skip"])
            # per-rival hits
            if row.get("meas_skip") is not None and c.get("preds"):
                rh={}
                for k,v in c["preds"].items():
                    rh[k]=(row["meas_skip"]==bool(v))
                row["rival_hits"]=rh
            row["secs"]=round(time.time()-t0,2)
            results.append(row); logrow(row)
        except Exception as ex:
            import traceback
            row={"id":cid,"verdict":"EXC","exc":str(ex)[:500],"tb":traceback.format_exc()[-2000:]}
            results.append(row); logrow(row)
    open(os.path.join(LOGS,"results.json"),"w").write(json.dumps(results,indent=1))
    # summary
    n=len(results); mok=sum(1 for r in results if r.get("mok")==1)
    scored=[r for r in results if r.get("meas_skip") is not None]
    h0hit=sum(1 for r in scored if r.get("H0_hit"))
    print(f"DONE n={n} mok={mok} scored={len(scored)} H0hit={h0hit}")
    for r in scored:
        if not r.get("H0_hit"):
            print("MISS-H0",r["id"],r.get("meas"),"pred_skip",r.get("pred_H0_skip"),r.get("allnew"))

def logrow(row):
    with open(os.path.join(LOGS,"cells.log"),"a") as f:
        f.write(json.dumps(row)[:4000]+"\n")
    print(row.get("id"),row.get("meas",row.get("verdict","?")),"mok",row.get("mok"),
          "H0",row.get("H0_hit"),"enc",row.get("enc"),"walk",row.get("walk"),
          "huff",row.get("huffman_any"),"new",str(row.get("allnew"))[:160])

if __name__=="__main__":
    only=sys.argv[1:] or None
    if only==["ALL"]: only=None
    main(only)
