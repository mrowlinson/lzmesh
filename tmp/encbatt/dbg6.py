import subprocess, random, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from hufx import extract
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
FN = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/dbg.bin'

def mk(t):
    random.seed(99)
    cfgs = []
    for _ in range(60):
        n = random.choice([60, 100, 150, 250, 400, 700, 1200])
        k = random.choice([3, 4, 5, 6, 8, 10, 14, 20])
        alpha = random.sample(range(256), k)
        cfgs.append((n, k, alpha))
    n, k, alpha = cfgs[t]
    r = random.Random(5000 + t)
    w = [r.random() ** 2 for _ in range(k)]
    tot = sum(w); w = [x / tot for x in w]
    return bytes(r.choices(alpha, weights=w, k=n))

def show(tag, data):
    from collections import Counter
    fq = Counter(data)
    print('=== %s n=%d used=%d freqs=%s' % (tag, len(data), len(fq),
          sorted(fq.values(), reverse=True)))
    r = subprocess.run([P + '/oracle_probe', 'enc', 'e00'], input=data,
                       capture_output=True, timeout=120)
    b = r.stdout
    print('oracle len:', len(b), 'tag:', b[0] if b else None)
    if b and b[0] == 0x01:
        e = extract(b)
        if 'err' in e:
            print('extract ERR', e)
        else:
            print('o-mlens:', e['mlens'], 'used:', e['used'])
            print('o-lens:', sorted((l, s) for s, l in enumerate(e['lens']) if l))
    open(FN, 'wb').write(data)
    r = subprocess.run([P + '/probe-r4/probe_lim', FN], capture_output=True,
                       text=True, timeout=120)
    print(r.stdout)

for t in [5, 19]:
    show('t%d' % t, mk(t))
# txt1, sp2 battery analogs
r = random.Random(1)
words = ["the", "mesh", "block", "token", "stream", "Apple", "codec",
         "battery", "seed", "diverge", "bytes", "encode", "decode"]
out = bytearray()
while len(out) < 300:
    out += r.choice(words).encode() + b' '
show('txt1', bytes(out[:300]))
r = random.Random(102)
b = bytearray(1500)
for _ in range(max(1, 1500 // 64)):
    b[r.randrange(1500)] = r.randrange(1, 256)
show('sp2', bytes(b))
