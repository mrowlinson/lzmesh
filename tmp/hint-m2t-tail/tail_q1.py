#!/usr/bin/env python3
"""M2T-tail Q1+Q2: DUEL-vs-SHADOW transplant census over 8 direct rows.
Method: A-F1-2(a) transplant. Plant unique headH(src_p) [and src_o as positive
control] at downstream take-site Q'. Pre-ok upstream takes. HIT(d=Q'-src)=stored.
  src_p HIT -> DUEL (tiebreak applies). src_p MISS + src_o HIT same Q' -> SHADOW.
Black-box: oracle_probe enc + takedec3 + input bytes. ZERO port/src."""
import sys, json, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t")
from m2t_q6v2 import enc, mb_takes, lcp
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
VDIRS = [R + "/tmp/verify-s/head-full/vectors", R + "/tmp/verify-s/head-hold/vectors",
         R + "/tmp/umerge2/full/vectors", R + "/tmp/byteexact/rescore-t/vectors"]
OUT = R + "/tmp/hint-m2t-tail/q1_transplant.jsonl"

import os, glob
def findvec(bn):
    cands = [d + "/" + bn for d in VDIRS]
    got = [c for c in cands if os.path.exists(c)]
    hs = set(hashlib.md5(open(c, "rb").read()).hexdigest() for c in got)
    return got[0], len(got), len(hs)

def occs(data, head, start=0):
    o = []; i = data.find(head, start)
    while i != -1:
        o.append(i); i = data.find(head, i + 1)
    return o

def uniq_head(data, p, Hs=(10, 12, 16, 20, 24, 32)):
    for H in Hs:
        if p + H > len(data):
            return None, None, None
        h = bytes(data[p:p + H])
        oo = occs(data, h)
        if oo == [p]:
            return H, h, oo
    h32 = bytes(data[p:p + 32])
    return None, h32, occs(data, h32)

def key4(t):
    return (t[0], t[1], t[2], t[3])  # m,run,len,d

def coverage(To, pos):
    for idx, t in enumerate(To):
        m, run, ml = t[0], t[1], t[2]
        if m <= pos < m + run + ml:
            return (idx, m, run, ml, pos - m)
    return None

def run_row(r):
    cell = r["cell"]; Q = r["m"] + r["run"]
    vf, ncopy, nhash = findvec(cell)
    data = bytes(open(vf, "rb").read())
    o = enc(OP, "e09", data); To, eo = mb_takes(o)
    tie = [t for t in To if t[0] + t[1] == Q]
    repro = ("OK" if tie and tie[0][3] == r["do"] and tie[0][2] == r["len"]
             else f"MISMATCH tie={[(t[0], t[1], t[2], t[3]) for t in tie]}")
    src_o, src_p = Q - r["do"], Q - r["dp"]
    cov_o, cov_p = coverage(To, src_o), coverage(To, src_p)
    Ho, ho, oo_o = uniq_head(data, src_o)
    Hp, hp, oo_p = uniq_head(data, src_p)
    # Q' cands: downstream run=0 takes, same blk, base-head differs from plant
    cands = []
    for t in To:
        if t[1] == 0 and t[0] > Q + r["len"] and t[6] == r["blk"]:
            if Hp and bytes(data[t[0]:t[0] + Hp]) != hp:
                cands.append(t[0])
            if len(cands) >= 3:
                break
    res = {"cell": cell, "i": r["i"], "Q": Q, "len": r["len"], "do": r["do"],
           "dp": r["dp"], "src_o": src_o, "src_p": src_p, "vec": vf,
           "copies": ncopy, "nhash": nhash, "repro": repro, "decerr": eo,
           "cov_o": cov_o, "cov_p": cov_p, "Ho": Ho, "Hp": Hp,
           "nocc_o32": None if Ho else len(oo_o), "nocc_p32": None if Hp else len(oo_p),
           "Qcands": cands, "probes": []}
    for Qp in cands:
        for tag, src, H, h in (("o", src_o, Ho, ho), ("p", src_p, Hp, hp)):
            if H is None:
                res["probes"].append({"Qp": Qp, "tag": tag, "skip": "nonuniq-head"})
                continue
            m = bytearray(data); m[Qp:Qp + H] = h
            m = bytes(m)
            oo2 = occs(m, h)
            if oo2 != [src, Qp]:
                res["probes"].append({"Qp": Qp, "tag": tag,
                                      "skip": f"postplant-occs={oo2}"})
                continue
            if lcp(m, Qp, src) < H:
                res["probes"].append({"Qp": Qp, "tag": tag, "skip": "lcp-short"})
                continue
            o2 = enc(OP, "e09", m); T2, e2 = mb_takes(o2)
            pre2 = [key4(t) for t in T2 if t[0] + t[1] < Qp]
            pre0 = [key4(t) for t in To if t[0] + t[1] < Qp]
            preok = (pre2 == pre0)
            at = [t for t in T2 if t[0] + t[1] == Qp]
            if not at:
                v = "DARK"
            elif any(t[3] == Qp - src for t in at):
                v = "HIT"
            else:
                v = "OTHER"
            res["probes"].append({"Qp": Qp, "tag": tag, "preok": preok, "v": v,
                                  "at": [(t[0], t[1], t[2], t[3], t[4]) for t in at],
                                  "want": Qp - src, "decerr": e2})
    # pox-kill-do leg iff src_o head4 in RUN (causally clean)
    pox = None
    if cov_o is None and src_o + 4 <= len(data):
        m = bytearray(data)
        for k in range(4):
            m[src_o + k] ^= 0xFF
        o3 = enc(OP, "e09", bytes(m)); T3, e3 = mb_takes(o3)
        pre3 = [key4(t) for t in T3 if t[0] + t[1] < Q]
        pre0 = [key4(t) for t in To if t[0] + t[1] < Q]
        at = [t for t in T3 if t[0] + t[1] == Q]
        pox = {"preok": pre3 == pre0,
               "at": [(t[0], t[1], t[2], t[3], t[4]) for t in at],
               "want_duel": (r["dp"], r["len"]), "decerr": e3}
    res["pox_do"] = pox if pox else ("skip-covered" if cov_o else "skip-oob")
    return res

def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
    direct = [r for r in rows if r.get("tb_do") is not None and r.get("tb_dp") is not None]
    assert len(direct) == 8, len(direct)
    fout = open(OUT, "w")
    for r in direct:
        res = run_row(r)
        fout.write(json.dumps(res) + "\n"); fout.flush()
        print(f"{res['cell']} i{res['i']} Q{res['Q']} l{res['len']} do{res['do']} "
              f"dp{res['dp']} repro={res['repro']} copies={res['copies']}/{res['nhash']} "
              f"Ho={res['Ho']} Hp={res['Hp']} Qc={res['Qcands']}")
        print(f"  cov_o={res['cov_o']} cov_p={res['cov_p']}")
        for p in res["probes"]:
            print(f"  Qp={p['Qp']} {p['tag']}: {p.get('v', p.get('skip'))} "
                  f"preok={p.get('preok')} at={p.get('at')} want={p.get('want')}")
        print(f"  pox_do={res['pox_do']}")
    fout.close()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
