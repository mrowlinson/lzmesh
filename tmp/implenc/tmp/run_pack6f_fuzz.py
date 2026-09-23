#!/usr/bin/env python3
"""pack6f fuzz: C solver vs Python PM full-vector tie-fidelity (throwaway).
Builds run_pack6f_c (seed mode), re-solves each case in Python, compares
LENGTH VECTORS exactly. Exit 0 iff 400/400 match."""
import re, subprocess, sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
TMP = ROOT + "/tmp/implenc/tmp"

b = subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-O2", "-I", TMP + "/shim",
                    ROOT + "/tmp/implenc/lzmesh_enc.c", TMP + "/run_pack6f_c.c",
                    "-o", TMP + "/run_pack6f_c"],
                   capture_output=True, text=True)
assert b.returncode == 0, b.stderr
print("BUILD rc=0")

def w23(nsym, maxlen):
    return min(34 - (32 - nsym.bit_length()), maxlen)

def pm_lengths(freqs, L):
    n = len(freqs)
    base = sorted([(f, [s]) for f, s in freqs])
    prev = base
    for _ in range(1, L):
        pk = []
        for j in range(0, len(prev) - 1, 2):
            pk.append((prev[j][0] + prev[j+1][0], prev[j][1] + prev[j+1][1]))
        prev = sorted(pk + base)
    t = 2*n - 2
    assert len(prev) >= t
    lens = {s: 0 for _, s in freqs}
    for _, syms in prev[:t]:
        for s in syms:
            lens[s] += 1
    return lens

fails = 0
total = 0
for seed in (7, 99):
    r = subprocess.run([TMP + "/run_pack6f_c", str(seed)],
                       capture_output=True, text=True)
    assert r.returncode == 0
    for line in r.stdout.splitlines():
        m = re.match(r"FUZZ (\d+) N=(\d+) n=(\d+) ok=(\d+) kraft=(\d+) "
                     r"freq=([\d,]+) lens=([\d,]+)", line)
        assert m, line
        t, N, n, ok, kraft = int(m.group(1)), int(m.group(2)), int(m.group(3)), \
            int(m.group(4)), int(m.group(5))
        fq = list(map(int, m.group(6).split(",")))
        cl = list(map(int, m.group(7).split(",")))
        total += 1
        if ok != 1 or kraft != 1:
            print(f"seed={seed} t={t}: C DECLINED ok={ok} kraft={kraft} N={N} n={n}")
            fails += 1
            continue
        q = w23(N, 10)
        # replicate lengths() doubling (should not trigger: n<=2^q by design)
        pl = None
        qq = q
        while True:
            if n <= (1 << qq):
                pl = pm_lengths([(fq[i], i) for i in range(n)], qq)
                break
            qq = qq * 2 if qq * 2 < 10 else 10
            if qq >= 10 and n > (1 << 10):
                break
        py = [pl[i] for i in range(n)]
        if py != cl:
            print(f"seed={seed} t={t}: VEC-MISMATCH N={N} n={n} q={q}")
            print(f"  freq={fq}")
            print(f"  C  ={cl}")
            print(f"  py ={py}")
            fails += 1
print(f"fuzz: {total-fails}/{total} vectors exact-match")
sys.exit(1 if fails else 0)
