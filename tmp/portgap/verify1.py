import random, subprocess, os, json
FIX = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/fix_cli"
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
def dec(argv, sel, blob, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run([argv, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == 10: return ("refused", b"")
    return ("crash", b"")
def ence(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17
closed = byteexact = 0
for line in open("dg1/findings-decgap.jsonl"):
    g = json.loads(line)
    sel = int(g["selector"], 16); size = g["size"]; pat = g["pattern"]
    raw = gen_input(random.Random(seed(SIZES.index(size), PATS.index(pat))), size, pat)
    blob = ence(sel, raw)
    mut = g["mut"]
    pos = int(mut[4:].split("x")[0]); fx = int(mut.split("x")[1], 16)
    mb = bytearray(blob); mb[pos] ^= fx
    so, bo = dec(ORACLE, sel, bytes(mb), len(raw))
    sf, bf = dec(FIX, sel, bytes(mb), len(raw))
    ok = (so == sf) and (bo == bf if so == "ok" else True)
    closed += ok
    byteexact += (so == "ok" and sf == "ok" and bo == bf)
    if not ok: print(f"STILL-OPEN {g['selector']} {size} {pat} {mut} o={so} f={sf}")
print(f"closed={closed}/40 byte_exact_decodes={byteexact}")
