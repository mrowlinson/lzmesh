#!/usr/bin/env python3
"""p23-mirror trap bed: lazy-cutoff deferral grid (port duel rows vs oracle takes).

Trap: at pos p, current best match len L_now (via q2 plant); at p+1 a strictly
longer match Tlen-1 (via q1 plant). Measures per side HOLD (take at p) / FLIP
(defer to p+1) as a function of measured (clen, +1best). Load-robust (bytes only).

Tools: q2probe (port duel rows, white-box copy), port_cli, oracle_probe (black
box), p23probe LZMESH_DUMP (decode either blob to take stream).
"""
import os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
Q2 = os.path.join(HERE, "q2probe")
PRB = os.path.join(HERE, "p23probe")
ORC = os.path.join(HERE, "oracle_probe")

N = 6000
Q1 = 3400  # AFTER q2: single-slot holds q1+1 (most recent store wins)
Q2POS = 3000
P = 3600
CARRIER = None


def carrier():
    global CARRIER
    if CARRIER is None:
        CARRIER = open(os.path.join(WT, "port", "bench", "corpus",
                                    "text-256k.bin"), "rb").read()
    return CARRIER


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def trap(L_now, delta, seed):
    # Plant into text-256k carrier (keeps C-block parse path; pure-random
    # fill goes raw with 0 takes). Absolute trap pos P=3600.
    Tlen = L_now + delta
    base = carrier()
    n = len(base)
    assert P + 1 + Tlen + 8 <= n
    rngT = random.Random(1000000 + seed * 977 + L_now * 131 + delta)
    T = bytes(rngT.getrandbits(8) for _ in range(Tlen))
    banned = {T[0], T[1] if Tlen > 1 else 0, base[Q1 - 1], base[Q2POS - 1],
              base[P - 1]}
    c0 = next(c for c in range(256) if c not in banned)
    STOP = (T[L_now] + 1) & 0xFF if L_now < Tlen else (base[Q2POS + 1 + L_now] + 1) & 0xFF
    buf = bytearray(base)
    buf[Q1:Q1 + Tlen] = T
    buf[Q2POS] = c0
    buf[Q2POS + 1:Q2POS + 1 + L_now] = T[:L_now]
    buf[Q2POS + 1 + L_now] = STOP
    buf[P] = c0
    buf[P + 1:P + 1 + Tlen] = T
    return bytes(buf), Tlen, n


def decode_takes(blob, declen, tag):
    df = os.path.join(HERE, f"dump-{tag}.tmp")
    if os.path.exists(df):
        os.remove(df)
    c = run([PRB, "dec", "e09"], blob,
            env={"LZMESH_DUMP": df, "DECODE_SIZE": str(declen)})
    assert c.returncode == 0, f"dec {tag} rc={c.returncode}"
    starts = {}  # abs_start -> take len
    cover = []   # (start, end)
    for line in open(df):
        if not line.startswith("M "):
            continue
        t = line.split()
        a = int(t[1]) + int(t[2])
        take = int(t[4])
        starts[a] = take
        cover.append((a, a + take))
    os.remove(df)
    return c.stdout, starts, cover


def classify(starts, cover, p):
    if p in starts:
        return f"HOLD len={starts[p]}"
    cov = [s for s, e in cover if s < p < e]
    if cov:
        return f"COVERED-BY-{cov[0]}"
    if p + 1 in starts:
        return f"FLIP len={starts[p + 1]}"
    return "LIT?"


def duel_at(pre, p):
    try:
        f = open(f"{pre}.duel.tsv")
    except FileNotFoundError:
        return "NOROWS"
    with f:
        hdr = f.readline().split()
        for line in f:
            r = dict(zip(hdr, line.split()))
            if int(r["pos"]) == p:
                return r
    return None


def onetrap(L_now, delta, seed):
    d, Tlen, declen = trap(L_now, delta, seed)
    return d, Tlen, declen


def main():
    Lgrid = [3, 4, 5, 6, 8, 12, 16, 24, 32, 33, 34, 35, 36, 37, 38, 39,
             40, 41, 42, 44, 46, 48]
    Dgrid = [2, 8, 32]
    K = 3  # valid traps per cell (seed retry)
    SMAX = 12
    only = sys.argv[1:]  # optional L_now filter
    if only:
        Lgrid = [int(x) for x in only]
    out = open(os.path.join(HERE, "trap.tsv"), "a")
    n_id = 0
    n = 0
    n_valid = 0
    dbg_noduel = 0
    for L_now in Lgrid:
        for delta in Dgrid:
            got = 0
            seed = 0
            while got < K and seed < SMAX:
                seed += 1
                n += 1
                d, Tlen, declen = onetrap(L_now, delta, seed)
                pre = os.path.join(HERE, "trapq.tmp")
                for f in [f"{pre}.duel.tsv", f"{pre}.sum", f"{pre}.takes.tsv"]:
                    if os.path.exists(f):
                        os.remove(f)
                q = run([Q2, "enc", "e09"], d, env={"LZMESH_Q2": pre})
                assert q.returncode == 0
                a = run([CLI, "enc", "e09"], d)
                assert a.returncode == 0 and a.stdout == q.stdout, "q2probe bytes"
                o = run([ORC, "enc", "e09"], d)
                assert o.returncode == 0
                pout, pstarts, pcover = decode_takes(a.stdout, declen, "p")
                assert pout == d, "port roundtrip"
                oout, ostarts, ocover = decode_takes(o.stdout, declen, "o")
                assert oout == d, "oracle roundtrip"
                row = duel_at(pre, P)
                pc = classify(pstarts, pcover, P)
                oc = classify(ostarts, ocover, P)
                ident = "IDENT" if a.stdout == o.stdout else f"DIV {len(a.stdout)}/{len(o.stdout)}"
                if a.stdout == o.stdout:
                    n_id += 1
                if isinstance(row, dict):
                    duel = (f"clen={row['clen']} cdist={row['cdist']} "
                            f"r0h={row['r0h']} r0l={row['r0l']} hh={row['hh']} "
                            f"hl={row['hl']} hd={row['hd']} n2e={row['n2e']} "
                            f"n2l={row['n2l']} win={row['win']} "
                            f"winlen={row['winlen']}")
                    valid = (int(row["clen"]) == L_now + 1
                             and int(row["cdist"]) == P - Q2POS
                             and int(row["hl"]) >= Tlen)
                elif row == "NOROWS":
                    duel = "NOROWS"
                    valid = False
                else:
                    duel = "NODUEL"
                    # cutoff-class NODUEL: take at p without duel = VALID datum
                    valid = pc.startswith("HOLD")
                    if dbg_noduel < 2 and not valid:
                        dbg_noduel += 1
                        try:
                            z = [l.split() for l in
                                 open(f"{pre}.duel.tsv").readlines()[1:]
                                 if abs(int(l.split()[0]) - P) <= 8]
                            print(f"  near-rows: {z}", flush=True)
                        except FileNotFoundError:
                            pass
                if valid:
                    got += 1
                    n_valid += 1
                line = (f"L={L_now} d={delta} s={seed} Tlen={Tlen} {ident} "
                        f"{'VALID' if valid else 'VOID'} port:{pc} orc:{oc} "
                        f"{duel}")
                print(line, flush=True)
                out.write(line + "\n")
                out.flush()
            if got < K:
                print(f"SHORT cell L={L_now} d={delta}: {got}/{K}",
                      flush=True)
    out.close()
    print(f"DONE n={n} valid={n_valid} ident={n_id}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
