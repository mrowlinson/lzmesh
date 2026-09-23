#!/usr/bin/env python3
"""run_causality.py — Exp3: same-total-size prefix-sharing causality recheck.
Pairs A,B same N, shared prefix L, differing suffix. Encode both, compare leading K blocks.
"""
import subprocess, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk, describe_offset, first_diff
import gen as G

def enc(sel, inp, out):
    p = subprocess.run(["./enc", sel, inp, out], capture_output=True, text=True)
    return p.stdout.strip()

def make_pair(base_name, base_data, N, L, suffix_kind, seed):
    """A = base_data[:N], B = base_data[:L] + suffixwheel."""
    assert len(base_data) >= N
    A = base_data[:N]
    prefix = base_data[:L]
    r = random.Random(seed)
    if suffix_kind == "rand":
        suffix = bytes(r.randrange(256) for _ in range(N-L))
    elif suffix_kind == "zeros":
        suffix = b'\x00' * (N-L)
    elif suffix_kind == "text":
        # different text seed
        suffix = G.gen_textlike(N-L, seed=seed)
    elif suffix_kind == "flip":
        # flip every byte of A's suffix
        suffix = bytes((b ^ 0xFF) & 0xFF for b in base_data[L:N])
    else:
        raise ValueError(suffix_kind)
    B = prefix + suffix
    assert len(A) == N and len(B) == N
    assert A[:L] == B[:L]
    # ensure suffix differs (at least first byte)
    assert A[L:] != B[L:], "suffix identical, choose different seed"
    a_path = f"caus_A_{base_name}_{N}_{L}_{suffix_kind}.bin"
    b_path = f"caus_B_{base_name}_{N}_{L}_{suffix_kind}.bin"
    open(a_path,'wb').write(A)
    open(b_path,'wb').write(B)
    return a_path, b_path

BASES = {
    "text": G.gen_textlike(200000, seed=2),
    "mut": G.gen_mut(200000, seed=1234),
    "tokenheavy": None,  # load from file
    "sparsemu": None,
}
# load tokenheavy/sparsemu base (same as before)
if os.path.exists("sweep_tokenheavy.bin"):
    BASES["tokenheavy"] = open("sweep_tokenheavy.bin",'rb').read()
else:
    # regenerate
    r = random.Random(99)
    tb = bytearray()
    while len(tb) < 200000:
        if len(tb) > 100 and r.random() < 0.8:
            d = r.randrange(1, min(len(tb), 500)); l = 9; src = len(tb)-d
            for i in range(l):
                if len(tb) >= 200000: break
                tb.append(tb[src+i])
        else:
            tb.append(r.randrange(256))
    BASES["tokenheavy"] = bytes(tb[:200000])
if os.path.exists("sweep_sparsemu.bin"):
    BASES["sparsemu"] = open("sweep_sparsemu.bin",'rb').read()
else:
    r2 = random.Random(7)
    sb = bytearray(r2.randrange(256) for _ in range(200000))
    for off in range(1000, 199000, 100):
        for i in range(9):
            sb[off+i] = sb[off-500+i]
    BASES["sparsemu"] = bytes(sb)

TESTS = [
    ("text", 200000, 100000, "rand", 999),
    ("text", 200000, 100000, "flip", 0),
    ("text", 200000, 50000, "rand", 1001),
    ("mut", 200000, 100000, "rand", 999),
    ("mut", 200000, 100000, "zeros", 0),
    ("mut", 200000, 50000, "rand", 1001),
    ("tokenheavy", 200000, 100000, "rand", 999),
    ("sparsemu", 200000, 100000, "rand", 999),
    ("text", 100000, 50000, "rand", 2002),
    ("mut", 100000, 50000, "rand", 2002),
]

SELS = ["e01","e05","e09","e00"]

for (bname, N, L, skind, seed) in TESTS:
    base = BASES[bname]
    a_path, b_path = make_pair(bname, base, N, L, skind, seed)
    for sel in SELS:
        a_enc = f"caus_Aenc_{sel}_{bname}_{N}_{L}_{skind}.lzmesh"
        b_enc = f"caus_Benc_{sel}_{bname}_{N}_{L}_{skind}.lzmesh"
        log_a = enc(sel, a_path, a_enc)
        log_b = enc(sel, b_path, b_enc)
        da = open(a_enc,'rb').read(); db = open(b_enc,'rb').read()
        blocks_a, ok_a, err_a = walk(da)
        blocks_b, ok_b, err_b = walk(db)
        if not ok_a or not ok_b:
            print(f"{bname} N={N} L={L} {skind} sel=0x{sel} WALKFAIL a:{err_a} b:{err_b}")
            continue
        ds_a = [b.get("decoded_size",0) for b in blocks_a if b["type"]!="END"]
        ds_b = [b.get("decoded_size",0) for b in blocks_b if b["type"]!="END"]
        # K: leading A-blocks fully within shared prefix L
        cum = 0; K = 0
        for d in ds_a:
            if cum + d <= L:
                cum += d; K += 1
            else:
                break
        lens_a = [b["len"] for b in blocks_a if b["type"]!="END"]
        kend = sum(lens_a[:K]) if K>0 else 0
        if K == 0:
            kident = "N/A(K=0)"
        else:
            if len(da) < kend or len(db) < kend:
                kident = f"SHORT lena={len(da)} lenb={len(db)} kend={kend}"
            else:
                kident = "YES" if da[:kend] == db[:kend] else "NO"
        fd = first_diff(da, db)
        if fd == -1:
            fd_field = "IDENTICAL"
            ctx = ""
        else:
            fa = describe_offset(blocks_a, da, fd) if fd < len(da) else "beyond-A"
            fb = describe_offset(blocks_b, db, fd) if fd < len(db) else "beyond-B"
            fd_field = f"A:{fa} | B:{fb}"
            a0 = max(0, fd-4)
            ctx_a = da[a0:min(len(da),fd+8)].hex() if fd < len(da) else "(beyond-A)"
            ctx_b = db[a0:min(len(db),fd+8)].hex() if fd < len(db) else "(beyond-B)"
            ctx = f"a={ctx_a} b={ctx_b}"
        print(f"{bname} N={N} L={L} {skind} sel=0x{sel} K={K} kend={kend} Kident={kident} fd={fd} ds_a={ds_a} ds_b={ds_b} out_a={len(da)} out_b={len(db)} | {fd_field} | {ctx}")
