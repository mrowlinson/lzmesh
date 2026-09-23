import random, subprocess
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_input(rng, size, pattern):
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "textlike":
        w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
for sel in (0xe00, 0xe01, 0xe05, 0xe09):
    for (size, pat, sd) in [(64, "period", 4242), (1000, "sparse", 4343), (4096, "textlike", 4444), (1000, "run", 4545), (4096, "alphabet", 4646)]:
        raw = gen_input(random.Random(sd), size, pat)
        p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
        print(f"{hex(sel)} {size} {pat} blen={len(p.stdout) if p.returncode == 0 else 'REF'} tag={p.stdout[:1].hex() if p.returncode == 0 else ''}")
