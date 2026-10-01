#!/usr/bin/env python3
"""p22-memo margin bed: skip-signal shaping for lazy-duel prefilter (counts-only).

Signals must be computable BEFORE challenger eval: sc, clen, cdist (logged).
Skip rule predicts cur-win; error = skipped row with win!=0 (would flip takes).
0 errors on a row set => takes-ident (no decision diverges => same takes).

Arms: text-256k + mixed-128k + zeros-64k + rand-256k + ramp-94/95 + period.
"""
import os, random, statistics, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "q2probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus")
RATIO = os.path.join(WT, "tmp", "p20ratio")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def period_body(p, n=262144):
    unit = bytes(i & 0xFF for i in range(p))
    return (unit * ((n // p) + 1))[:n]


def u3(len_, dist, extra):
    return 4 * len_ - (dist.bit_length() + 5) - 4 * extra


def load_duel(pre):
    rows = []
    with open(f"{pre}.duel.tsv") as f:
        hdr = f.readline().split()
        for line in f:
            rows.append(dict(zip(hdr, [int(x) for x in line.split()])))
    return rows


def curve(rows, key, ts, err_win=None):
    """skip = key(row) >= T. err_win None => any win!=0; else win==err_win."""
    n = len(rows)
    out = []
    for t in ts:
        sk = [r for r in rows if r[key] >= t]
        if err_win is None:
            er = [r for r in sk if r["win"] != 0]
        else:
            er = [r for r in sk if r["win"] == err_win]
        out.append((t, len(sk), er))
    return n, out


def main():
    text = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
    mixed = open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read()
    zeros64 = open(os.path.join(CORPUS, "zeros-64k.bin"), "rb").read()
    rand256 = random.Random(1).randbytes(262144)
    ramp94 = open(os.path.join(RATIO, "ramp-94.bin"), "rb").read()
    ramp95 = open(os.path.join(RATIO, "ramp-95.bin"), "rb").read()
    assert len(text) == 262144

    # ---- identity gate ----
    for nm, d in [("text", text), ("p64", period_body(64)),
                  ("p128", period_body(128)), ("zeros1k", bytes(1000))]:
        a = run([CLI, "enc", "e09"], d)
        b = run([PROBE, "enc", "e09"], d)
        assert a.returncode == 0 and b.returncode == 0, nm
        assert a.stdout == b.stdout, f"ENC DIVERGE {nm}"
        c = run([PROBE, "dec", "e09"], a.stdout)
        assert c.returncode == 0 and c.stdout == d, f"DEC FAIL {nm}"
    print("IDENTITY q2probe==port_cli enc+dec 4/4 OK", flush=True)

    arms = [("text", text), ("mixed", mixed), ("zeros64", zeros64),
            ("rand256", rand256), ("ramp94", ramp94), ("ramp95", ramp95),
            ("p64", period_body(64)), ("p65", period_body(65))]
    fmg = open(os.path.join(HERE, "mg-curves.tsv"), "w")
    fmg.write("arm\tsignal\tT\tn\t skipped\terrs\terrleg1\terrleg2\terrleg3\n")
    for nm, d in arms:
        pre = os.path.join(HERE, f"mg-{nm}")
        for f in [f"{pre}.sum", f"{pre}.duel.tsv", f"{pre}.takes.tsv"]:
            if os.path.exists(f):
                os.remove(f)
        b = run([PROBE, "enc", "e09"], d, env={"LZMESH_Q2": pre})
        assert b.returncode == 0, nm
        if nm == "text":
            assert len(b.stdout) == 79169, f"text out {len(b.stdout)}"
        if not os.path.exists(f"{pre}.duel.tsv"):
            print(f"{nm}: out={len(b.stdout)} lazy1=0 (no duel rows)",
                  flush=True)
            continue
        rows = load_duel(pre)
        n = len(rows)
        cw = sum(1 for r in rows if r["win"] == 0)
        w1 = sum(1 for r in rows if r["win"] == 1)
        w2 = sum(1 for r in rows if r["win"] == 2)
        w3 = sum(1 for r in rows if r["win"] == 3)
        print(f"{nm}: out={len(b.stdout)} lazy1={n} cur={cw} "
              f"({cw / n:.4f}) r0={w1} h={w2} n2={w3}", flush=True)
        if n == 0:
            continue
        # sc distribution shape
        scs = sorted(r["sc"] for r in rows)
        cls = sorted(r["clen"] for r in rows)
        q = lambda v, p: v[min(len(v) - 1, int(len(v) * p))]
        print(f"  sc min={scs[0]} p10={q(scs,.1)} p50={q(scs,.5)} "
              f"p90={q(scs,.9)} max={scs[-1]}", flush=True)
        print(f"  clen min={cls[0]} p10={q(cls,.1)} p50={q(cls,.5)} "
              f"p90={q(cls,.9)} max={cls[-1]}", flush=True)
        # challenger-win rows: how high do their sc/clen reach? (overlap zone)
        for leg, tag in [(1, "r0w"), (2, "hw"), (3, "n2w")]:
            w = [r for r in rows if r["win"] == leg]
            if w:
                print(f"  {tag}: n={len(w)} scmax={max(r['sc'] for r in w)} "
                      f"clenmax={max(r['clen'] for r in w)} "
                      f"scmin={min(r['sc'] for r in w)}", flush=True)
        # skip curves: sc>=T and clen>=L, full-skip errors + h-only errors
        scmax = scs[-1]
        step = max(1, (scmax - scs[0]) // 40)
        ts = list(range(scs[0], scmax + 1, step)) or [scs[0]]
        for key, tlist in [("sc", ts),
                           ("clen", sorted(set(cls)))]:
            nn, cv = curve(rows, key, tlist)
            # print compact: 0-error max-skip point + a few anchors
            zero = [(t, s) for t, s, e in cv if not e]
            zmax = max(zero, key=lambda x: x[1]) if zero else None
            print(f"  {key}: n={nn} T0err-maxskip="
                  f"{zmax[1]}/{nn}={zmax[1]/nn:.4f}@T={zmax[0]}"
                  if zmax else f"  {key}: n={nn} NO 0-error T "
                  f"(min-err {min(len(e) for _,_,e in cv)})", flush=True)
            for t, s, e in cv:
                e1 = sum(1 for r in e if r["win"] == 1)
                e2 = sum(1 for r in e if r["win"] == 2)
                e3 = sum(1 for r in e if r["win"] == 3)
                fmg.write(f"{nm}\t{key}\t{t}\t{nn}\t{s}\t{len(e)}\t"
                          f"{e1}\t{e2}\t{e3}\n")
        # skip-h-only rule: keep rep legs, skip slot-eval; error = h-win only
        nn, cv = curve(rows, "sc", ts, err_win=2)
        zero = [(t, s) for t, s, e in cv if not e]
        zmax = max(zero, key=lambda x: x[1]) if zero else None
        print(f"  sc-honly: "
              f"{f'{zmax[1]}/{nn}={zmax[1]/nn:.4f}@T={zmax[0]}' if zmax else 'NO 0-error T'}",
              flush=True)
    fmg.close()
    print("WROTE mg-curves.tsv + mg-*.duel.tsv", flush=True)


if __name__ == "__main__":
    sys.exit(main())
