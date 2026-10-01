#!/usr/bin/env python3
"""p24-memo A2: rep-win hash-probe suppression bed (oracle vs port, e09).

cur at p (len L in {8,16} @ 2000) loses to rep0@+1 (len L+4 @ d_rep in
{12,1500}, primer-set recent). +1's hash key H2 has older writer o2
(len L+4). Downstream q=(p+1+L+4)+4 reads H2: HIT-PLUS1 (q-(p+1): +1
visible) vs HOLD-OLDER (suppression observable). Control arm: rep killed
(2B head mismatch) so hash@+1 wins -> HIT-PLUS1 expected (sanity).
d_rep=12 rep-arm: older = rep-source (o2 buried); all other cells o2.
N=8 pairs per (L, d_rep). Dual-side control (take at p+1 right
len/dist/sel + LIT at p).
"""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PORT_CLI = os.path.join(HERE, "port_cli")
ORACLE = os.path.join(HERE, "oracle_probe")
PROBE = os.path.join(HERE, "p24probe")

P0 = 131072
D_CUR = 2000
K = 24
N = 8
TEXT = None


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def gettext():
    global TEXT
    if TEXT is None:
        TEXT = open(os.path.join(HERE, "..", "..", "port", "bench",
                                 "corpus", "text-256k.bin"), "rb").read()
    return TEXT


def takes_of(blob):
    df = os.path.join(HERE, "a2.dump.tmp")
    if os.path.exists(df):
        os.remove(df)
    p = run([PROBE, "dec", "e09"], blob, env={"LZMESH_DUMP": df})
    assert p.returncode == 0, p.returncode
    out = []
    for ln in open(df):
        f = ln.split()
        if f[0] == "M":
            out.append((int(f[1]) + int(f[2]), int(f[4]), int(f[3]),
                        int(f[5])))
    os.remove(df)
    return out


def take_at(takes, P):
    for (m, t, d, s) in takes:
        if m == P:
            return (t, d, s)
        if m < P < m + t:
            return ("COVERED", None, None)
    return ("LIT", None, None)


def build(P, L, d_rep, control):
    seed = (P * 131 + L * 17 + d_rep + (777 if control else 0)) & 0xFFFFFFFF
    rng = random.Random(seed)
    text = gettext()
    buf = bytearray(text)
    p = P
    RL = L + 4
    # Consistent R4/C pair:
    #  - rep-take [p+1, p+1+RL) overwrites cur [p+1, p+L): R4[0:L-1] = C[1:L].
    #  - d_rep=12: rep-source [p-11, p+9) overlaps cur [p, p+L):
    #    R4[11:11+L] slots must equal C. With R4[0:L-1]=C[1:L] this forces
    #    C[12:16]=C[0:4] for L=16 (period-12 patch); L=8 disjoint.
    R4b = bytearray(rng.randrange(256) for _ in range(RL))
    if L == 16 and d_rep == 12:
        R4b[12:20] = R4b[0:8]
    C = bytearray(rng.randrange(256) for _ in range(L))
    C[1:L] = R4b[0:L - 1]
    C[0] = R4b[11] if (L == 16 and d_rep == 12) else rng.randrange(256)
    R4 = bytearray(R4b)
    if d_rep == 12:
        for j in range(11, RL):
            R4[j] = C[j - 11]
    # cur plant (source + take)
    buf[p - D_CUR:p - D_CUR + L] = C
    buf[p:p + L] = C
    # rep take [p+1, p+1+RL)
    buf[p + 1:p + 1 + RL] = R4
    assert bytes(buf[p:p + L]) == bytes(C), "cur intact"
    assert bytes(buf[p + 1:p + 1 + RL]) == bytes(R4), "rep-take intact"
    # cur forward cap (after rep overwrite): take-side buf[p+L]=R4[L-1]
    # vs cur-source buf[p-D_CUR+L] (carrier): usually differ; verify.
    # rep cap + rep source
    G = rng.randrange(256)
    buf[p + 1 + RL] = G
    rs = p + 1 - d_rep
    R4S = bytearray(R4)
    if control:
        R4S[0] = (R4[0] + 1) % 256
        R4S[1] = (R4[1] + 1) % 256
    buf[rs:rs + RL] = R4S
    if buf[p + 1 + RL] == buf[rs + RL]:
        buf[p + 1 + RL] = (buf[rs + RL] + 1) % 256
    # o2 older writer (len RL @ H2=R4[0:8]); skipped position differs
    if d_rep == 1500:
        o2 = rs + RL + 64
        assert o2 + RL + 1 < p
        buf[o2:o2 + RL] = R4
        buf[o2 + RL] = (G + 1) % 256
        older = o2
    else:
        o2 = p - 500
        buf[o2:o2 + RL] = R4
        buf[o2 + RL] = (G + 1) % 256
        older = p - 11 if not control else o2  # rep-source buries o2 in rep-arm
    # q downstream
    q = p + 1 + RL + 4
    for j in range(p + 1 + RL + 1, q + 12):
        buf[j] = rng.randrange(256)
    buf[q:q + 10] = R4[0:10]
    buf[q + 10] = (R4[10] + 1) % 256
    # primer [pp, pp+32) @ d_rep, gap take-free
    pp = p - 48
    if d_rep == 1500:
        PC = bytes(rng.randrange(256) for _ in range(32))
        buf[pp - d_rep:pp - d_rep + 32] = PC
        buf[pp:pp + 32] = PC
        buf[pp - 1] = (buf[pp - d_rep - 1] + 5) % 256
    else:
        R = bytes(rng.randrange(256) for _ in range(12))
        pat = (R * 3)[:32]
        buf[pp - 12:pp + 20] = pat
        buf[pp:pp + 32] = pat
        if buf[pp - 1] == buf[pp - 13]:
            buf[pp - 13] = (buf[pp - 1] + 1) % 256
    for j in range(pp + 32, p):
        if j < p - 11 or d_rep != 12:  # keep d_rep=12 rep-source bytes
            buf[j] = rng.randrange(256)
    # re-assert rep-source head for d_rep=12 (gap fill may overlap rs..p)
    if d_rep == 12:
        buf[rs:rs + 11] = R4S[0:11]
    return bytes(buf), p, q, older


def one_cell(L, d_rep, control, n):
    want_rep = not control
    for k in range(K):
        P = P0 + (n * 5039 + k * 37 + L * 131 + d_rep + (31 if control else 0)) % 60000
        data, p, q, older = build(P, L, d_rep, control)
        po = run([PORT_CLI, "enc", "e09"], data)
        oo = run([ORACLE, "enc", "e09"], data)
        if po.returncode != 0 or oo.returncode != 0:
            continue
        ptk, otk = takes_of(po.stdout), takes_of(oo.stdout)
        ok = True
        for tk_ in (ptk, otk):
            w = take_at(tk_, p + 1)
            if w[0] in ("COVERED", "LIT") or w[0] != L + 4:
                ok = False
            elif want_rep and (w[1] != d_rep or w[2] > 3):
                ok = False
            elif (not want_rep) and w[2] < 4:
                ok = False
            if take_at(tk_, p)[0] != "LIT":
                ok = False
            pr = take_at(tk_, p - 48)
            if pr[0] in ("COVERED", "LIT") or pr[0] != 32 or pr[1] != d_rep:
                ok = False
            if any(p - 16 <= t[0] < p for t in tk_):
                ok = False
        if not ok:
            continue
        out = {}
        for tag, tk_ in (("p", ptk), ("o", otk)):
            r = take_at(tk_, q)
            if r[0] in ("COVERED", "LIT"):
                out[tag] = ("VOIDQ", r)
            elif r[1] == q - (p + 1):
                out[tag] = ("HIT-PLUS1", r)
            elif r[1] == q - older:
                out[tag] = ("HOLD-OLDER", r)
            else:
                out[tag] = ("VOID-DIST", r)
        if out["p"][0].startswith("VOID") or out["o"][0].startswith("VOID"):
            continue
        return {"P": P, "p": out["p"], "o": out["o"], "k": k}
    return None


def main():
    L = []
    tot = void = agree = 0
    # d_rep=12 DROPPED: structurally blocked (rep-source take covers p;
    # traced 2026-10-01). Near-rep (TC-keep) covered by TC counts.
    for L_ in (8, 16):
        for d_rep in (1500,):
            for control in (False, True):
                for n in range(N):
                    r = one_cell(L_, d_rep, control, n)
                    tag = (f"L={L_} d={d_rep} "
                           f"{'CTRL' if control else 'REP'}#{n}")
                    if r is None:
                        void += 1
                        L.append(f"{tag}: VOID(K exhausted)")
                        continue
                    tot += 1
                    ag = "AGREE" if r["p"][0] == r["o"][0] else "SPLIT"
                    agree += r["p"][0] == r["o"][0]
                    L.append(f"{tag}@P={r['P']}(k={r['k']}): "
                             f"port {r['p'][0]}{r['p'][1]} | "
                             f"orac {r['o'][0]}{r['o'][1]} {ag}")
    L.append(f"SUMMARY: cells={tot} void={void} agree={agree}")
    open(os.path.join(HERE, "a2.sum"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    sys.exit(main())
