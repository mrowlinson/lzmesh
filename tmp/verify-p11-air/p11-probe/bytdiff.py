import os, random, subprocess

BASE = "/tmp/p11-probe/port/port_cli"
NEW = "/tmp/p11-probe/port-new/port_cli"
CORP = "/tmp/p11-probe/port/bench/corpus/%s.bin"

def gen(shape, n, seed):
    r = random.Random(seed * 7919 + n * 131 + hash(shape))
    if shape == "sparse":
        b = bytearray(n)
        k = r.randrange(1, min(9, n + 1))
        for i in r.sample(range(n), k):
            b[i] = r.randrange(1, 256)
        return bytes(b)
    if shape == "alphabet":
        return bytes((i * 37 + seed) % 251 + 1 for i in range(n))
    alpha = b"etaoin shrdluETAOIN0123456789.,"
    return bytes(r.choice(alpha) for _ in range(n))

def run(cli, lv, src):
    p = subprocess.run([cli, "enc", lv], input=src, capture_output=True)
    return p.returncode, p.stdout

ndiff = n = 0
# corpus x levels
for f in ("mixed-128k", "text-256k", "zeros-64k"):
    src = open(CORP % f, "rb").read()
    for lv in ("e00", "e01", "e05", "e09"):
        n += 1
        if run(BASE, lv, src) != run(NEW, lv, src):
            ndiff += 1
            print("DIFF corpus %s %s" % (f, lv))
# sweep: shapes x levels x sizes (seeds 0..39, same as census)
for shape in ("sparse", "alphabet", "textlike"):
    for lv in ("e01", "e09"):
        for size in range(4, 63):
            for seed in range(40):
                n += 1
                src = gen(shape, size, seed)
                if run(BASE, lv, src) != run(NEW, lv, src):
                    ndiff += 1
                    if ndiff < 10:
                        print("DIFF %s %s n=%d seed=%d" % (shape, lv, size, seed))
print("compared=%d diff=%d" % (n, ndiff))
