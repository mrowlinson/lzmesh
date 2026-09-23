#!/usr/bin/env python3
"""gen_far.py — own far-match layouts. Two identical regions separated by D."""
import random

def gen_far(dist, size=4096, seed=1, fill='random'):
    """candidate(size) + filler(dist) + query(=candidate) + tail.
    fill: 'random' (many hashes) or 'zeros' (few hashes, low occupancy)."""
    rng = random.Random(seed)
    cand = bytes(rng.randrange(256) for _ in range(size))
    if fill == 'random':
        mid = bytes(rng.randrange(256) for _ in range(dist))
    elif fill == 'zeros':
        mid = b'\x00' * dist
    else:
        raise ValueError(fill)
    tail = bytes(rng.randrange(256) for _ in range(256))
    data = cand + mid + cand + tail
    return bytes(data), {'coff': 0, 'qoff': size + dist, 'qlen': size, 'dist': dist}

if __name__ == '__main__':
    d, i = gen_far(4096)
    open('far_smoke.bin', 'wb').write(d)
    print(i, len(d))
