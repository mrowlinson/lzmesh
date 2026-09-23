import random, subprocess, os, concurrent.futures
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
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
        w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
def run(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
# (1) valid-stream identity: fix vs port on valid oracle+port encodings
sels = (0xe00, 0xe01, 0xe05, 0xe09)
sizes = (0, 1, 7, 64, 100, 1000, 4096, 10000)
pats = ("run", "period", "alphabet", "random", "textlike", "sparse")
cases = []
for sel in sels:
    for si, size in enumerate(sizes):
        for pi, pat in enumerate(pats):
            raw = gen_input(random.Random(777 + si*131 + pi*17), size, pat)
            cases.append((sel, raw))
def valid_one(c):
    sel, raw = c
    out = []
    for enc_side in (ORACLE, PORT):
        st, blob = run(enc_side, "enc", sel, raw, 0)
        if st != "ok": continue
        sp, bp = run(PORT, "dec", sel, blob, len(raw))
        sf, bf = run(FIX, "dec", sel, blob, len(raw))
        out.append((sp == sf) and (bp == bf if sp == "ok" else True))
    return all(out), len(out)
diff = tot = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for same, n in ex.map(valid_one, cases):
        tot += 1
        if not same: diff += 1; print("VALID-DIFF", cases[tot-1][0])
print(f"(1) valid identity: {tot - diff}/{tot} identical fix-vs-port")
# (2) full single-bit neighborhood on fresh blobs, fix vs oracle
fresh = []
for sel in sels:
    for (size, pat, sd) in [(64, "period", 4242), (1000, "sparse", 4343), (4096, "textlike", 4444), (1000, "run", 4545), (4096, "alphabet", 4646)]:
        raw = gen_input(random.Random(sd), size, pat)
        st, blob = run(ORACLE, "enc", sel, raw, 0)
        if st == "ok": fresh.append((sel, raw, blob))
print(f"(2) blobs={len(fresh)}")
muts = []
for (sel, raw, blob) in fresh:
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            muts.append((sel, len(raw), bytes(mb)))
    # truncations: all for small, stride for large
    n = len(blob)
    cuts = range(n) if n <= 300 else list(range(0, n, max(1, n // 150))) + [n-2, n-1]
    for c in cuts:
        muts.append((sel, len(raw), blob[:c]))
print(f"(2) mutants={len(muts)}")
def mut_one(m):
    sel, olen, mb = m
    so, bo = run(ORACLE, "dec", sel, mb, olen)
    sf, bf = run(FIX, "dec", sel, mb, olen)
    return ((so == sf) and (bo == bf if so == "ok" else True), so, sf)
gaps = over = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for i, (ok, so, sf) in enumerate(ex.map(mut_one, muts)):
        if not ok:
            gaps += 1
            if sf == "ok" and so != "ok": over += 1
            if gaps <= 10: print(f"GAP sel={hex(muts[i][0])} o={so} f={sf} blen={len(muts[i][2])}")
print(f"(2) neighborhood: mutants={len(muts)} gaps={gaps} over_accepts={over}")
