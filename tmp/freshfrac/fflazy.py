#!/usr/bin/env python3
"""fflazy.py — lazy interaction: short match at p vs longer at p+1.
Taken or deferred? Token bytes + verdict per cell. Local only."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FFENC = os.path.join(HERE, "ffenc")
sys.path.insert(0, HERE)
import ffparse as P

K = 400


def build_lazy(Ls, Ll, d1, d2):
    """Returns (data, p) or raises. d1!=d2 required."""
    assert d1 != d2, "need d1!=d2 for cap hygiene"
    assert 2 <= Ls < Ll <= 30
    assert 1 <= d1 <= 80 and 1 <= d2 <= 80
    p = K + 1 + max(d1, d2) + 5
    s1 = p - d1
    s2 = p + 1 - d2
    assert s1 >= K + 1 and s2 >= K + 1
    n = p + 1 + Ll + 1 + 10  # +mismatch +B*10
    a = bytearray(n)
    # run + sep
    for i in range(K):
        a[i] = 0x41
    a[K] = 0x00
    # filler distinct 0x80..
    for i in range(K + 1, p):
        a[i] = 0x80 + ((i - (K + 1)) % 96)
    # long pattern S2 (0x10..)
    S2 = bytes(0x10 + i for i in range(Ll))
    # plant source2 + match copy
    for i in range(Ll):
        a[s2 + i] = S2[i]
        a[p + 1 + i] = S2[i]
    # short: X + S2 overlap
    X = 0x70
    assert X not in S2
    a[p] = X
    a[s1] = X
    for i in range(1, Ls):
        a[s1 + i] = S2[i - 1]
    # caps + suffix
    a[p + 1 + Ll] = 0x01  # mismatch after long
    for i in range(10):
        a[p + 2 + Ll + i] = 0x42
    data = bytes(a)
    # verify longest matches at p and p+1 by brute force
    def lmatch(at, dd):
        if at - dd < 0:
            return 0
        L = 0
        while (at + L < len(data) and
               data[at + L] == data[at - dd + L]):
            L += 1
        return L
    # cap checks
    assert data[p + Ls] != data[s1 + Ls], \
        f"short cap fail Ls={Ls} {data[p+Ls]:02x}=={data[s1+Ls]:02x}"
    assert data[p + 1 + Ll] != data[s2 + Ll], "long cap fail"
    # longest at p should be Ls (at d1); at p+1 should be Ll (at d2)
    best_p = max((lmatch(p, dd), dd) for dd in range(1, min(p, 300) + 1))
    best_q = max((lmatch(p + 1, dd), dd)
                 for dd in range(1, min(p + 1, 300) + 1))
    return data, p, {"best_p": best_p, "best_q": best_q, "s1": s1, "s2": s2}


def enc_dec(sel, data, tag):
    inp = os.path.join(HERE, f"_z_{tag}.bin")
    lz = os.path.join(HERE, f"_z_{tag}.lz")
    dec = os.path.join(HERE, f"_z_{tag}.dec")
    open(inp, "wb").write(data)
    subprocess.run([FFENC, "auto", "enc", sel, inp, lz],
                   capture_output=True, text=True)
    enc = open(lz, "rb").read()
    subprocess.run([FFENC, "auto", "dec", sel, lz, dec, str(len(data))],
                   capture_output=True, text=True)
    dd = open(dec, "rb").read()
    return enc, (dd == data)


def analyze_cell(sel, Ls, Ll, d1, d2):
    data, p, chk = build_lazy(Ls, Ll, d1, d2)
    enc, rt = enc_dec(sel, data, f"L{Ls}_{Ll}_{d1}_{d2}_{sel}")
    out = {"sel": sel, "Ls": Ls, "Ll": Ll, "d1": d1, "d2": d2, "p": p,
           "n": len(data), "enc": len(enc), "rt": rt,
           "best_p": chk["best_p"], "best_q": chk["best_q"]}
    blocks, epos, err = P.walk(enc)
    out["walk"] = err
    out["tags"] = [b["tag"] for b in blocks]
    if err is None and len(blocks) == 1 and blocks[0]["tag"] == 1:
        pb = P.parse_comp(enc, blocks[0])
        out["pb"] = {k: pb[k] for k in
                     ("flags", "tokc", "lenc", "litc", "distc", "modes",
                      "ok", "err")}
        for nm in ("tok", "len", "dist"):
            v = pb["streams"].get(nm)
            out[nm] = None if v is None else bytes(v).hex(" ")
        rows, info = P.replay_tokens(pb, 0)
        out["rows"] = rows
        out["info"] = {k: info.get(k) for k in
                       ("ok", "err", "out_end", "expect_end")}
        # verdict
        verdict = "OPEN"
        det = ""
        if rows:
            hit_p = [r for r in rows if r["match_start"] == p]
            hit_q = [r for r in rows if r["match_start"] == p + 1]
            lit_p = [r for r in rows if r["lit_start"] <= p <
                     r["lit_start"] + r["lit_run"]]
            if hit_p and hit_p[0]["match_len"] == Ls:
                r0 = hit_p[0]
                verdict = "TAKEN-short"
                det = (f"tok{r0['i']}={r0['tok']:02x} new={r0['new']} "
                       f"ml={r0['match_len']}")
                if hit_q:
                    det += f" +also-q-tok{hit_q[0]['i']}"
            elif lit_p and hit_q and hit_q[0]["match_len"] == Ll:
                r0 = hit_q[0]
                verdict = "DEFERRED-long"
                det = (f"tok{r0['i']}={r0['tok']:02x} new={r0['new']} "
                       f"lr={r0['lit_run']} ml={r0['match_len']}")
            elif hit_p:
                r0 = hit_p[0]
                verdict = f"TAKEN-len{r0['match_len']}"
                det = f"tok{r0['i']}={r0['tok']:02x}"
            elif hit_q:
                r0 = hit_q[0]
                verdict = f"Q-len{r0['match_len']}"
                det = f"tok{r0['i']}={r0['tok']:02x}"
            else:
                verdict = "NEITHER"
        out["verdict"] = verdict
        out["detail"] = det
    else:
        out["verdict"] = "NOCOMP"
        out["detail"] = ""
    return out


CELLS = [
    (3, 20, 40, 60),
    (4, 20, 40, 60),
    (5, 20, 40, 60),
    (3, 10, 20, 50),
    (5, 12, 30, 35),
    (4, 20, 1, 60),   # rep short vs fresh long
    (6, 20, 40, 60),
    (3, 25, 50, 30),  # long nearer than short
]


def main():
    log = open(os.path.join(HERE, "lazy_raw.log"), "w")
    for sel in ("0xE05", "0xE09"):
        for (Ls, Ll, d1, d2) in CELLS:
            try:
                o = analyze_cell(sel, Ls, Ll, d1, d2)
            except AssertionError as e:
                print(f"BUILD-FAIL Ls={Ls} Ll={Ll} d1={d1} d2={d2}: {e}")
                log.write(f"BUILD-FAIL {Ls} {Ll} {d1} {d2}: {e}\n")
                continue
            line = (f"sel={sel} Ls={Ls} Ll={Ll} d1={d1} d2={d2} p={o['p']} "
                    f"n={o['n']} enc={o['enc']} rt={int(o['rt'])} "
                    f"best_p={o['best_p']} best_q={o['best_q']} "
                    f"verdict={o['verdict']} {o['detail']}")
            print(line, flush=True)
            log.write(line + "\n")
            if "pb" in o:
                log.write(f"  pb={o['pb']} toks={o['tok']} lens={o['len']} "
                          f"dists={o['dist']}\n")
                if o["rows"]:
                    for r in o["rows"]:
                        log.write(
                            f"    tok{r['i']}={r['tok']:02x} new={r['new']} "
                            f"rep={r['rep']} lr={r['lit_run']} "
                            f"ml={r['match_len']} lit@{r['lit_start']} "
                            f"mat@{r['match_start']}\n")
    log.close()


if __name__ == "__main__":
    main()
