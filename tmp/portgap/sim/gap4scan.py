#!/usr/bin/env python3
# gap4scan: 5-way decoder scan over gap3loc mutant set (host-generated blobs).
# sides: host-oracle, port, sim26-batch, sim27-batch, tvos-batch.
# per-pair agree/diverge counts incl Apple-Apple variance. dec cap = olen+1024 ALL sides.
import json, os, random, subprocess, sys, threading, time, concurrent.futures
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gap4batch import BatchOracle, R26, R27, RTV, BIN_SIM, BIN_TVOS
ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = f"{ROOT}/tmp/portrepo/port_cli"
HOST = f"{ROOT}/tmp/portrepo/oracle_probe"
def gen_input(rng, size, pattern):
    if size == 0: return b""
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "random": return bytes(rng.randrange(256) for _ in range(size))
    if pattern == "textlike":
        w = ["the", "mesh", "block", "token", "stream", "Apple", "codec", "seed", "bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
def one_run(argv, op, sel, data, cap):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(cap)) if op == "dec" else None
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=60, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
fresh = []
for sel in (0xe00, 0xe01, 0xe05, 0xe09):
    for (size, pat, sd) in [(64, "period", 4242), (1000, "sparse", 4343), (4096, "textlike", 4444),
                            (1000, "run", 4545), (4096, "alphabet", 4646)]:
        raw = gen_input(random.Random(sd), size, pat)
        st, blob = one_run(HOST, "enc", sel, raw, 0)
        if st == "ok": fresh.append((sel, size, pat, raw, blob))
print(f"blobs={len(fresh)}", flush=True)
for (sel, size, pat, raw, blob) in fresh:
    print(f"  sel={hex(sel)} size={size} pat={pat} blen={len(blob)}")
targets = [(sel, size, pat, raw, blob) for (sel, size, pat, raw, blob) in fresh
           if (sel == 0xe01 and len(blob) == 2122) or (sel in (0xe05, 0xe09) and len(blob) == 90)]
print(f"targets={len(targets)}", flush=True)
muts = []
for (sel, size, pat, raw, blob) in targets:
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            muts.append((sel, size, pat, len(raw), bytes(mb), f"pos{pos}b{bit}"))
    n = len(blob)
    cuts = range(n) if n <= 300 else list(range(0, n, max(1, n // 150))) + [n - 2, n - 1]
    for c in cuts:
        muts.append((sel, size, pat, len(raw), blob[:c], f"trunc{c}"))
print(f"mutants={len(muts)}", flush=True)
tls = threading.local()
def clients():
    if not hasattr(tls, "c"):
        tls.c = {"s26": BatchOracle(R26, BIN_SIM), "s27": BatchOracle(R27, BIN_SIM),
                 "stv": BatchOracle(RTV, BIN_TVOS)}
    return tls.c
PAIRS = [("port", "host"), ("port", "s26"), ("port", "s27"), ("port", "stv"),
         ("host", "s26"), ("host", "s27"), ("host", "stv"), ("s26", "s27")]
def agree(a, b):
    if a[0] != b[0]: return False
    if a[0] == "ok": return a[1] == b[1]
    return True
def scan_one(m):
    sel, size, pat, olen, mb, tag = m
    cap = olen + 1024
    c = clients()
    r = {"host": one_run(HOST, "dec", sel, mb, cap),
         "port": one_run(PORT, "dec", sel, mb, cap),
         "s26": c["s26"].run("dec", sel, mb, cap),
         "s27": c["s27"].run("dec", sel, mb, cap),
         "stv": c["stv"].run("dec", sel, mb, cap)}
    divs = [f"{a}-{b}" for a, b in PAIRS if not agree(r[a], r[b])]
    return (divs, {k: (v[0], len(v[1])) for k, v in r.items()})
t0 = time.time()
counts = {f"{a}-{b}": 0 for a, b in PAIRS}
agree5 = 0
divlog = []
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    for i, (divs, det) in enumerate(ex.map(scan_one, muts)):
        if not divs:
            agree5 += 1
        else:
            for d in divs: counts[d] += 1
            sel, size, pat, olen, mb, tag = muts[i]
            divlog.append({"sel": hex(sel), "size": size, "pat": pat, "tag": tag,
                           "blen": len(mb), "divs": divs, "det": det})
        if (i + 1) % 4000 == 0:
            print(f"  ...{i + 1}/{len(muts)} agree5={agree5} divs={sum(counts.values())}", flush=True)
wall = round(time.time() - t0, 1)
out = {"mutants": len(muts), "agree5": agree5, "pair_divs": counts,
       "n_div_mutants": len(divlog), "seconds": wall}
json.dump(out, open(f"{ROOT}/tmp/portgap/sim/gap4scan-summary.json", "w"), indent=1)
json.dump(divlog, open(f"{ROOT}/tmp/portgap/sim/gap4scan-divs.json", "w"), indent=1)
print(json.dumps(out, indent=1))
