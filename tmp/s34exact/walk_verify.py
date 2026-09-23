#!/usr/bin/env python3
"""walk_verify: verify own framing walk on diverse corpora, all selectors."""
import os, subprocess, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "inputs_walk")
os.makedirs(IN, exist_ok=True)

def w(name, data: bytes):
    p = os.path.join(IN, name)
    open(p, "wb").write(data)
    return p

random.seed(1234)
cases = []
cases.append(("empty", b""))
cases.append(("oneA", b"A"))
cases.append(("twoAB", b"AB"))
cases.append(("run21", b"A" * 21))
cases.append(("run22", b"A" * 22))
cases.append(("run1k", b"A" * 1000))
cases.append(("run16m", b"A" * 100000))  # smaller than 16M for speed; still multi-run
cases.append(("abpat", (b"AB" * 5000)))
cases.append(("period16", bytes((i % 16) for i in range(20000))))
cases.append(("rand256_1k", bytes(random.randrange(256) for _ in range(1000))))
cases.append(("rand256_10k", bytes(random.randrange(256) for _ in range(10000))))
cases.append(("rand256_100k", bytes(random.randrange(256) for _ in range(100000))))
cases.append(("alpha4_50k", bytes(random.randrange(4) for _ in range(50000))))
cases.append(("alpha16_50k", bytes(random.randrange(16) for _ in range(50000))))
cases.append(("textlike", (b"The quick brown fox jumps over the lazy dog. " * 3000)))
cases.append(("zeros1k", bytes(1000)))
cases.append(("mixed", bytes(random.randrange(256) for _ in range(30000)) + b"B" * 30000))

files = [(n, w(n + ".bin", d)) for n, d in cases]
sels = ["e00", "e01", "e05", "e09"]
fails = 0
for name, path in files:
    for s in sels:
        r = subprocess.run([os.path.join(HERE, "enc_probe"), s, path, f"{name}/{s}"],
                           capture_output=True, text=True)
        line = (r.stdout.strip() or r.stderr.strip())
        print(line)
        if "WALK=1" not in line or "MATCH=1" not in line:
            # empty input: MATCH checked; allow? flag
            print(f"  !! CHECK name={name} sel={s}", file=sys.stderr)
            fails += 1
print(f"DONE fails={fails}", file=sys.stderr)
