#!/usr/bin/env python3
# sweep7.py -- corpus-wide L1 S4/K5/MX sweep for QUESTION-r6-mix1-1.
# usage: sweep7.py <store-census7> <nobitmap-census7> <nok5-census7> <outdir>
# vehicle: battery.corpus_for_seed 77 seeds x full tier, L1 enc each input.
# aggregates S7D counters; byte-proofs nobitmap/nok5 vs count (stock).
import subprocess, sys, os
sys.path.insert(0, "port/tests/battery")
from battery import corpus_for_seed

def run(cli, level, data):
    p = subprocess.run([cli, "s7", str(level), "/dev/stdin", "/dev/null"],
                       input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout, p.stderr

def enc_bytes(cli, level, data, outdir, tag):
    # census mains slurp real paths (fseek); use tmp files
    inp = outdir + "/in-%s.bin" % tag
    outp = outdir + "/out-%s.bin" % tag
    with open(inp, "wb") as f:
        f.write(data)
    p = subprocess.run([cli, "s7", str(level), inp, outp],
                       capture_output=True, timeout=120)
    with open(outp, "rb") as f:
        b = f.read()
    return p.returncode, b, p.stdout

def parse_s7(out):
    d = {}
    for line in out.decode(errors="replace").splitlines():
        if line.startswith("S7D "):
            for kv in line.split()[2:]:
                k, v = kv.split("=")
                d[k] = d.get(k, 0) + int(v)
    return d

def main():
    c_cli, nb_cli, nk_cli, ns_cli, outdir = sys.argv[1:6]
    os.makedirs(outdir, exist_ok=True)
    tot = {}
    n = 0
    nb_divs = []
    nk_divs = []
    ns_divs = []
    tsv = open(os.path.join(outdir, "sweep7.tsv"), "w")
    tsv.write("input_id\tinlen\toutlen\tnb\tank\tnk\tmxq\tlink\thide\tk5set\tk5try\tk5fire\td3s\tshort\tloss\tviswin\tg0\tg1\tg2\n")
    for seed in range(77):
        for (iid, data) in corpus_for_seed(seed, "full"):
            n += 1
            rc1, b1, o1 = enc_bytes(c_cli, 1, data, outdir, "c")
            rc2, b2, o2 = enc_bytes(nb_cli, 1, data, outdir, "nb")
            rc3, b3, o3 = enc_bytes(nk_cli, 1, data, outdir, "nk")
            rc4, b4, o4 = enc_bytes(ns_cli, 1, data, outdir, "ns")
            s = parse_s7(o1)
            for k, v in s.items():
                tot[k] = tot.get(k, 0) + v
            nb_same = (b1 == b2)
            nk_same = (b1 == b3)
            ns_same = (b1 == b4)
            if not nb_same and len(nb_divs) < 20:
                nb_divs.append((iid, len(data), len(b1), len(b2)))
            if not nk_same and len(nk_divs) < 20:
                nk_divs.append((iid, len(data), len(b1), len(b3)))
            if not ns_same and len(ns_divs) < 20:
                ns_divs.append((iid, len(data), len(b1), len(b4)))
            fire = s.get("k5defer", 0) + s.get("k5win", 0)
            tsv.write("%s\t%d\t%d\t%s\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n" % (
                iid, len(data), len(b1), "SAME" if nb_same else "DIV",
                0, "SAME" if nk_same else "DIV",
                s.get("mxq", 0), s.get("link", 0), s.get("hide", 0),
                s.get("k5set", 0), s.get("k5try", 0), fire,
                s.get("d3s", 0), s.get("short", 0), s.get("loss", 0),
                s.get("viswin", 0), s.get("g0", 0), s.get("g1", 0),
                s.get("g2", 0)))
            if n % 1000 == 0:
                print("sweep7: %d inputs, nb_divs=%d nk_divs=%d" % (n, len(nb_divs), len(nk_divs)), flush=True)
    tsv.close()
    with open(os.path.join(outdir, "sweep7.log"), "w") as f:
        f.write("inputs=%d\n" % n)
        f.write("totals: " + " ".join("%s=%d" % kv for kv in sorted(tot.items())) + "\n")
        f.write("nobitmap_DIVs=%d first=%s\n" % (len(nb_divs), nb_divs))
        f.write("nok5_DIVs=%d first=%s\n" % (len(nk_divs), nk_divs))
        f.write("noshortloss_DIVs=%d first=%s\n" % (len(ns_divs), ns_divs))
    print("inputs=%d" % n)
    print("totals: " + " ".join("%s=%d" % kv for kv in sorted(tot.items())))
    print("nobitmap_DIVs=%d first=%s" % (len(nb_divs), nb_divs))
    print("nok5_DIVs=%d first=%s" % (len(nk_divs), nk_divs))
    print("noshortloss_DIVs=%d first=%s" % (len(ns_divs), ns_divs))

if __name__ == "__main__":
    main()
