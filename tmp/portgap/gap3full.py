import random, subprocess, os, concurrent.futures
# gap3full: full 116k neighborhood LANDED port vs oracle (the 9->0 gate).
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
fresh = []
for sel in (0xe00, 0xe01, 0xe05, 0xe09):
    for (size, pat, sd) in [(64,"period",4242),(1000,"sparse",4343),(4096,"textlike",4444),(1000,"run",4545),(4096,"alphabet",4646)]:
        raw = gen_input(random.Random(sd), size, pat)
        st, blob = run(ORACLE, "enc", sel, raw, 0)
        if st == "ok": fresh.append((sel, size, pat, raw, blob))
print(f"(2) blobs={len(fresh)}", flush=True)
muts = []
for (sel, size, pat, raw, blob) in fresh:
    for pos in range(len(blob)):
        for bit in range(8):
            mb = bytearray(blob); mb[pos] ^= (1 << bit)
            muts.append((sel, size, pat, len(raw), bytes(mb), pos, bit))
    n = len(blob)
    cuts = range(n) if n <= 300 else list(range(0, n, max(1, n // 150))) + [n-2, n-1]
    for c in cuts:
        muts.append((sel, size, pat, len(raw), blob[:c], c, -1))
print(f"(2) mutants={len(muts)}", flush=True)
def mut_one(m):
    sel, size, pat, olen, mb, pos, bit = m
    so, bo = run(ORACLE, "dec", sel, mb, olen)
    sp, bp = run(PORT, "dec", sel, mb, olen)
    return ((so == sf) if False else (so == sp) and (bo == bp if so == "ok" else True), so, sp)
gaps = over = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    for i, (ok, so, sp) in enumerate(ex.map(mut_one, muts)):
        if not ok:
            gaps += 1
            if sp == "ok" and so != "ok": over += 1
            sel, size, pat, olen, mb, pos, bit = muts[i]
            print(f"GAP sel={hex(sel)} {size} {pat} pos={pos} bit={bit} blen={len(mb)} o={so} p={sp}", flush=True)
print(f"(2) neighborhood: mutants={len(muts)} gaps={gaps} over_accepts={over}", flush=True)
