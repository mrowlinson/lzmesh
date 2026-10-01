#!/usr/bin/env python3
"""p23-mirror dense-K inputs: tiled copies of random block B (len K) with
end-mutation => takes of len ~K-1 tile the input (dense duel/no-duel beds).
Also period-p inputs. Verifies: C-path, port==oracle bytes, take histogram.
"""
import os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PRB = os.path.join(HERE, "p23probe")
ORC = os.path.join(HERE, "oracle_probe")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def dense(K, n=262144, seed=77):
    rng = random.Random(seed + K)
    B = bytes(rng.getrandbits(8) for _ in range(K))
    out = bytearray()
    out += B  # first copy cold (literals)
    i = 0
    while len(out) + K <= n:
        i += 1
        # random per-copy mutation (cycling mut => 256-period => 1 giant take)
        mut = rng.getrandbits(8)
        while mut == B[-1]:
            mut = rng.getrandbits(8)
        out += B[:-1] + bytes([mut])
    out += bytes(rng.getrandbits(8) for _ in range(n - len(out)))
    return bytes(out)


def period(p, n=262144):
    unit = bytes(i & 0xFF for i in range(p))
    return (unit * ((n // p) + 1))[:n]


def dump(blob, declen, tag):
    df = os.path.join(HERE, f"dd-{tag}.tmp")
    if os.path.exists(df):
        os.remove(df)
    c = run([PRB, "dec", "e09"], blob,
            env={"LZMESH_DUMP": df, "DECODE_SIZE": str(declen)})
    assert c.returncode == 0, tag
    toks = []
    for line in open(df):
        if line.startswith("M "):
            t = line.split()
            toks.append((int(t[1]) + int(t[2]), int(t[3]), int(t[4])))
    os.remove(df)
    return c.stdout, toks


def main():
    Ks = [int(x) for x in sys.argv[1:]] or [20, 39, 40, 41, 42, 60]
    for K in Ks:
        d = dense(K)
        a = run([CLI, "enc", "e09"], d)
        o = run([ORC, "enc", "e09"], d)
        assert a.returncode == 0 and o.returncode == 0
        ident = a.stdout == o.stdout
        pout, pt = dump(a.stdout, len(d), "p")
        assert pout == d
        lens = sorted(t[2] for t in pt)
        import statistics
        med = statistics.median(lens) if lens else 0
        frac = sum(1 for x in lens if K - 3 <= x <= K + 1) / max(len(lens), 1)
        print(f"K={K} port={len(a.stdout)} orc={len(o.stdout)} "
              f"{'IDENT' if ident else 'DIV'} takes={len(pt)} "
              f"take_med={med} take_min={lens[0] if lens else 0} "
              f"take_max={lens[-1] if lens else 0} frac~K={frac:.3f}",
              flush=True)
        if not ident:
            _, ot = dump(o.stdout, len(d), "o")
            ol = sorted(t[2] for t in ot)
            print(f"  orc takes={len(ot)} med={statistics.median(ol) if ol else 0}",
                  flush=True)
    for p in [63, 64, 65, 66, 72, 80]:
        d = period(p)
        a = run([CLI, "enc", "e09"], d)
        o = run([ORC, "enc", "e09"], d)
        print(f"p={p} port={len(a.stdout)} orc={len(o.stdout)} "
              f"{'IDENT' if a.stdout == o.stdout else 'DIV'}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
