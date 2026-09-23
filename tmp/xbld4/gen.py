#!/usr/bin/env python3
# gen.py — deterministic inputs. Usage: gen.py <kind> <outfile> [args...]
# kinds: textlike(n,seed) alpha(size,n,seed) period(p,n,seed) run(byte,n)
#        twodup(n,d1,d2,seed) bothesc(litrun,matchlen,dist) bothesc4() noisy(n,seed)
#        mix(textn,randn,seed) prefix_tail(n,seed) interleave(n,seed) smallhuff(n,alpha,seed)
import random, sys

def w(p, b):
    open(p, 'wb').write(b)

def textlike(n, seed):
    r = random.Random(seed)
    alpha = b'abcdefghij \n.,'
    return bytes(r.choice(alpha) for _ in range(n))

def alpha_fn(size, n, seed):
    r = random.Random(seed)
    return bytes(r.randrange(size) for _ in range(n))

def period(p, n, seed=0):
    r = random.Random(seed)
    unit = bytes(r.randrange(256) for _ in range(p))
    return (unit * (n // p + 1))[:n]

def run(byte, n):
    return bytes([byte]) * n

def twodup(n, d1, d2, seed):
    r = random.Random(seed)
    head = bytes(r.randrange(256) for _ in range(max(d1, d2)))
    out = bytearray(head)
    while len(out) < n:
        # alternate copies from d1/d2 back to force near+far dists
        for d in (d1, d2):
            if len(out) >= n:
                break
            seg = r.randrange(64, 512)
            for _ in range(seg):
                if len(out) >= n:
                    break
                out.append(out[len(out) - d])
    return bytes(out[:n])

def bothesc(litrun, matchlen, dist):
    r = random.Random(7)
    lit = bytes(r.randrange(256) for _ in range(litrun))
    # match source: random block placed dist back
    src = bytes(r.randrange(256) for _ in range(matchlen))
    # layout: filler + src + lit + match-of-src
    filler = bytes(r.randrange(256) for _ in range(max(0, dist - matchlen - litrun)))
    return filler + src + lit + src[:matchlen]

def bothesc4():
    u = bothesc(300, 500, 4096)
    return u + u + u + u

def noisy(n, seed):
    r = random.Random(seed)
    return bytes(r.randrange(200) for _ in range(n))

def mix(textn, randn, seed):
    return textlike(textn, seed) + alpha_fn(256, randn, seed + 1)

def prefix_tail(n, seed):
    # incompressible prefix + compressible tail (forces multi-block below 16K)
    h = n // 2
    return alpha_fn(256, h, seed) + b'A' * (n - h)

def interleave(n, seed):
    # 4-way interleaved periods to rotate rep slots
    r = random.Random(seed)
    units = [bytes(r.randrange(256) for _ in range(p)) for p in (8, 12, 20, 32)]
    out = bytearray()
    i = 0
    while len(out) < n:
        u = units[i % 4]
        out += u[:min(len(u), n - len(out))]
        i += 1
    return bytes(out[:n])

def smallhuff(n, asz, seed):
    r = random.Random(seed)
    return bytes(r.randrange(asz) for _ in range(n))

K = sys.argv[1]
o = sys.argv[2]
a = sys.argv[3:]
if K == 'textlike':
    w(o, textlike(int(a[0]), int(a[1])))
elif K == 'alpha':
    w(o, alpha_fn(int(a[0]), int(a[1]), int(a[2])))
elif K == 'period':
    w(o, period(int(a[0]), int(a[1]), int(a[2]) if len(a) > 2 else 0))
elif K == 'run':
    w(o, run(int(a[0]), int(a[1])))
elif K == 'twodup':
    w(o, twodup(int(a[0]), int(a[1]), int(a[2]), int(a[3])))
elif K == 'bothesc':
    w(o, bothesc(int(a[0]), int(a[1]), int(a[2])))
elif K == 'bothesc4':
    w(o, bothesc4())
elif K == 'noisy':
    w(o, noisy(int(a[0]), int(a[1])))
elif K == 'mix':
    w(o, mix(int(a[0]), int(a[1]), int(a[2])))
elif K == 'prefix_tail':
    w(o, prefix_tail(int(a[0]), int(a[1])))
elif K == 'interleave':
    w(o, interleave(int(a[0]), int(a[1])))
elif K == 'smallhuff':
    w(o, smallhuff(int(a[0]), int(a[1]), int(a[2])))
else:
    sys.exit(f'unknown kind {K}')
print(f'gen {K} {" ".join(a)} -> {o}')
