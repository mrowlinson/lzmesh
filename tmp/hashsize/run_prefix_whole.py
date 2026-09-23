#!/usr/bin/env python3
"""run_prefix_whole.py — Exp1+2: prefix-vs-whole leading-block comparison.
For each (file, level): whole N=200k vs prefixes n in sweep.
Reports K (leading blocks fully within prefix), first-diff, field, D0s.
"""
import subprocess, os, sys, math, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk, describe_offset, first_diff

def hash_unclamped(n):
    return math.floor(math.log2(n+1)) + 5 if n >= 0 else -1

def hash_clamped(n, sel):
    u = hash_unclamped(n)
    if sel == "e09":
        return min(u, 21)
    elif sel in ("e01","e05"):
        return min(u, 18)
    elif sel == "e00":
        return None
    return u

def enc_file(sel, inp, out):
    p = subprocess.run(["./enc", sel, inp, out], capture_output=True, text=True)
    return p.stdout.strip(), p.returncode

def cum_ds(blocks):
    ds = [b.get("decoded_size",0) for b in blocks if b["type"]!="END"]
    c = []
    s = 0
    for d in ds:
        s += d
        c.append(s)
    return ds, c

FILES = ["F_text_200000.bin", "F_mut_200000.bin", "sweep_tokenheavy.bin", "sweep_sparsemu.bin"]
# ensure tokenheavy/sparsemu 200k exist (from d0sweep gen? regenerate deterministically)
import gen as G
import random
if not os.path.exists("sweep_tokenheavy.bin"):
    r = random.Random(99)
    tb = bytearray()
    while len(tb) < 200000:
        if len(tb) > 100 and r.random() < 0.8:
            d = r.randrange(1, min(len(tb), 500))
            l = 9
            src = len(tb)-d
            for i in range(l):
                if len(tb) >= 200000: break
                tb.append(tb[src+i])
        else:
            tb.append(r.randrange(256))
    open("sweep_tokenheavy.bin","wb").write(bytes(tb[:200000]))
    print("generated sweep_tokenheavy.bin")
if not os.path.exists("sweep_sparsemu.bin"):
    r2 = random.Random(7)
    sb = bytearray(r2.randrange(256) for _ in range(200000))
    for off in range(1000, 199000, 100):
        for i in range(9):
            sb[off+i] = sb[off-500+i]
    open("sweep_sparsemu.bin","wb").write(bytes(sb))
    print("generated sweep_sparsemu.bin")

SELS = ["e01","e05","e09","e00"]
SWEEP = [17000,20000,25000,30000,32000,32766,32767,32768,33000,35000,
         40000,50000,60000,65534,65535,65536,70000,80000,100000,
         120000,131070,131071,131072,150000,180000]
# add D0-adjacent for text (31973) and mut second-block boundary (76359)
SWEEP += [31972,31973,31974,76358,76359,76360,98323,98324,98325]
SWEEP = sorted(set(SWEEP))

for fname in FILES:
    whole_data = open(fname,'rb').read()
    N = len(whole_data)
    assert N == 200000, f"{fname} len {N}"
    for sel in SELS:
        # encode whole
        whole_enc_path = f"pw_whole_{sel}_{os.path.basename(fname)}.lzmesh"
        log_w, rc_w = enc_file(sel, fname, whole_enc_path)
        data_w = open(whole_enc_path,'rb').read()
        blocks_w, ok_w, err_w = walk(data_w)
        if not ok_w:
            print(f"{fname} sel=0x{sel} WHOLE WALKFAIL {err_w}")
            continue
        ds_w, cum_w = cum_ds(blocks_w)
        print(f"\n=== {fname} sel=0x{sel} N={N} out={len(data_w)} ds_w={ds_w} types={[b['type'] for b in blocks_w if b['type']!='END']} hashW_uncl={hash_unclamped(N)} hashW_cl={hash_clamped(N,sel)} ===")
        for n in SWEEP:
            if n >= N:
                continue
            # extract prefix
            pref_path = f"pw_pref_{n}.bin"
            # cache prefix files per fname? prefix content differs per fname, so include fname
            pref_path = f"pw_pref_{os.path.basename(fname)}_{n}.bin"
            if not os.path.exists(pref_path):
                open(pref_path,'wb').write(whole_data[:n])
            enc_path = f"pw_enc_{sel}_{os.path.basename(fname)}_{n}.lzmesh"
            log_p, rc_p = enc_file(sel, pref_path, enc_path)
            data_p = open(enc_path,'rb').read()
            blocks_p, ok_p, err_p = walk(data_p)
            if not ok_p:
                print(f"  n={n} WALKFAIL {err_p} log=[{log_p}]")
                continue
            ds_p, cum_p = cum_ds(blocks_p)
            # K: leading whole-blocks fully within prefix
            K = sum(1 for c in cum_w if c <= n)
            # first K blocks byte-identical? compare up to end of Kth whole-block
            if K == 0:
                kend_off = 0
            else:
                # end offset of Kth block in whole encoding = sum of first K block lens
                lens_w = [b["len"] for b in blocks_w if b["type"]!="END"]
                kend_off = sum(lens_w[:K])
            # first diff overall
            fd = first_diff(data_p, data_w)
            # first K blocks identical? fd should be >= kend_off (or -1 if fully identical, but lens differ so fd will be at min len or diff)
            # Actually if prefix encoding is shorter, fd could be min len (== len_p) which may be < kend_off? Need to check.
            # Better: compare first kend_off bytes directly
            if kend_off == 0:
                k_ident = "N/A(K=0)"
            else:
                # need both encodings to have at least kend_off bytes
                if len(data_p) < kend_off or len(data_w) < kend_off:
                    k_ident = f"SHORT len_p={len(data_p)} len_w={len(data_w)} kend={kend_off}"
                else:
                    k_ident = "YES" if data_p[:kend_off] == data_w[:kend_off] else "NO"
            # map fd to field
            if fd == -1:
                fd_field = "IDENTICAL"
                ctx = ""
            else:
                # map using whole blocks if fd < len(data_w), else prefix blocks
                try:
                    fd_field_w = describe_offset(blocks_w, data_w, fd) if fd < len(data_w) else "beyond-whole"
                except Exception as e:
                    fd_field_w = f"mapfail {e}"
                try:
                    fd_field_p = describe_offset(blocks_p, data_p, fd) if fd < len(data_p) else "beyond-pref"
                except Exception as e:
                    fd_field_p = f"mapfail {e}"
                fd_field = f"W:{fd_field_w} | P:{fd_field_p}"
                # context hex
                a0 = max(0, fd-4); a1 = min(len(data_p), fd+8); b1 = min(len(data_w), fd+8)
                ctx_p = data_p[a0:a1].hex() if fd < len(data_p) else "(beyond-pref)"
                ctx_w = data_w[a0:b1].hex() if fd < len(data_w) else "(beyond-whole)"
                ctx = f"p[{a0}:{a1}]={ctx_p} w[{a0}:{b1}]={ctx_w}"
            hu_n = hash_unclamped(n); hc_n = hash_clamped(n, sel)
            hu_W = hash_unclamped(N); hc_W = hash_clamped(N, sel)
            same_cl = (hc_n == hc_W)
            print(f"  n={n:6d} hu={hu_n:2d}->{hu_W:2d} hc={hc_n}->{hc_W} same_cl={int(same_cl) if hc_n is not None else 'NA'} K={K} kend={kend_off} D0p={ds_p[0] if ds_p else -1} D0w={ds_w[0] if ds_w else -1} D0eq={int((ds_p[0]==ds_w[0]) if ds_p and ds_w else 0)} fd={fd} Kident={k_ident} | {fd_field} | {ctx} | ds_p={ds_p} out_p={len(data_p)}")
