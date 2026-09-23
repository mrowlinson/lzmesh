#!/usr/bin/env python3
"""sweep_walk.py — verify framing walk across many inputs."""
import os, struct, subprocess, random, sys

G = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC = os.path.join(G, "mesh_enc")

def walk(data):
    pos = 0; n = len(data); blocks = []
    while True:
        if pos >= n: return (False, "ran off", blocks)
        tag = data[pos]
        if tag == 0xFF:
            if pos != n-1: return (False, f"END@{pos} len={n}", blocks)
            blocks.append(("END", pos)); return (True, "ok", blocks)
        elif tag == 0x00:
            if pos+5 > n: return (False, "raw trunc", blocks)
            (ds,) = struct.unpack_from('<I', data, pos+1)
            if pos+5+ds > n: return (False, f"raw ds={ds} exceed", blocks)
            blocks.append(("RAW", pos, ds)); pos += 5+ds
        elif tag == 0x01:
            if pos+9 > n: return (False, "comp trunc", blocks)
            (ds,) = struct.unpack_from('<I', data, pos+1)
            (f1,) = struct.unpack_from('<H', data, pos+5)
            (f2,) = struct.unpack_from('<H', data, pos+7)
            if pos+f2+10 > n: return (False, f"comp ds={ds} f1={f1} f2={f2} exceed len={n}", blocks)
            blocks.append(("COMP", pos, ds, f1, f2)); pos += f2+10
        else:
            return (False, f"badtag 0x{tag:02x}@{pos}", blocks)

def enc_bytes(payload: bytes, algo="e05"):
    inp = os.path.join(G, "_sw_in.bin"); out = os.path.join(G, "_sw_out.lz")
    open(inp,'wb').write(payload)
    p = subprocess.run([ENC, algo, inp, out], capture_output=True, text=True)
    if "enc=0" in p.stdout:
        return None, p.stdout.strip()
    data = open(out,'rb').read()
    return data, p.stdout.strip()

def check(payload, algo="e05", label=""):
    data, info = enc_bytes(payload, algo)
    if data is None:
        print(f"FAIL-ENC {label} {info}"); return False
    ok, msg, blocks = walk(data)
    # sum decoded
    s = 0
    for b in blocks:
        if b[0]=="RAW": s += b[2]
        elif b[0]=="COMP": s += b[2]
    match = (s == len(payload))
    # raw payload identity check
    raw_ok = True
    # need input slices: walk input offset
    in_off = 0
    pos = 0
    for b in blocks:
        if b[0]=="RAW":
            ds = b[2]
            chunk = data[pos+5:pos+5+ds]
            if chunk != payload[in_off:in_off+ds]:
                raw_ok = False
            in_off += ds; pos += 5+ds
        elif b[0]=="COMP":
            in_off += b[2]; pos += b[4]+10
        else:
            pos += 1
    status = "OK" if (ok and match and raw_ok) else "FAIL"
    print(f"{status} {label} in={len(payload)} enc={len(data)} blocks={len(blocks)-1} sum={s} rawid={raw_ok} walk={ok}/{msg} :: {info}")
    if status=="FAIL":
        print(f"  blocks={blocks}")
    return status=="OK"

random.seed(1234)
allok = True
# runs
for n in [0,1,2,3,7,8,15,16,21,22,23,31,32,64,100,255,256,300,1000,4096,16384,65536,100000]:
    allok &= check(b"A"*n, label=f"runA{n}")
# periods
for per in [2,3,4,8,16]:
    pat = bytes((65+i%per) for i in range(5000))
    allok &= check(pat, label=f"period{per}")
# random alphabets
for alpha in [2,4,16,256]:
    payload = bytes(random.randrange(alpha) for _ in range(20000))
    allok &= check(payload, label=f"randAlpha{alpha}")
# text-like
allok &= check((b"The quick brown fox jumps over the lazy dog. "*2000)[:60000], label="text60k")
# large multi-block
allok &= check(os.urandom(200000), label="urandom200k")
allok &= check(b"B"*1000000, label="run1M")
# selectors
for sel in ["e00","e01","e05","e09"]:
    allok &= check(b"C"*5000 + os.urandom(5000), algo=sel, label=f"sel{sel}")
print("ALL", "PASS" if allok else "FAIL")
