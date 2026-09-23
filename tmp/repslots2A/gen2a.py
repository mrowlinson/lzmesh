#!/usr/bin/env python3
"""gen2a — input builders for rep3-Dt + exact ties. Minimal, deterministic."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "probe2a")
sys.path.insert(0, HERE)
from parse2a import parse_stream, replay_tokens

ALG = "E05"
TAIL = bytes(range(0x50, 0x60))  # 16B 0x50-5F
SEP = 0x99
# reserved: test 0x80-0x8F, tail 0x50-0x5F, sep 0x99
RESERVED = set(range(0x80, 0x90)) | set(range(0x50, 0x60)) | {SEP}

def filler_pool():
    pool = [b for b in range(256) if b not in RESERVED]
    return pool

def run_enc(data, tag):
    inf = os.path.join(HERE, f"in_{tag}.bin")
    outf = os.path.join(HERE, f"enc_{tag}.bin")
    open(inf, "wb").write(data)
    r = subprocess.run([PROBE, "enc", ALG, inf, outf], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"enc fail {tag}: {r.stderr}")
    enc = open(outf, "rb").read() if os.path.exists(outf) else b""
    return enc, r.stdout.strip()

def parse_one(enc):
    blks = parse_stream(enc)
    comps = [b for b in blks if b["type"] == "COMP"]
    raws = [b for b in blks if b["type"] == "RAW"]
    return blks, comps, raws

def replay_all(blks):
    recent = (1,1,1,1); base = 0; alldet = []
    for b in blks:
        if b["type"] == "COMP":
            det = replay_tokens(b, recent, base)
            alldet.append((b, det))
            if det and "recent_after" in det[-1]:
                recent = tuple(det[-1]["recent_after"])
            base += b["decoded_size"]
        elif b["type"] == "RAW":
            base += b["decoded_size"]
    return alldet

def build_rep3(Dt, L, others=(20,24,32), Ls=12, pre=64, gap=8):
    """Setup 4x new [Dt]+others order, then test L at Dt. Returns (input, P_test)."""
    pool = filler_pool()
    pi = 0
    def nxt(n):
        nonlocal pi
        o = bytes(pool[pi:pi+n]); pi += n
        return bytearray(o)
    buf = bytearray()
    buf += nxt(pre)
    order = [Dt] + list(others)  # oldest first
    for i, d in enumerate(order):
        # gap filler before each setup match except first? put gap after each except last handled below
        # copy Ls from cur-d (forward, overlap-safe)
        cur = len(buf)
        assert cur - d >= 0, f"D{d} too big cur{cur}"
        for k in range(Ls):
            buf.append(buf[cur - d + k])
        if i < len(order) - 1:
            buf += nxt(gap)
    # sep 1B to block backward ext
    buf.append(SEP)
    P = len(buf)
    # test L from Dt back
    for k in range(L):
        buf.append(buf[P - Dt + k])
    buf += TAIL
    return bytes(buf), P

def check_rep3(data, P, Dt, L):
    """Verify input tie-free: test matches Dt for L, capped at L, no backward ext."""
    # forward match at Dt
    a = data[P:P+L] == data[P-Dt:P-Dt+L]
    # cap: next byte differs (or end)
    if P + L < len(data) and P - Dt + L < len(data):
        cap = data[P+L] != data[P-Dt+L]
    else:
        cap = True
    # backward: prev differs
    if P > 0 and P - Dt - 1 >= 0:
        back = data[P-1] != data[P-Dt-1]
    else:
        back = True
    return a, cap, back

if __name__ == "__main__":
    # smoke: build rep3 Dt20 L4 like prior, encode+parse
    data, P = build_rep3(20, 4, others=(24,28,32))
    print(f"built len={len(data)} P={P} Dt=20 L=4 chk={check_rep3(data,P,20,4)}")
    enc, info = run_enc(data, "smoke")
    print(info, f"enc_len={len(enc)}")
    blks, comps, raws = parse_one(enc)
    print(f"blocks={len(blks)} comps={len(comps)} raws={len(raws)}")
    for b, det in replay_all(blks):
        from parse2a import fmt_block
        print(fmt_block(b))
        for d in det:
            print("  ", d)
