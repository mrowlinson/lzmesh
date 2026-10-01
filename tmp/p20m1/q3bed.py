#!/usr/bin/env python3
"""p20-memo1 Q3 beds: D-CENSUS (taken-match distances) + O-COUNT (finder ops).

Bed D-CENSUS: decode canonical port e09 bytes with instrumented decoder,
  dump per-token (dist,take,sel) -> distance/sb histogram.
Bed O-COUNT: encode period-p sweep with counted encoder -> which op cliffs.
Bed B-SIZE: output-size linearity check (fo vs p) + p>=256 degeneracy check.
"""
import collections, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p20probe")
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


def sb_of(d):
    # d=(8<<sb)+low3+8*suffix-7 -> sb = class: bounds 8,16,32,64,128,256,...
    b = 8
    sb = 0
    while d > b:
        b *= 2
        sb += 1
    return sb


def main():
    text = open(CORPUS, "rb").read()
    assert len(text) == 262144

    # ---- identity gate: probe == port_cli bytes ----
    for nm, d in [("text", text), ("p64", period_body(64)),
                  ("p128", period_body(128)), ("zeros1k", bytes(1000))]:
        a = run([CLI, "enc", "e09"], d)
        b = run([PROBE, "enc", "e09"], d)
        assert a.returncode == 0 and b.returncode == 0, nm
        assert a.stdout == b.stdout, f"ENC DIVERGE {nm}"
        c = run([PROBE, "dec", "e09"], a.stdout)
        assert c.returncode == 0 and c.stdout == d, f"DEC FAIL {nm}"
    print("IDENTITY probe==port_cli enc+dec 4/4 OK", flush=True)

    # ---- Bed B-SIZE: fo linearity + degeneracy ----
    print("== B-SIZE ==", flush=True)
    outs = {}
    for p in [8, 16, 32, 64, 80, 96, 112, 128, 192, 256, 512, 1024, 4096]:
        o = run([CLI, "enc", "e09"], period_body(p)).stdout
        outs[p] = o
        # 1C framing: out = fo+10 +1 END
        print(f"p={p} out={len(o)} fo={len(o) - 11} fo-p={len(o) - 11 - p}",
              flush=True)
    print(f"p256==p512 bytes: {outs[256] == outs[512]}  "
          f"p256==p4096: {outs[256] == outs[4096]}", flush=True)
    print(f"inputs p256==p512: {period_body(256) == period_body(512)}",
          flush=True)

    # ---- Bed D-CENSUS ----
    print("== D-CENSUS ==", flush=True)
    for nm, enc_in, sel in [("text-256k", text, "e09"),
                            ("period-p64", period_body(64), "e09"),
                            ("period-p128", period_body(128), "e09")]:
        blob = run([CLI, "enc", sel], enc_in).stdout
        df = os.path.join(HERE, f"dump-{nm}.tsv")
        c = run([PROBE, "dec", sel], blob, env={"LZMESH_DUMP": df})
        assert c.returncode == 0 and c.stdout == enc_in, f"dump-dec {nm}"
        toks = [l.split() for l in open(df)
                if l.startswith("M ")]
        ds = [int(t[3]) for t in toks]
        takes = [int(t[4]) for t in toks]
        sels = [int(t[5]) for t in toks]
        n = len(ds)
        ge128 = sum(1 for d in ds if d >= 128)
        bmatch = sum(takes)
        bge128 = sum(t for d, t in zip(ds, takes) if d >= 128)
        sbh = collections.Counter(sb_of(d) for d in ds)
        rep = sum(1 for s in sels if s <= 3)
        print(f"{nm}: blob={len(blob)} toks={n} rep={rep} "
              f"matchbytes={bmatch}/{len(enc_in)} "
              f"ge128_count={ge128}/{n}={ge128 / n:.4f} "
              f"ge128_bytes={bge128}/{bmatch}={bge128 / bmatch:.4f}", flush=True)
        print(f"  sb-hist(count)={dict(sorted(sbh.items()))}", flush=True)
        # byte-weighted sb hist
        sbw = collections.Counter()
        for d, t in zip(ds, takes):
            sbw[sb_of(d)] += t
        print(f"  sb-hist(bytes)={dict(sorted(sbw.items()))}", flush=True)
        # dist percentiles by count
        s = sorted(ds)
        print(f"  dist min/med/p90/max = "
              f"{s[0]}/{s[n // 2]}/{s[int(n * 0.9)]}/{s[-1]}", flush=True)

    # ---- Bed O-COUNT ----
    print("== O-COUNT ==", flush=True)
    keys = ["best", "rep", "rep_hit", "slot", "h1", "h2", "h3",
            "w9win", "w9steps", "ext_calls", "ext_bytes",
            "catchup", "store", "per12c", "per12b", "per18c", "per18b",
            "parse", "tab"]
    fh = open(os.path.join(HERE, "ocount.tsv"), "w")
    fh.write("input\t" + "\t".join(keys) + "\tout\n")
    for nm, d in [("text-256k", text)] + \
            [(f"period-p{p}", period_body(p))
             for p in [8, 16, 32, 63, 64, 65, 66, 72, 80, 96, 112,
                       128, 192, 256]]:
        cf = os.path.join(HERE, "count.tmp")
        if os.path.exists(cf):
            os.remove(cf)
        b = run([PROBE, "enc", "e09"], d, env={"LZMESH_COUNT": cf})
        assert b.returncode == 0, nm
        got = {}
        for line in open(cf):
            k, v = line.split()
            got[k] = v
        fh.write(nm + "\t" + "\t".join(got[k] for k in keys)
                 + f"\t{len(b.stdout)}\n")
        fh.flush()
        print(nm + " " + " ".join(f"{k}={got[k]}" for k in keys)
              + f" out={len(b.stdout)}", flush=True)
    fh.close()
    print("WROTE ocount.tsv", flush=True)


if __name__ == "__main__":
    sys.exit(main())
