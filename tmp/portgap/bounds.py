import random, subprocess, os, json
BOUNDS = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portgap/dbg/bounds_cli"
ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
def gen_input(rng, size, pattern):
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "textlike":
        w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
def ence(sel, raw):
    p = subprocess.run([ORACLE, "enc", format(sel, "x")], input=raw, stdout=subprocess.PIPE, timeout=20)
    return p.stdout
def run_b(sel, blob, dec_size):
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024))
    p = subprocess.run([BOUNDS, "dec", format(sel, "x")], input=blob, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, env=env)
    return p.returncode, p.stderr.decode().strip().splitlines()
gaps = json.load(open("gaps2.json"))
print(f"gaps={len(gaps)}")
import collections
dist = collections.Counter()
for g in gaps:
    sel = int(g["sel"], 16); size = g["size"]; pat = g["pat"]
    sd = 4646 if (size, pat) == (4096, "alphabet") else 4444
    raw = gen_input(random.Random(sd), size, pat)
    blob = ence(sel, raw)
    mb = bytearray(blob); mb[g["pos"]] ^= (1 << g["bit"])
    rc, lines = run_b(sel, bytes(mb), len(raw))
    b = [l for l in lines if l.startswith("B ")]
    last = b[-1] if b else "NONE"
    dist[last] += 1
for k, v in dist.most_common(25): print(v, k)
