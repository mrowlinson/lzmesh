#!/usr/bin/env python3
"""bench_ab.py R4 — black-box CLI throughput bench, port-vs-port A/B.
No source reads, no Apple linkage: drives frozen port_cli binaries via stdio.
Corpus gens are a line-faithful port of round3/perfmust.c gen_input (xorshift,
word salad, runs, mixed, edge) + sizes 1M/4M for CLI-overhead amortization.
Usage examples:
  bench_ab.py --bin bin/port_cli --tag r4 --sizes 65536 --ops enc --out enc_r4.tsv
TSV cols: tag size fam seed level op blobB rc med_ns min_ns reps
"""
import argparse, os, subprocess, sys, time

WORDS = ("time packet window forest river mountain cipher bridge lantern harbor copper signal "
"meadow stone cloud engine garden harvest island jungle kernel ladder magnet needle orchard pilot "
"quartz radar saddle temple umbra valley winter yellow zebra anchor boulder canyon drift ember "
"flint glacier hammer ivory juniper kettle lumen marble north onyx prairie quarry ridge summit "
"thunder union voyage willow xenon yonder zephyr amber basalt cinder dune elm fjord").split(" ")
FAMS = ["text", "random", "zeros", "runs", "mixed", "edge"]
LVLS = ["e00", "e01", "e05", "e09"]
MASK = (1 << 64) - 1

class Rng:
    def __init__(self, seed):
        self.x = (seed * 0x9E3779B97F4A7C15 + 0x12345) & MASK
    def next(self):
        x = self.x
        x ^= (x >> 12) & MASK; x &= MASK
        x ^= (x << 25) & MASK; x &= MASK
        x ^= (x >> 27) & MASK; x &= MASK
        self.x = x
        return (x * 0x2545F4914F6CDD1D) & MASK

def gen_text(rng, d, n):
    pos = 0
    while pos < n:
        w = WORDS[rng.next() % len(WORDS)].encode()
        if pos + len(w) + 2 > n: break
        d[pos:pos+len(w)] = w; pos += len(w)
        r = rng.next() % 16
        if r == 0: d[pos] = ord('.'); d[pos+1] = ord(' '); pos += 2
        elif r == 1: d[pos] = ord('\n'); pos += 1
        else: d[pos] = ord(' '); pos += 1
    while pos < n: d[pos] = ord('x'); pos += 1

def gen_input(n, fam, seed):
    rng = Rng(seed)
    d = bytearray(n)
    if fam == "text":
        gen_text(rng, d, n)
    elif fam == "random":
        for i in range(n): d[i] = (rng.next() >> 37) & 0xFF
    elif fam == "zeros":
        pass
    elif fam == "runs":
        pos = 0; v = (seed + 1) & 0xFF
        while pos < n:
            rl = 16 + rng.next() % 240
            if rl > n - pos: rl = n - pos
            d[pos:pos+rl] = bytes([v]) * rl
            pos += rl; v = (v * 31 + 17) & 0xFF
    elif fam == "mixed":
        pos = 0; chunk = 0
        while pos < n:
            ch = min(512, n - pos)
            if chunk % 2 == 0:
                end = pos + ch; p = pos
                while p < end:
                    w = WORDS[rng.next() % len(WORDS)].encode()
                    if p + len(w) + 1 > end: break
                    d[p:p+len(w)] = w; p += len(w)
                    d[p] = ord(' '); p += 1
                while p < end: d[p] = ord('y'); p += 1
            else:
                for j in range(ch): d[pos+j] = (rng.next() >> 37) & 0xFF
            pos += ch; chunk += 1
    elif fam == "edge":
        for i in range(n):
            d[i] = 0xAA if i % 2 == 0 else 0x55
            if i % 97 == 0: d[i] = (rng.next() >> 41) & 0xFF
    return bytes(d)

def run_cli(cli, args, data, env=None):
    e = dict(os.environ); e.pop("DECODE_SIZE", None)
    if env: e.update(env)
    t0 = time.perf_counter_ns()
    p = subprocess.run([cli] + args, input=data, capture_output=True, env=e)
    dt = time.perf_counter_ns() - t0
    return p.returncode, p.stdout, dt

def med(v):
    v = sorted(v); return v[len(v)//2]

def bench_cell(cli, data, level, op, blob, reps, warmup):
    args = ["enc", level] if op == "enc" else ["dec", level]
    payload = data if op == "enc" else blob
    env = {"DECODE_SIZE": str(len(data) + 1024)} if op == "dec" else None
    for _ in range(warmup):
        run_cli(cli, args, payload, env)
    ts = []; rc0 = None; out0 = None
    for _ in range(reps):
        rc, out, dt = run_cli(cli, args, payload, env)
        ts.append(dt)
        if rc0 is None: rc0, out0 = rc, out
    return rc0, out0, med(ts), min(ts)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--sizes", default="1024,16384,65536,262144")
    ap.add_argument("--fams", default=",".join(FAMS))
    ap.add_argument("--seeds", default="0,38,76")
    ap.add_argument("--levels", default=",".join(LVLS))
    ap.add_argument("--ops", default="enc,dec")
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--warmup", type=int, default=1)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    sizes = [int(x) for x in a.sizes.split(",")]
    fams = a.fams.split(","); seeds = [int(x) for x in a.seeds.split(",")]
    levels = a.levels.split(","); ops = a.ops.split(",")
    new = not os.path.exists(a.out)
    f = open(a.out, "a", buffering=1)
    if new:
        f.write("tag\tsize\tfam\tseed\tlevel\top\tblobB\trc\tmed_ns\tmin_ns\treps\n")
    n = 0
    for size in sizes:
        for fam in fams:
            for seed in seeds:
                data = gen_input(size, fam, seed)
                for level in levels:
                    blob = None
                    if "enc" in ops or "dec" in ops:
                        rc, blob, _, _ = bench_cell(a.bin, data, level, "enc", None, 1, 0)
                        if rc != 0:
                            blob = b""
                    if "enc" in ops:
                        rc, out, md, mn = bench_cell(a.bin, data, level, "enc", None, a.reps, a.warmup)
                        f.write(f"{a.tag}\t{size}\t{fam}\t{seed}\t{level}\tenc\t{len(out)}\t{rc}\t{md}\t{mn}\t{a.reps}\n")
                        n += 1
                    if "dec" in ops:
                        if blob:
                            rc, out, md, mn = bench_cell(a.bin, data, level, "dec", blob, a.reps, a.warmup)
                            ok = (rc == 0 and out == data)
                            f.write(f"{a.tag}\t{size}\t{fam}\t{seed}\t{level}\tdec\t{len(blob)}\t{rc if ok else 99}\t{md}\t{mn}\t{a.reps}\n")
                        else:
                            f.write(f"{a.tag}\t{size}\t{fam}\t{seed}\t{level}\tdec\t0\t98\t0\t0\t{a.reps}\n")
                        n += 1
    f.close()
    print(f"wrote {n} rows -> {a.out}")

if __name__ == "__main__":
    main()
