#!/usr/bin/env python3
"""gen3_minimal.py — minimal near-vs-far tie traps + prefix-controlled size sweep inputs."""
import os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "corpus3"
os.makedirs(OUT, exist_ok=True)

def w(name, data: bytes):
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(data)
    print(f"{name} {len(data)}")

# --- Part 1: minimal near/far tie ---
# Layout: X @0..9 | fillerA (unique lower/digit) | X @P-9..P | X @P..P+9 | tail X @P+9..P+18? no:
# tail must force parse through P: put another X copy after needle so a match exists past P.
# Alphabets: X = uppercase-only; filler = lowercase+digits (disjoint -> no cross matches).
def minimal_tie(seed, p, xlen=9, tail_copies=1, pressure=0):
    r = random.Random(seed)
    X = bytes(r.randrange(65, 91) for _ in range(xlen))
    # fillerA: P-9-xlen bytes of [a-z0-9], avoid internal matches >=6 (random is fine w.h.p.)
    fa_len = p - xlen - xlen
    assert fa_len >= 20
    FA = bytes(r.choice(b"abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(fa_len))
    needle = X
    tail = X * tail_copies + bytes(r.choice(b"abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(40))
    pre = b""
    if pressure:
        # table-pressure prefix: many distinct 8-grams (uppercase+lower mix, but avoid X match: use 'Q'+random)
        pre = bytes(r.randrange(65, 91) for _ in range(pressure))
        # ensure pre doesn't contain X or 8-prefix of needle (would add candidates)
        if X[:8] in pre:
            pre = pre.replace(X[:8], b"ZZZZZZZZ")
    body = X + FA + X + needle + tail
    return pre + body, len(pre), X

tid = 0
for p in (69, 200, 600):
    for s in range(4):
        d, prelen, X = minimal_tie(41000 + tid, p, 9, 1, 0)
        w(f"tie_p{p}_s{s}.bin", d)
        tid += 1
# with table pressure (2K, 8K random prefix)
for press in (2048, 8192):
    for s in range(4):
        d, prelen, X = minimal_tie(42000 + press + s, 200, 9, 1, press)
        w(f"tie_press{press}_s{s}.bin", d)
# near longer vs far shorter; near shorter vs far longer
def minimal_asym(seed, p, near_len, far_len, match_len_at_p_extra=0):
    r = random.Random(seed)
    # far source: F (far_len bytes); near source: N (near_len bytes); needle shares prefix with both
    F = bytes(r.randrange(65, 91) for _ in range(far_len))
    # needle = F[:k] + ...; near source N chosen so needle matches N for near_len
    N = bytes(r.randrange(65, 91) for _ in range(near_len))
    # needle must equal F prefix for far match and N prefix for near match:
    # set needle = common prefix CP of length max? Simplest: F and N share prefix CP (len = min), needle = CP + divergent tails
    CP = bytes(r.randrange(65, 91) for _ in range(min(near_len, far_len)))
    F = CP + bytes(r.randrange(65, 91) for _ in range(far_len - len(CP)))
    N = CP + bytes(r.randrange(65, 91) for _ in range(near_len - len(CP)))
    # needle: matches F for far_len bytes, N for near_len bytes -> needle[:far_len]==F, needle[:near_len]==N
    # requires F[:min]==N[:min] (true: CP) and needle extends: needle = CP + F-tail-part + N-tail-part?
    # needle[i] for i in [min, max): must equal whichever is longer. For i beyond min only one constraint.
    L = max(near_len, far_len)
    nd = bytearray(L + 10)
    nd[:len(CP)] = CP
    if far_len >= near_len:
        nd[len(CP):far_len] = F[len(CP):]
        # beyond far_len: differ from F (end far match), and differ from N (already ended at near_len? N ended -> ensure nd[near_len]!=N[near_len] if near_len<L)
        nd[far_len] = (F[far_len] + 1) % 26 + 65 if far_len < len(F) else 65
    else:
        nd[len(CP):near_len] = N[len(CP):]
        nd[near_len] = (N[near_len] + 1) % 26 + 65 if near_len < len(N) else 65
    needle = bytes(nd[:L+1])
    # verify match lengths
    def mlen(a, b):
        i = 0
        while i < min(len(a), len(b)) and a[i] == b[i]:
            i += 1
        return i
    assert mlen(needle, F) == far_len, (mlen(needle, F), far_len)
    assert mlen(needle, N) == near_len, (mlen(needle, N), near_len)
    fa_len = p - far_len - near_len
    assert fa_len >= 20
    FA = bytes(r.choice(b"abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(fa_len))
    tail = bytes(r.choice(b"abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(60)) + CP[:9]
    return F + FA + N + needle + tail

for (nl, fl) in ((14, 9), (9, 14), (20, 9), (9, 20), (12, 12)):
    for s in range(3):
        w(f"asym_n{nl}_f{fl}_s{s}.bin", minimal_asym(43000 + nl * 100 + fl * 10 + s, 200, nl, fl))

# --- Part 2: prefix-controlled size sweep: ONE 70KB buffer, prefixes at many N ---
r = random.Random(2024)
vocab = [bytes([r.randrange(97, 123) for _ in range(r.randrange(2, 9))]) for _ in range(300)]
buf = bytearray()
while len(buf) < 70000:
    buf += vocab[r.randrange(len(vocab))] + b" "
buf = bytes(buf[:70000])
w("prefix_master_70k.bin", buf)
Ns = list(range(4096, 70000, 2048)) + [8190, 8191, 8192, 8193, 8194, 16382, 16383, 16384, 16385, 16386,
        32766, 32767, 32768, 32769, 32770, 65534, 65535, 65536, 65537, 65538]
for n in sorted(set(Ns)):
    w(f"prefix_{n}.bin", buf[:n])
print("DONE")
