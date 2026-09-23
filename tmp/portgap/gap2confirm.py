import random, subprocess, os, json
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
def dec_st(argv, sel, blob, olen):
    env = dict(os.environ, DECODE_SIZE=str(olen + 1024))
    p = subprocess.run([argv, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return ("ok" if p.returncode == 0 else ("refused" if p.returncode == 10 else "crash"), p.stdout)
def ence(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17
# (1) dg1 40 replay vs NEW port_cli
closed = byteexact = 0
for line in open("dg1/findings-decgap.jsonl"):
    g = json.loads(line)
    sel = int(g["selector"], 16); size = g["size"]; pat = g["pattern"]
    raw = gen_input(random.Random(seed(SIZES.index(size), PATS.index(pat))), size, pat)
    blob = ence(sel, raw)
    mut = g["mut"]
    pos = int(mut[4:].split("x")[0]); fx = int(mut.split("x")[1], 16)
    mb = bytearray(blob); mb[pos] ^= fx
    so, bo = dec_st(ORACLE, sel, bytes(mb), len(raw))
    sp, bp = dec_st(PORT, sel, bytes(mb), len(raw))
    ok = (so == sp) and (bo == bp if so == "ok" else True)
    closed += ok
    byteexact += (so == "ok" and sp == "ok" and bo == bp)
    if not ok: print(f"STILL-OPEN {g['selector']} {size} {pat} {mut} o={so} p={sp}")
print(f"dg1-vs-port: closed={closed}/40 byte_exact={byteexact}")
# (2) gaps2 835 tally vs NEW port_cli
SD = {(64,"period"):4242,(1000,"sparse"):4343,(4096,"textlike"):4444,(1000,"run"):4545,(4096,"alphabet"):4646}
gaps = json.load(open("gaps2.json"))
def gen2(rng, size, pattern):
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
import collections
c = collections.Counter()
blobs = {}
for g in gaps:
    sel = int(g["sel"], 16); size = g["size"]; pat = g["pat"]
    k = (sel, size, pat)
    if k not in blobs:
        raw = gen2(random.Random(SD[(size, pat)]), size, pat)
        blobs[k] = (raw, ence(sel, raw))
    raw, blob = blobs[k]
    mb = bytearray(blob); mb[g["pos"]] ^= (1 << g["bit"])
    so, bo = dec_st(ORACLE, sel, bytes(mb), len(raw))
    sp, bp = dec_st(PORT, sel, bytes(mb), len(raw))
    c[(so, sp, (bo == bp if so == "ok" and sp == "ok" else None))] += 1
print("gaps2-vs-port:", dict(c))
