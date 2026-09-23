#!/usr/bin/env python3
"""GAP07B1 bisection: tail-tuning to 16383/16384/16385 + overshoot hunt + level triple."""
import ctypes, struct, sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run import gen_per_n, gen_gap, gen_litrun, encode, decode, parse_stream, LIBPATH, lib

OUTDIR = os.path.dirname(os.path.abspath(__file__))

def one(src, algo):
    enc, en = encode(src, algo)
    if en == 0:
        return en, [], "enc0", 0, 0
    blocks, perr = parse_stream(enc)
    decb, decret = decode(enc, len(src), algo)
    mok = 1 if (decret == len(src) and decb == src) else 0
    return en, blocks, perr, decret, mok

def comp_blocks(blocks):
    return [b for b in blocks if b["tag"] == 1]

def summarize(src, algo):
    en, blocks, perr, decret, mok = one(src, algo)
    comp = comp_blocks(blocks)
    maxt = max([b["tok"] for b in comp], default=0)
    maxl = max([b["lenc"] for b in comp], default=0)
    return dict(en=en, n=len(blocks), nc=len(comp), maxt=maxt, maxl=maxl,
                perr=perr, mok=mok, decret=decret, blocks=comp)

logf = open(os.path.join(OUTDIR, "bisect.log"), "w")
jsf = open(os.path.join(OUTDIR, "bisect.jsonl"), "w")
def log(s):
    logf.write(s + "\n"); logf.flush(); print(s, flush=True)

# B-01: GAP L9 G1 D16 E05 tail tuning. Base R=50000 tail tok=654. Need bigger tail -> bigger R.
# Each R adds 10 bytes (L9+G1), ~1 tok. Tail 654 + delta. To reach 16383 need +15729 toks -> +15729 R approx.
# But adding R may create new full cap blocks + new tail. Sweep R coarse then fine.
log("# B-01 GAP L9 G1 D16 E05 R sweep (tok tail tuning)")
for R in [50000, 55000, 60000, 65000, 66000, 66500, 67000, 68000, 70000, 80000, 82000, 83000, 83500, 84000]:
    src = gen_gap(9, 1, 16, R, 33)
    r = summarize(src, 0xE05)
    tails = [(b["idx"], b["ds"], b["tok"], b["lenc"]) for b in r["blocks"][-3:]]
    log(f"B-01 R={R} src={len(src)} enc={r['en']} nblk={r['n']} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']} tails={tails}")
    jsf.write(json.dumps(dict(cell="B-01", R=R, **{k: r[k] for k in ("en","n","nc","maxt","maxl","perr","mok")}, tails=tails)) + "\n")
logf.flush()

# B-02: fine around first R that yields tail near 16383 (decided after B-01; run wide fine net here)
# Predict boundary near R~66000-84000. Fine sweep step 100 then step 1 around best.
log("# B-02 fine net (deferred targets; sweep R 65500..67500 step 250)")
for R in range(65500, 67751, 250):
    src = gen_gap(9, 1, 16, R, 33)
    r = summarize(src, 0xE05)
    last = r["blocks"][-1] if r["blocks"] else None
    lt = last["tok"] if last else -1
    ll = last["lenc"] if last else -1
    log(f"B-02 R={R} maxt={r['maxt']} maxl={r['maxl']} last_tok={lt} last_len={ll} mok={r['mok']}")
logf.flush()

# B-03: PER_N P8 N16 E05 T sweep for tail near cap. Base 1M tail 15912 (blk4). Tune T.
log("# B-03 PER_N P8 N16 B1 E05 T sweep")
for T in [1048576, 1060000, 1070000, 1080000, 1090000, 1100000, 1150000, 1200000, 1300000, 1400000]:
    src = gen_per_n(8, 16, 1, T, 1)
    r = summarize(src, 0xE05)
    tails = [(b["idx"], b["ds"], b["tok"], b["lenc"]) for b in r["blocks"][-2:]]
    log(f"B-03 T={T} enc={r['en']} nblk={r['n']} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']} tails={tails}")
    jsf.write(json.dumps(dict(cell="B-03", T=T, **{k: r[k] for k in ("en","n","nc","maxt","maxl","perr","mok")}, tails=tails)) + "\n")
logf.flush()

# B-05: len tail tuning. GAP L10 G3 D32 E05 base R=30000 tail len=10641. Sweep R up.
log("# B-05 GAP L10 G3 D32 E05 R sweep (len tail tuning)")
for R in [30000, 32000, 34000, 35000, 36000, 37000, 38000, 40000, 42000, 45000]:
    src = gen_gap(10, 3, 32, R, 37)
    r = summarize(src, 0xE05)
    tails = [(b["idx"], b["tok"], b["lenc"], b["litc"]) for b in r["blocks"][-2:]]
    log(f"B-05 R={R} src={len(src)} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']} tails={tails}")
    jsf.write(json.dumps(dict(cell="B-05", R=R, **{k: r[k] for k in ("en","n","nc","maxt","maxl","perr","mok")}, tails=tails)) + "\n")
logf.flush()

# B-05b: LITRUN R4 M12 E05 REPS sweep. Base 80000 tail len=15968. Tune.
log("# B-05b LITRUN R4 M12 E05 REPS sweep")
for REPS in [80000, 81000, 82000, 83000, 84000, 85000, 86000, 90000, 95000, 100000]:
    src = gen_litrun(4, 12, REPS, 4096, 45)
    r = summarize(src, 0xE05)
    tails = [(b["idx"], b["tok"], b["lenc"]) for b in r["blocks"][-2:]]
    log(f"B-05b REPS={REPS} src={len(src)} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']} tails={tails}")
    jsf.write(json.dumps(dict(cell="B-05b", REPS=REPS, **{k: r[k] for k in ("en","n","nc","maxt","maxl","perr","mok")}, tails=tails)) + "\n")
logf.flush()

# B-OVERSHOOT-HUNT tok: many seeds/phases on cap carriers, count tok>=16383, tok>16384?
log("# B-OH-TOK overshoot hunt: PER_N seeds + GAP seeds, E05/E01/E09")
tok_ge = []
tok_over = []
for seed in range(1, 21):
    for algo, aname in [(0xE05, "E05"), (0xE01, "E01")]:
        src = gen_per_n(8, 16, 1, 1048576, seed)
        r = summarize(src, algo)
        for b in r["blocks"]:
            if b["tok"] >= 16383:
                tok_ge.append((seed, aname, b["idx"], b["tok"], b["lenc"], b["ds"]))
            if b["tok"] > 16384:
                tok_over.append((seed, aname, b["idx"], b["tok"]))
        log(f"OH-TOK PER_N seed={seed} {aname} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']}")
for seed in range(31, 41):
    for algo, aname in [(0xE05, "E05"), (0xE09, "E09")]:
        src = gen_gap(12, 1, 8, 120000, seed)
        r = summarize(src, algo)
        for b in r["blocks"]:
            if b["tok"] >= 16383:
                tok_ge.append((f"G{seed}", aname, b["idx"], b["tok"], b["lenc"], b["ds"]))
            if b["tok"] > 16384:
                tok_over.append((f"G{seed}", aname, b["idx"], b["tok"]))
        log(f"OH-TOK GAP seed={seed} {aname} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']}")
log(f"OH-TOK summary: n_ge16383={len(tok_ge)} n_over16384={len(tok_over)}")
for t in tok_ge[:40]:
    log(f"  GE: {t}")
for t in tok_over:
    log(f"  OVER: {t}")
jsf.write(json.dumps(dict(cell="OH-TOK", n_ge=len(tok_ge), n_over=len(tok_over), ge=tok_ge[:100], over=tok_over)) + "\n")
logf.flush()

# B-OH-LEN: len overshoot hunt
log("# B-OH-LEN overshoot hunt")
len_ge = []
len_over1 = []  # >16385
len_eq = {}
for seed in range(37, 47):
    for algo, aname in [(0xE05, "E05"), (0xE01, "E01")]:
        src = gen_gap(10, 3, 32, 30000, seed)
        r = summarize(src, algo)
        for b in r["blocks"]:
            if b["lenc"] >= 16383:
                len_ge.append((f"G{seed}", aname, b["idx"], b["tok"], b["lenc"]))
                len_eq[b["lenc"]] = len_eq.get(b["lenc"], 0) + 1
            if b["lenc"] > 16385:
                len_over1.append((f"G{seed}", aname, b["idx"], b["lenc"]))
        log(f"OH-LEN GAP seed={seed} {aname} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']}")
for seed in range(45, 55):
    src = gen_litrun(4, 12, 80000, 4096, seed)
    r = summarize(src, 0xE05)
    for b in r["blocks"]:
        if b["lenc"] >= 16383:
            len_ge.append((f"L{seed}", "E05", b["idx"], b["tok"], b["lenc"]))
            len_eq[b["lenc"]] = len_eq.get(b["lenc"], 0) + 1
        if b["lenc"] > 16385:
            len_over1.append((f"L{seed}", "E05", b["idx"], b["lenc"]))
    log(f"OH-LEN LITRUN seed={seed} maxt={r['maxt']} maxl={r['maxl']} mok={r['mok']}")
log(f"OH-LEN summary: n_ge16383={len(len_ge)} n_over16385={len(len_over1)} hist={sorted(len_eq.items())}")
for t in len_ge[:60]:
    log(f"  GE: {t}")
for t in len_over1:
    log(f"  OVER1: {t}")
jsf.write(json.dumps(dict(cell="OH-LEN", n_ge=len(len_ge), n_over1=len(len_over1), hist=len_eq)) + "\n")
logf.flush()

# B-08 level triple at boundary inputs
log("# B-08 level triples")
triples = [
    ("PER_N-1M", gen_per_n(8, 16, 1, 1048576, 1)),
    ("GAP-L9", gen_gap(9, 1, 16, 50000, 33)),
    ("GAP-L10G3", gen_gap(10, 3, 32, 30000, 37)),
    ("LITRUN", gen_litrun(4, 12, 80000, 4096, 45)),
]
for name, src in triples:
    row = []
    for algo in (0xE00, 0xE01, 0xE05, 0xE09):
        r = summarize(src, algo)
        row.append(f"{algo:#x}:enc={r['en']},n={r['n']},maxt={r['maxt']},maxl={r['maxl']},mok={r['mok']}")
    log(f"B-08 {name} src={len(src)} " + " | ".join(row))
    jsf.write(json.dumps(dict(cell="B-08", name=name, row=row)) + "\n")
logf.close(); jsf.close()
log("done")
