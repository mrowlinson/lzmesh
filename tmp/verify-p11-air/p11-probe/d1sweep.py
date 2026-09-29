import os, random, subprocess, sys
from collections import Counter

CLI = "/tmp/p11-probe/port-census/port_cli"
env = dict(os.environ, LZMESH_P11_COUNT="1")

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
    # textlike: small alphabet + spaces
    alpha = b"etaoin shrdluETAOIN0123456789.,"
    return bytes(r.choice(alpha) for _ in range(n))

tot = Counter()
hist = Counter()  # builds/encode -> count
killed_only = 0    # builds>0 but output RAW
d1bail_raw = 0     # d1emit>0 but output RAW (trial killed, fell to RAW)
n = 0
for shape in ("sparse", "alphabet", "textlike"):
    for lv in ("e01", "e09"):
        for size in range(4, 63):
            for seed in range(40):
                src = gen(shape, size, seed)
                p = subprocess.run([CLI, "enc", lv], input=src,
                                   capture_output=True, env=env)
                if p.returncode != 0:
                    tot["encfail"] += 1
                    continue
                tag = p.stdout[:1]
                line = p.stderr.decode().strip()
                # P11 encode=.. want37=.. d1=.. d1emit=.. emit37=.. build=.. parse=.. reparse=..
                kv = dict(kv.split("=") for kv in line.split()[1:])
                v = {k: int(x) for k, x in kv.items()}
                n += 1
                for k, x in v.items():
                    tot[k] += x
                hist[v["build"]] += 1
                if v["build"] > 0 and tag == b"\x00":
                    killed_only += 1
                if v["d1emit"] > 0 and tag == b"\x00":
                    d1bail_raw += 1

print("encodes=%d" % n)
print("sum_want37=%d sum_d1=%d sum_d1emit=%d sum_emit37=%d sum_build=%d sum_parse=%d sum_reparse=%d" % (
    tot["want37"], tot["d1"], tot["d1emit"], tot["emit37"], tot["build"], tot["parse"], tot["reparse"]))
print("build_hist=" + " ".join("%d:%d" % (b, hist[b]) for b in sorted(hist)))
print("killed_only_RAW=%d d1emit_then_RAW=%d encfail=%d" % (killed_only, d1bail_raw, tot["encfail"]))
