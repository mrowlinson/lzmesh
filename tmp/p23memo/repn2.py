#!/usr/bin/env python3
"""p23-memo Q2: rep-leg + n2-leg trap grids (lead arm).

General implant pair: match A (len LA @DA) at p, match B (len LB @DB)
at p+off (off=1 rep-leg, off=2 n2-leg), text carrier, optional rep primer
(6B @DP ending p-2, primer-verify recent==DP). Screens: C-route both,
primer recent, leg-visibility (r0h==1 rep / n2e==1 n2 via q2probe).
Reads: port win/cause + takes; oracle takes + sel path (rep sel<=3).
"""
import os
import random
import sys

import trap
from n2trap import duel_at

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "repn2.tsv")
K = 24
DA = 2000
DB = 1500
DP = 1500


def build_pair(k, LA, off, LB, primer):
    base = trap.gettext()
    p = trap.P0 + k * 37
    rng = random.Random(9000 + k)
    A = bytearray(rng.randrange(256) for _ in range(LA + 1))
    B = bytearray(rng.randrange(256) for _ in range(LB + 1))
    ov = min(LB, max(0, LA - off))
    B[0:ov] = A[off:off + ov]
    buf = bytearray(base)
    buf[p - DA:p - DA + LA + 1] = A
    # A breaker at p+LA: inside B span?
    a_in_b = (LA - off < LB)
    if a_in_b:
        B[LA - off] = (A[LA] + 1) & 0xFF
    # B breaker at p+off+LB: inside A span?
    b_in_a = (off + LB < LA)
    if b_in_a:
        B[LB] = (A[off + LB] + 1) & 0xFF
    buf[p + off - DB:p + off - DB + LB + 1] = B
    buf[p:p + LA] = A[0:LA]
    buf[p + off:p + off + LB] = B[0:LB]
    if not a_in_b:
        buf[p + LA] = (A[LA] + 1) & 0xFF
    if not b_in_a:
        buf[p + off + LB] = (B[LB] + 1) & 0xFF
    assert bytes(buf[p:p + LA]) == bytes(buf[p - DA:p - DA + LA])
    assert buf[p + LA] != A[LA]
    assert bytes(buf[p + off:p + off + LB]) == bytes(buf[p + off - DB:p + off - DB + LB])
    assert buf[p + off + LB] != B[LB]
    if primer:
        psrc = p - 7 - DP
        buf[p - 7:p - 1] = bytes(buf[psrc:psrc + 6])
    return bytes(buf), p


def primer_ok(pms, p):
    prior = [m for m in pms if m[0] + m[2] <= p]
    return bool(prior and prior[-1][1] == DP)


def run_rep(clen, r0l):
    for k in range(K):
        data, p = build_pair(k, clen, 1, r0l, True)
        po = trap.enc_side(trap.PORT_CLI, data)
        pdec, pms = trap.dump_takes(po, "r")
        assert pdec == data
        if trap.block_at(trap.walk(po), p) != "C":
            continue
        if not primer_ok(pms, p):
            continue
        qo, qrows = duel_at(data)
        assert qo == po
        drow = qrows.get(p)
        if drow is None or drow[4] != "1":
            continue  # need r0h=1 row
        oo = trap.enc_side(trap.ORACLE, data)
        odec, oms = trap.dump_takes(oo, "r2")
        assert odec == data
        pv = takes_verdict(pms, p, 1, r0l, clen)
        ov = takes_verdict(oms, p, 1, r0l, clen)
        mech = f"win={drow[14]} cause={drow[16]} r0l={drow[5]}"
        return rec(k, p, pv, ov, mech, po, oo)
    return norec()


def run_n2(clen, n2l):
    for k in range(K):
        data, p = build_pair(k, clen, 2, n2l, True)
        po = trap.enc_side(trap.PORT_CLI, data)
        pdec, pms = trap.dump_takes(po, "n")
        assert pdec == data
        if trap.block_at(trap.walk(po), p) != "C":
            continue
        if not primer_ok(pms, p):
            continue
        qo, qrows = duel_at(data)
        assert qo == po
        drow = qrows.get(p)
        if drow is None or drow[10] != "1":
            continue  # need n2e=1 row
        oo = trap.enc_side(trap.ORACLE, data)
        odec, oms = trap.dump_takes(oo, "n2")
        assert odec == data
        pv = takes_verdict(pms, p, 2, n2l, clen)
        ov = takes_verdict(oms, p, 2, n2l, clen)
        mech = (f"win={drow[14]} cause={drow[16]} "
                f"n2h={drow[11]} n2l={drow[12]}")
        return rec(k, p, pv, ov, mech, po, oo)
    return norec()


def takes_verdict(ms, p, off, LB, LA):
    mat_p = [m for m in ms if m[0] == p]
    mat_q = [m for m in ms if m[0] == p + off]
    cover = [m for m in ms if m[0] < p < m[0] + m[2]]
    if cover:
        return ("COVERED", "")
    if mat_p and mat_p[0][1] == DA and mat_p[0][2] == LA:
        return ("HOLD", f"sel={mat_p[0][3]}")
    if mat_p:
        m = mat_p[0]
        return (f"OTHER@d{m[1]}t{m[2]}s{m[3]}", "")
    # no take at p: p literal; check p+1 (off=2 allows mid literal too)
    if off == 2:
        mat_p1 = [m for m in ms if m[0] == p + 1]
        if mat_p1:
            m = mat_p1[0]
            return (f"FLIP1-d{m[1]}t{m[2]}s{m[3]}", "")
    if mat_q:
        m = mat_q[0]
        path = "rep" if m[3] <= 3 else "slot"
        if m[1] == DB and m[2] == LB:
            return (f"FLIP{off}-{path}", f"d={m[1]} take={m[2]} sel={m[3]}")
        return (f"FLIP{off}-d{m[1]}t{m[2]}s{m[3]}", "")
    return ("LIT", "")


def rec(k, p, pv, ov, mech, po, oo):
    return {"tries": k + 1, "seed": k, "pos": p, "port": pv[0],
            "pdet": pv[1], "mech": mech, "orac": ov[0], "odet": ov[1],
            "plen": len(po), "olen": len(oo)}


def norec():
    return {"tries": K, "seed": -1, "pos": -1, "port": "NO-CONTROL",
            "pdet": "", "mech": "", "orac": "?", "odet": "",
            "plen": 0, "olen": 0}


def main():
    fh = open(OUT, "w")
    fh.write("leg\tLA\tLB\ttries\tseed\tpos\tport\tpdet\tmech\torac\todet\tplen\tolen\n")
    print("leg LA LB tries seed pos port mech orac", flush=True)
    for clen in [4, 8, 16]:
        for r0l in [3, 4, 6, 8, 12, 16, 24]:
            r = run_rep(clen, r0l)
            w(fh, "rep", clen, r0l, r)
    for clen in [8, 16]:
        for n2l in [4, 8, 16, 32]:
            r = run_n2(clen, n2l)
            w(fh, "n2", clen, n2l, r)
    fh.close()
    print("WROTE " + OUT, flush=True)


def w(fh, leg, LA, LB, r):
    fh.write(f"{leg}\t{LA}\t{LB}\t{r['tries']}\t{r['seed']}\t{r['pos']}\t{r['port']}\t{r['pdet']}\t{r['mech']}\t{r['orac']}\t{r['odet']}\t{r['plen']}\t{r['olen']}\n")
    fh.flush()
    print(f"{leg} {LA} {LB} {r['tries']} {r['seed']} {r['pos']} {r['port']} {r['mech']} {r['orac']} {r['pdet']} {r['odet']}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
