import random, subprocess, os, json
DBG = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/dbg_cli"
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
def ence(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return (p.returncode, p.stdout)
def dec_dbg(sel, blob, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run([DBG, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return p.returncode, p.stdout, p.stderr.decode()
def dec_o(sel, blob, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run([ORACLE, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    if p.returncode == 0: return ("ok", p.stdout)
    return ("refused", b"")
SIZES = (0, 1, 64, 1000, 4096); PATS = ("run", "period", "alphabet", "random", "textlike", "sparse")
def seed(si, pi): return 1000 + si * 131 + pi * 17
import collections
cls = collections.Counter()
for line in open("dg1/findings-decgap.jsonl"):
    g = json.loads(line)
    sel = int(g["selector"], 16); size = g["size"]; pat = g["pattern"]
    raw = gen_input(random.Random(seed(SIZES.index(size), PATS.index(pat))), size, pat)
    rc, blob = ence(sel, raw)
    assert rc == 0
    mut = g["mut"]
    assert mut.startswith("flip")
    pos = int(mut[4:].split("x")[0]); fx = int(mut.split("x")[1], 16)
    mb = bytearray(blob); mb[pos] ^= fx
    rc, out, err = dec_dbg(sel, bytes(mb), len(raw))
    so, bo = dec_o(sel, bytes(mb), len(raw))
    first = err.strip().splitlines()[0] if err.strip() else "NONE"
    same = (bo == raw)
    cls[(first, f"o_match={same}")] += 1
    print(f"{g['selector']} {size} {pat} {mut} blen={len(blob)} dbg_first={first} oracle_match_orig={same} olen={len(bo)}")
print(cls)
