#!/usr/bin/env python3
"""p21-memo Q2 bed: duel outcomes + YF rates + take paths (text-256k e09)."""
import os, statistics, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "q2probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus", "text-256k.bin")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=e)
    return p


def period_body(p, n=262144):
    unit = bytes(i & 0xFF for i in range(p))
    return (unit * ((n // p) + 1))[:n]


def pct(v, q):
    if not v:
        return 0
    s = sorted(v)
    return s[min(len(s) - 1, int(len(s) * q))]


def bitlen(v):
    return v.bit_length()


def u3(len_, dist, extra):
    return 4 * len_ - (bitlen(dist) + 5) - 4 * extra


def main():
    text = open(CORPUS, "rb").read()
    assert len(text) == 262144

    for nm, d in [("text", text), ("p64", period_body(64)),
                  ("p128", period_body(128)), ("zeros1k", bytes(1000))]:
        a = run([CLI, "enc", "e09"], d)
        b = run([PROBE, "enc", "e09"], d)
        assert a.returncode == 0 and b.returncode == 0, nm
        assert a.stdout == b.stdout, f"ENC DIVERGE {nm}"
        c = run([PROBE, "dec", "e09"], a.stdout)
        assert c.returncode == 0 and c.stdout == d, f"DEC FAIL {nm}"
    print("IDENTITY q2probe==port_cli enc+dec 4/4 OK", flush=True)

    pre = os.path.join(HERE, "q2-text")
    for f in [f"{pre}.sum", f"{pre}.duel.tsv", f"{pre}.takes.tsv"]:
        if os.path.exists(f):
            os.remove(f)
    b = run([PROBE, "enc", "e09"], text, env={"LZMESH_Q2": pre})
    assert b.returncode == 0 and len(b.stdout) == 79169
    g = {}
    heq = {}
    for line in open(f"{pre}.sum"):
        c = line.split()
        if c[0].startswith("heq"):
            heq[c[0]] = dict(kv.split("=") for kv in c[1:])
        elif len(c) == 2:
            g[c[0]] = int(c[1])
    print("SUM " + " ".join(f"{k}={g[k]}" for k in
                            ["lazy1", "r0have", "r0win", "r0f", "r0m",
                             "r0s", "hhave", "hwin", "hsb", "hs",
                             "n2eval", "n2have", "n2win", "take_rep",
                             "take_new"]), flush=True)
    print("YF " + " ".join(f"{k}={g[k]}" for k in
                           ["yf_reach", "yf_range", "yf_i5v1", "yf_ycon1",
                            "yf_ywin1", "yf_decline"]), flush=True)
    for k in sorted(heq):
        print(f"{k} pass={heq[k]['pass']} fail={heq[k]['fail']}",
              flush=True)
    # cross-checks vs parse-lane census
    assert g["lazy1"] == 31948, f"lazy1 {g['lazy1']} != 31948"
    assert g["n2eval"] == 26589, f"n2eval {g['n2eval']} != 26589"
    assert g["take_rep"] + g["take_new"] == 32083, "ntok-1"
    print("XCHECK lazy1==31948 n2eval==26589 takes==32083 EXACT", flush=True)

    # ---- duel rows ----
    rows = []
    with open(f"{pre}.duel.tsv") as f:
        hdr = f.readline().split()
        for line in f:
            rows.append(dict(zip(hdr, [int(x) for x in line.split()])))
    assert len(rows) == g["lazy1"]
    cur_win = sum(1 for r in rows if r["win"] == 0)
    print(f"DUEL lazy1={len(rows)} cur-win={cur_win} "
          f"({cur_win / len(rows):.4f}) r0-win={g['r0win']} "
          f"h-win={g['hwin']} n2-win={g['n2win']}", flush=True)
    print(f"  r0 causes: force={g['r0f']} m4={g['r0m']} score={g['r0s']} ; "
          f"h causes: sb={g['hsb']} score={g['hs']}", flush=True)
    print(f"  presence: r0have={g['r0have']}/{g['lazy1']}="
          f"{g['r0have'] / g['lazy1']:.4f} hhave={g['hhave']}/"
          f"{g['lazy1']}={g['hhave'] / g['lazy1']:.4f} n2have="
          f"{g['n2have']}/{g['n2eval']}={g['n2have'] / g['n2eval']:.4f}",
          flush=True)

    # ---- take-length deltas + score margins per leg ----
    for leg, nm, xl in [(1, "r0", 1), (2, "h", 1), (3, "n2", 2)]:
        w = [r for r in rows if r["win"] == leg]
        dl = [r["winlen"] - r["clen"] for r in w]
        mg = []
        for r in w:
            chd = r["r0d"] if leg == 1 else (r["hd"] if leg == 2
                                             else r["n2d"])
            mg.append(u3(r["winlen"], chd, xl)
                      - u3(r["clen"], r["cdist"], 0))
        sc0 = sum(1 for r in w if r["sc"] == 0)
        win10 = sum(1 for r, m in zip(w, mg)
                    if r["sc"] != 0 and abs(m) <= 0.1 * abs(r["sc"]))
        print(f"LEG-{nm}: n={len(w)} dlen mean="
              f"{statistics.mean(dl) if dl else 0:.2f} "
              f"neg/0/pos={sum(1 for x in dl if x < 0)}/"
              f"{sum(1 for x in dl if x == 0)}/"
              f"{sum(1 for x in dl if x > 0)} "
              f"mgn p50={pct(sorted(mg), .5) if mg else 0} "
              f"p90={pct(sorted(mg), .9) if mg else 0} "
              f"|mgn| p50={pct(sorted(abs(m) for m in mg), .5) if mg else 0} "
              f"within10%={win10}/{len(w)}="
              f"{win10 / len(w) if w else 0:.4f} sc0={sc0}", flush=True)
    # challenger-present-but-lost margins (would-be margin if taken)
    for leg, nm, xl, hk, lk, dk in [(1, "r0lost", 1, "r0h", "r0l", "r0d"),
                                    (2, "hlost", 1, "hh", "hl", "hd")]:
        w = [r for r in rows if r[hk] and r["win"] == 0]
        mg = [u3(r[lk], r[dk], xl) - u3(r["clen"], r["cdist"], 0)
              for r in w]
        print(f"LEG-{nm}: n={len(w)} mgn p50="
              f"{pct(sorted(mg), .5) if mg else 0} p90="
              f"{pct(sorted(mg), .9) if mg else 0} "
              f"frac-positive={sum(1 for m in mg if m > 0) / len(mg) if mg else 0:.4f}",
              flush=True)

    # ---- takes ----
    takes = [l.split() for l in open(f"{pre}.takes.tsv")][1:]
    repl = [int(l[1]) for l in takes if l[0] == "1"]
    newl = [int(l[1]) for l in takes if l[0] == "0"]
    print(f"TAKES rep={len(repl)} ({len(repl) / len(takes):.4f}) "
          f"new={len(newl)}", flush=True)
    print(f"  rep-len mean={statistics.mean(repl):.2f} p50="
          f"{pct(repl, .5)} p90={pct(repl, .9)} max={max(repl)} "
          f"min={min(repl)}", flush=True)
    print(f"  new-len mean={statistics.mean(newl):.2f} p50="
          f"{pct(newl, .5)} p90={pct(newl, .9)} max={max(newl)}",
          flush=True)
    print("WROTE q2-text.sum/duel.tsv/takes.tsv", flush=True)


if __name__ == "__main__":
    sys.exit(main())
