#!/usr/bin/env python3
"""gen.py — own deterministic input generators. usage: gen.py <kind> <arg...> <outfile>
kinds:
  zeros N                    N zero bytes
  run BYTE N                 N copies of byte value
  period P N                 0,1,...P-1 repeating (bytes mod 256)
  alpha A N SEED             random alphabet-A bytes (seeded)
  textlike N SEED            wordish ascii (seeded)
  matchat L D N FILL         N FILL bytes + L-byte match of offset-D prefix at end region
  headtail HEAD MID SEED     HEAD pattern + MID filler + HEAD again (cross-block craft)
  prefix_tail PRE N SEED     incompressible PRE bytes + compressible tail to total N
  s313_vector                (no outfile bytes input; writes nothing — vector lives in run_cell)
"""
import random, sys
def w(p, b): open(p, 'wb').write(b)
def main():
    a = sys.argv[1:]; k = a[0]
    if k == 'zeros': w(a[3], bytes(int(a[2])))
    elif k == 'run': w(a[3], bytes([int(a[1])]) * int(a[2]))
    elif k == 'period':
        P, N = int(a[1]), int(a[2]); w(a[3], bytes(i % P % 256 for i in range(N)))
    elif k == 'alpha':
        A, N, S = int(a[1]), int(a[2]), int(a[3]); r = random.Random(S)
        w(a[4], bytes(r.randrange(A) for _ in range(N)))
    elif k == 'textlike':
        N, S = int(a[1]), int(a[2]); r = random.Random(S)
        words = ['the','quick','brown','fox','lazy','dog','apple','codec','block','match','literal','distance','huffman','stream','buffer','encode','decode']
        out = bytearray()
        while len(out) < N:
            out += words[r.randrange(len(words))].encode() + b' '
        w(a[3], bytes(out[:N]))
    elif k in ('matchat', 'matchatA'):
        # L-match at distance D: copy buf[256:256+L] to buf[256+D:256+D+L]
        # matchat: base alpha256 seed4242 (args L D N FILL-ignored). matchatA: base alpha A (args L D N A SEED).
        if k == 'matchat':
            L, D, N = int(a[1]), int(a[2]), int(a[3]); A, S, out = 256, 4242, a[5]
        else:
            L, D, N, A, S = int(a[1]), int(a[2]), int(a[3]), int(a[4]), int(a[5]); out = a[6]
        r = random.Random(S); base = bytearray(r.randrange(A) for _ in range(N))
        s = 256
        if s + D + L <= N:
            base[s+D:s+D+L] = base[s:s+L]
        w(out, bytes(base))
    elif k == 'patchmatch':
        # zeros base + random 64B patch at 256, L bytes of patch copied to 256+D. args L D N SEED outfile.
        L, D, N, S = int(a[1]), int(a[2]), int(a[3]), int(a[4]); out = a[5]
        r = random.Random(S); base = bytearray(N)
        patch = bytes(r.randrange(256) for _ in range(64))
        base[256:320] = patch
        if 256 + D + L <= N: base[256+D:256+D+L] = patch[:L]
        w(out, bytes(base))
    elif k == 'headtail':
        H, M, S = int(a[1]), int(a[2]), int(a[3]); r = random.Random(S)
        head = bytes(r.randrange(256) for _ in range(H)); mid = bytes((i * 31 + 7) % 256 for i in range(M))
        w(a[4], head + mid + head)
    elif k == 'prefix_tail':
        PRE, N, S = int(a[1]), int(a[2]), int(a[3]); r = random.Random(S)
        pre = bytes(r.randrange(256) for _ in range(PRE))
        tail = b'compressible tail data ' * ((N - PRE) // 23 + 1)
        w(a[4], pre + tail[:N - PRE])
    else: sys.exit(f'unknown kind {k}')
sys.exit(main())
