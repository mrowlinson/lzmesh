#!/usr/bin/env python3
"""p23-memo: n2-leg cutoff-breaker trap (closes ANSWER-1 proviso).

Cur match L_now in {40,48,64} at p (dist 2000) + n2 match L_n2 in
{8,24,48} at p+2 (dist 1500, overlap-constrained to preserve cur).
p+1 left natural. Read: does anything (h/r0/n2) break the >=40 HOLD?
Port side: take dump + q2probe duel row at p (win/cause). Oracle: takes.
"""
import os
import random
import sys

import trap

HERE = os.path.dirname(os.path.abspath(__file__))
Q2 = os.path.join(HERE, "q2probe")
OUT = os.path.join(HERE, "n2.tsv")
K = 24
D0 = 2000
D2 = 1500


def build_n2(k, lnow, ln2, primer):
    base = trap.gettext()
    p = trap.P0 + k * 37
    rng = random.Random(7000 + k)
    S0 = bytearray(rng.randrange(256) for _ in range(lnow + 1))
    S2 = bytearray(rng.randrange(256) for _ in range(ln2 + 1))
    ov = min(ln2, lnow - 2)
    S2[0:ov] = S0[2:2 + ov]
    buf = bytearray(base)
    buf[p - D0:p - D0 + lnow + 1] = S0
    # cur breaker at p+lnow: inside n2 span -> constrain S2, else buf write
    if lnow - 2 < ln2:
        S2[lnow - 2] = (S0[lnow] + 1) & 0xFF
    # n2 breaker at p+2+ln2: inside cur span -> constrain S2, else buf write
    n2inside = (ln2 < lnow - 2)
    if n2inside:
        S2[ln2] = (S0[2 + ln2] + 1) & 0xFF
    buf[p + 2 - D2:p + 2 - D2 + ln2 + 1] = S2
    buf[p:p + lnow] = S0[0:lnow]
    buf[p + 2:p + 2 + ln2] = S2[0:ln2]  # consistent with S0 on overlap
    if not (lnow - 2 < ln2):
        buf[p + lnow] = (S0[lnow] + 1) & 0xFF
    if not n2inside:
        buf[p + 2 + ln2] = (S2[ln2] + 1) & 0xFF
    assert bytes(buf[p:p + lnow]) == bytes(buf[p - D0:p - D0 + lnow])
    assert buf[p + lnow] != S0[lnow]
    assert bytes(buf[p + 2:p + 2 + ln2]) == bytes(buf[p + 2 - D2:p + 2 - D2 + ln2])
    assert buf[p + 2 + ln2] != S2[ln2]
    if primer:
        # primer 6B at dist D2 ending p-2 -> recent=D2, n2-leg eligible
        psrc = p - 7 - D2
        buf[p - 7:p - 1] = bytes(buf[psrc:psrc + 6])
    return bytes(buf), p


def duel_at(data):
    pre = os.path.join(HERE, "n2q")
    for s in [".duel.tsv", ".sum", ".takes.tsv"]:
        try:
            os.remove(pre + s)
        except OSError:
            pass
    c = trap.run([Q2, "enc", "e09"], data, env={"LZMESH_Q2": pre})
    assert c.returncode == 0
    rows = {}
    with open(pre + ".duel.tsv") as f:
        hdr = f.readline()
        for line in f:
            cols = line.split()
            rows[int(cols[0])] = cols
    return c.stdout, rows


def classify2(pms, oms, p, lnow, ln2):
    def side(ms, tag):
        mat_p = [m for m in ms if m[0] == p]
        mat_p1 = [m for m in ms if m[0] == p + 1]
        mat_p2 = [m for m in ms if m[0] == p + 2]
        cover = [m for m in ms if m[0] < p < m[0] + m[2]]
        if cover:
            return "COVERED", ""
        if mat_p and mat_p[0][1] == D0 and mat_p[0][2] == lnow:
            return "HOLD", f"sel={mat_p[0][3]}"
        if mat_p1:
            m = mat_p1[0]
            return f"FLIP1-d{m[1]}t{m[2]}s{m[3]}", ""
        if mat_p2:
            m = mat_p2[0]
            if m[1] == D2 and m[2] == ln2:
                return "FLIP2-n2", f"sel={m[3]}"
            return f"FLIP2-d{m[1]}t{m[2]}s{m[3]}", ""
        if mat_p:
            m = mat_p[0]
            return f"OTHER-d{m[1]}t{m[2]}s{m[3]}", ""
        return "LIT", ""
    return side(pms, "p"), side(oms, "o")


def run_cell(lnow, ln2, primer):
    for k in range(K):
        data, p = build_n2(k, lnow, ln2, primer)
        po = trap.enc_side(trap.PORT_CLI, data)
        pdec, pms = trap.dump_takes(po, "n")
        assert pdec == data
        if trap.block_at(trap.walk(po), p) != "C":
            continue
        if primer:
            prior = [m for m in pms if m[0] + m[2] <= p]
            if not prior or prior[-1][1] != D2:
                continue  # recent != D2: n2-leg not fed; retry
        oo = trap.enc_side(trap.ORACLE, data)
        odec, oms = trap.dump_takes(oo, "n2")
        assert odec == data
        (pv, pdet), (ov, odet) = classify2(pms, oms, p, lnow, ln2)
        if pv == "COVERED":
            continue
        # duel mechanism port-side
        qo, qrows = duel_at(data)
        assert qo == po, "q2probe must be byte-ident to port_cli"
        drow = qrows.get(p, None)
        mech = ("noduel" if drow is None
                else f"win={drow[14]} cause={drow[16]}")
        return {"tries": k + 1, "seed": k, "pos": p, "port": pv,
                "pdet": pdet, "mech": mech, "orac": ov, "odet": odet,
                "plen": len(po), "olen": len(oo)}
    return {"tries": K, "seed": -1, "pos": -1, "port": "NO-CONTROL",
            "pdet": "", "mech": "", "orac": "?", "odet": "",
            "plen": 0, "olen": 0}


def main():
    fh = open(OUT, "w")
    fh.write("lnow\tln2\tprimer\ttries\tseed\tpos\tport\tpdet\tmech\torac\todet\tplen\tolen\n")
    print("lnow ln2 primer tries seed pos port mech orac", flush=True)
    cells = [(40, 8, 0), (40, 24, 0), (40, 48, 0)]
    cells += [(lnow, ln2, 1) for lnow in [40, 48, 64] for ln2 in [8, 24, 48]]
    for lnow, ln2, primer in cells:
        r = run_cell(lnow, ln2, primer)
        fh.write(f"{lnow}\t{ln2}\t{primer}\t{r['tries']}\t{r['seed']}\t{r['pos']}\t{r['port']}\t{r['pdet']}\t{r['mech']}\t{r['orac']}\t{r['odet']}\t{r['plen']}\t{r['olen']}\n")
        fh.flush()
        print(f"{lnow} {ln2} {primer} {r['tries']} {r['seed']} {r['pos']} {r['port']} {r['mech']} {r['orac']} {r['pdet']} {r['odet']}", flush=True)
    fh.close()
    print("WROTE " + OUT, flush=True)


if __name__ == "__main__":
    sys.exit(main())
