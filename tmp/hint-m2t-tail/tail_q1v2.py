#!/usr/bin/env python3
"""M2T-tail Q1+Q2 v2: boundary-valid Q', long heads (to 256), PC2 liveness
(plant prev-take-src head), COVERED detection, tail-byte clean-kill leg.
Black-box: oracle_probe enc + takedec3 + input bytes. ZERO port/src."""
import sys, json, os, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t")
from m2t_q6v2 import enc, mb_takes, lcp
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
VDIRS = [R + "/tmp/verify-s/head-full/vectors", R + "/tmp/verify-s/head-hold/vectors",
         R + "/tmp/umerge2/full/vectors", R + "/tmp/byteexact/rescore-t/vectors"]
OUT = R + "/tmp/hint-m2t-tail/q1_transplant_v2.jsonl"
HS = (10, 12, 16, 20, 24, 32, 48, 64, 96, 128, 192, 256)

def findvec(bn):
    for d in VDIRS:
        c = d + "/" + bn
        if os.path.exists(c):
            return c
    raise KeyError(bn)

def occs(data, head):
    o = []; i = data.find(head)
    while i != -1:
        o.append(i); i = data.find(head, i + 1)
    return o

def uniq_head(data, p):
    for H in HS:
        if p + H > len(data):
            break
        h = bytes(data[p:p + H])
        if occs(data, h) == [p]:
            return H, h
    return None, None

def key4(t):
    return (t[0], t[1], t[2], t[3])

def run_row(r):
    cell = r["cell"]; Q = r["m"] + r["run"]; TIEEND = Q + r["len"]
    data = bytes(open(findvec(cell), "rb").read())
    o = enc(OP, "e09", data); To, eo = mb_takes(o)
    tie = [t for t in To if t[0] + t[1] == Q]
    repro = ("OK" if tie and tie[0][3] == r["do"] and tie[0][2] == r["len"]
             else f"MISMATCH")
    src_o, src_p = Q - r["do"], Q - r["dp"]
    Ho, ho = uniq_head(data, src_o)
    Hp, hp = uniq_head(data, src_p)
    # boundary-valid Q': run=0, same blk, m>TIEEND, no take spans m, base-head differs
    cands = []
    for t in To:
        m = t[0]
        if not (t[1] == 0 and m > TIEEND and t[6] == r["blk"]):
            continue
        if any(u[0] < m < u[0] + u[1] + u[2] for u in To):
            continue
        cands.append(m)
        if len(cands) >= 6:
            break
    res = {"cell": cell, "i": r["i"], "Q": Q, "len": r["len"], "do": r["do"],
           "dp": r["dp"], "src_o": src_o, "src_p": src_p, "repro": repro,
           "Ho": Ho, "Hp": Hp, "Qcands": cands, "probes": []}
    # prev-take map for PC2 (nearest take with Q < Qp)
    for Qp in cands:
        prev = [t for t in To if t[0] + t[1] < Qp]
        pc2 = None
        if prev:
            pt = prev[-1]; pq = pt[0] + pt[1]; psrc = pq - pt[3]
            if psrc >= 0:
                Hh, hh = uniq_head(data, psrc)
                if Hh and bytes(data[Qp:Qp + Hh]) != hh:
                    pc2 = (psrc, Hh, hh)
        tests = [("o", src_o, Ho, ho), ("p", src_p, Hp, hp)]
        if pc2:
            tests.append(("c2", pc2[0], pc2[1], pc2[2]))
        for tag, src, H, h in tests:
            if H is None:
                res["probes"].append({"Qp": Qp, "tag": tag, "skip": "nonuniq"})
                continue
            if bytes(data[Qp:Qp + H]) == h:
                res["probes"].append({"Qp": Qp, "tag": tag, "skip": "same-head"})
                continue
            m = bytearray(data); m[Qp:Qp + H] = h; m = bytes(m)
            if occs(m, h) != [src, Qp]:
                res["probes"].append({"Qp": Qp, "tag": tag, "skip": "postplant-multi"})
                continue
            o2 = enc(OP, "e09", m); T2, e2 = mb_takes(o2)
            pre2 = [key4(t) for t in T2 if t[0] + t[1] < Qp]
            pre0 = [key4(t) for t in To if t[0] + t[1] < Qp]
            at = [t for t in T2 if t[0] + t[1] == Qp]
            cov = [(t[0], t[1], t[2], t[3]) for t in T2
                   if t[0] < Qp < t[0] + t[1] + t[2]]
            if cov:
                v = "COVERED"
            elif not at:
                v = "DARK"
            elif any(t[3] == Qp - src for t in at):
                v = "HIT"
            else:
                v = "OTHER"
            res["probes"].append({"Qp": Qp, "tag": tag, "preok": pre2 == pre0,
                                  "v": v, "at": [(t[0], t[1], t[2], t[3], t[4]) for t in at],
                                  "cov": cov, "want": Qp - src, "H": H, "decerr": e2})
    # tail-byte clean-kill-do: kill 1B at covering-take-end if inside tie window
    kill = "skip-nocov"
    for t in To:
        m, run, ml = t[0], t[1], t[2]
        if m <= src_o < m + run + ml:
            end = m + run + ml
            if src_o <= end < src_o + r["len"] and end < len(data):
                m2 = bytearray(data); m2[end] ^= 0xFF; m2 = bytes(m2)
                if lcp(m2, Q, src_o) >= r["len"]:
                    kill = {"at": end, "fail": "kill-ineffective"}
                    break
                o3 = enc(OP, "e09", m2); T3, e3 = mb_takes(o3)
                pre3 = [key4(t) for t in T3 if t[0] + t[1] < Q]
                pre0 = [key4(t) for t in To if t[0] + t[1] < Q]
                at = [t for t in T3 if t[0] + t[1] == Q]
                kd = "DUEL" if (at and at[0][3] == r["dp"] and at[0][2] == r["len"]) else "SHADOW"
                kill = {"at": end, "preok": pre3 == pre0, "v": kd,
                        "take": [(t[0], t[1], t[2], t[3], t[4]) for t in at],
                        "decerr": e3}
            else:
                kill = "skip-geometry"
            break
    else:
        # src_o in RUN: 4B kill
        if src_o + 4 <= len(data):
            m2 = bytearray(data)
            for k in range(4):
                m2[src_o + k] ^= 0xFF
            m2 = bytes(m2)
            o3 = enc(OP, "e09", m2); T3, e3 = mb_takes(o3)
            pre3 = [key4(t) for t in T3 if t[0] + t[1] < Q]
            pre0 = [key4(t) for t in To if t[0] + t[1] < Q]
            at = [t for t in T3 if t[0] + t[1] == Q]
            kd = "DUEL" if (at and at[0][3] == r["dp"] and at[0][2] == r["len"]) else "SHADOW"
            kill = {"at": src_o, "preok": pre3 == pre0, "v": kd,
                    "take": [(t[0], t[1], t[2], t[3], t[4]) for t in at], "decerr": e3}
    res["kill_do"] = kill
    return res

def main():
    rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
    direct = [r for r in rows if r.get("tb_do") is not None and r.get("tb_dp") is not None]
    fout = open(OUT, "w")
    for r in direct:
        res = run_row(r)
        fout.write(json.dumps(res) + "\n"); fout.flush()
        print(f"{res['cell']} i{res['i']} Q{res['Q']} l{res['len']} do{res['do']} "
              f"dp{res['dp']} repro={res['repro']} Ho={res['Ho']} Hp={res['Hp']}")
        print(f"  Qc={res['Qcands']}")
        for p in res["probes"]:
            print(f"  Qp={p['Qp']} {p['tag']}: {p.get('v', p.get('skip'))} "
                  f"preok={p.get('preok')} at={p.get('at')} cov={p.get('cov')} "
                  f"want={p.get('want')} H={p.get('H')} de={p.get('decerr')}")
        print(f"  kill_do={res['kill_do']}")
    fout.close()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
