#!/usr/bin/env python3
"""divrun2.py — R2 driver: 42 cells x 4 levels. Own generators from PREDICTIONS-R2.md.
Writes runs2.log + cells2/enc2/dec2 under tmp/lvldiv/.
"""
import os
import random
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv"
HARNESS = os.path.join(ROOT, "divprobe2")
CELLS_DIR = os.path.join(ROOT, "cells2")
ENC_DIR = os.path.join(ROOT, "enc2")
DEC_DIR = os.path.join(ROOT, "dec2")
RUNS = os.path.join(ROOT, "runs2.log")

LEVELS = [0xE00, 0xE01, 0xE05, 0xE09]
LEVEL_NAMES = {0xE00: "E00", 0xE01: "E01", 0xE05: "E05", 0xE09: "E09"}

def fnv1a64(b):
    h = 0xcbf29ce484222325
    for x in b:
        h ^= x
        h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

def fnv_hex(b):
    return f"{fnv1a64(b):016x}"

def rnd_full(n, seed):
    r = random.Random(seed)
    return bytes(r.randrange(256) for _ in range(n))

def rnd_alpha(n, seed, pop):
    r = random.Random(seed)
    return bytes(pop[r.randrange(len(pop))] for _ in range(n))

def copy_from(buf, pos, dist, length):
    for i in range(length):
        buf[pos + i] = buf[pos - dist + i]

def make_fork(base_len, lit_len, p_len, p_dist, q_len, q_dist, seed, total_len, tail_seed=9999):
    buf = bytearray(total_len)
    base = rnd_full(base_len, seed)
    buf[0:base_len] = base
    lit = rnd_full(lit_len, seed + 100000)
    buf[base_len:base_len+lit_len] = lit
    p = base_len + lit_len
    q = p + 1
    p_src = p - p_dist
    q_src = q - q_dist
    assert p_src >= 0, f"p_src neg {p_src}"
    assert q_src >= 0, f"q_src neg {q_src}"
    overlap = min(p_len - 1, q_len) if p_len >= 1 else 0
    if overlap < 0:
        overlap = 0
    for i in range(overlap):
        si = q_src + i
        di_src = p_src + 1 + i
        if si < p and di_src < p:
            buf[si] = buf[di_src]
    assert p + p_len <= total_len, f"p probe OOB {p}+{p_len} > {total_len}"
    for i in range(p_len):
        buf[p + i] = buf[p_src + i]
    assert q + q_len <= total_len, f"q probe OOB {q}+{q_len} > {total_len}"
    for i in range(q_len):
        buf[q + i] = buf[q_src + i]
    probe_end = max(p + p_len, q + q_len)
    if probe_end < total_len:
        tail = rnd_full(total_len - probe_end, tail_seed)
        buf[probe_end:total_len] = tail
        if p + p_len >= q + q_len:
            if p_src + p_len < len(buf) and buf[probe_end] == buf[p_src + p_len]:
                buf[probe_end] ^= 1
        else:
            if q_src + q_len < len(buf) and buf[probe_end] == buf[q_src + q_len]:
                buf[probe_end] ^= 1
    return bytes(buf)

def g_RD_C06():
    return make_fork(400, 110, 11, 500, 16, 100, 6, 640, tail_seed=6001)

def g_RD_R02():
    n = 672
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 2)
    pos = 64
    idx = 0
    while pos + 32 <= n:
        d = 16 if idx % 2 == 0 else 32
        copy_from(buf, pos, d, 32)
        pos += 32
        idx += 1
    if pos < n:
        buf[pos:n] = rnd_full(n - pos, 2002)
    return bytes(buf)

def g_RD_R03():
    n = 576
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 3)
    pos = 64
    ds = [16, 32, 48, 64]
    idx = 0
    while pos + 32 <= n:
        copy_from(buf, pos, ds[idx % 4], 32)
        pos += 32
        idx += 1
    if pos < n:
        buf[pos:n] = rnd_full(n - pos, 3002)
    return bytes(buf)

def g_RD_R05():
    n = 584
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 50)
    pos = 64
    for i in range(8):
        buf[pos:pos+32] = rnd_full(32, 5000 + i)
        pos += 32
        copy_from(buf, pos, 32, 32)
        pos += 32
    buf[pos:n] = rnd_full(n - pos, 5099)
    return bytes(buf)

def g_RD_R10():
    n = 1568
    buf = bytearray(n)
    buf[0:128] = rnd_full(128, 10)
    pos = 128
    for i in range(10):
        for k in range(2):
            d = 16 if (i * 2 + k) % 2 == 0 else 32
            copy_from(buf, pos, d, 32)
            pos += 32
    for i in range(5):
        buf[pos:pos+64] = rnd_full(64, 10000 + i)
        pos += 64
    for i in range(7):
        copy_from(buf, pos, 64, 64)
        pos += 64
    buf[pos:n] = rnd_full(n - pos, 10999)
    return bytes(buf)

def g_RD_T03():
    return make_fork(340, 61, 39, 256, 45, 100, 30, 622, tail_seed=3001)

def g_RD_LIT08():
    return rnd_alpha(1024, 8, b'ABCD')

def g_SH_R02_1():
    n = 192
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 21)
    pos = 64
    idx = 0
    while pos + 32 <= n:
        d = 16 if idx % 2 == 0 else 32
        copy_from(buf, pos, d, 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_SH_R02_2():
    n = 128
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 22)
    copy_from(buf, 64, 16, 32)
    copy_from(buf, 96, 32, 32)
    return bytes(buf)

def g_SH_R02_0():
    n = 128
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 220)
    copy_from(buf, 64, 16, 32)
    copy_from(buf, 96, 16, 32)
    return bytes(buf)

def g_SH_R03_1():
    n = 192
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 31)
    pos = 64
    idx = 0
    while pos + 32 <= n:
        d = 16 if idx % 2 == 0 else 32
        copy_from(buf, pos, d, 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_SH_R03_2():
    n = 256
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 32)
    pos = 64
    ds = [16, 32, 48, 64]
    idx = 0
    while pos + 32 <= n:
        copy_from(buf, pos, ds[idx % 4], 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_SH_R03_0():
    n = 192
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 320)
    pos = 64
    while pos + 32 <= n:
        copy_from(buf, pos, 32, 32)
        pos += 32
    return bytes(buf)

def g_SH_R10_1():
    n = 512
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 101)
    pos = 64
    for i in range(4):
        for k in range(2):
            d = 16 if (i * 2 + k) % 2 == 0 else 32
            copy_from(buf, pos, d, 32)
            pos += 32
    for i in range(2):
        buf[pos:pos+64] = rnd_full(64, 10100 + i)
        pos += 64
    copy_from(buf, pos, 64, 64)
    pos += 64
    return bytes(buf)

def g_SH_R10_0():
    n = 512
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 100)
    pos = 64
    while pos + 64 <= n:
        copy_from(buf, pos, 32, 64)
        pos += 64
    return bytes(buf)

def g_SH_R10_2():
    n = 256
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 102)
    pos = 64
    for i in range(3):
        copy_from(buf, pos, 16 if i % 2 == 0 else 32, 64)
        pos += 64
    return bytes(buf)

def g_SH_T03_1():
    return make_fork(200, 60, 20, 200, 25, 100, 311, 400, tail_seed=3111)

def g_SH_T03_2():
    return make_fork(200, 60, 20, 100, 21, 100, 312, 400, tail_seed=3121)

def g_SH_T03_3():
    return make_fork(120, 30, 39, 120, 45, 80, 313, 300, tail_seed=3131)

def g_SH_T03_4():
    return make_fork(250, 60, 50, 256, 60, 100, 314, 500, tail_seed=3141)

def g_SH_C06_1():
    return make_fork(200, 20, 10, 200, 16, 100, 61, 300, tail_seed=6111)

def g_SH_C06_2():
    n = 300
    buf = bytearray(n)
    buf[0:200] = rnd_full(200, 62)
    buf[200:260] = rnd_full(60, 6201)
    copy_from(buf, 260, 100, 20)
    buf[280:n] = rnd_full(n - 280, 6202)
    if buf[280] == buf[180]:
        buf[280] ^= 1
    return bytes(buf)

def g_SH_C06_0():
    return make_fork(200, 20, 20, 200, 20, 100, 60, 300, tail_seed=6011)

def g_SH_R05_1():
    n = 200
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 51)
    buf[64:128] = rnd_full(64, 5101)
    copy_from(buf, 128, 32, 32)
    buf[160:n] = rnd_full(n - 160, 5102)
    return bytes(buf)

def g_SH_R05_2():
    n = 400
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 52)
    pos = 64
    for i in range(4):
        buf[pos:pos+48] = rnd_full(48, 5200 + i)
        pos += 48
        copy_from(buf, pos, 32, 32)
        pos += 32
    buf[pos:n] = rnd_full(n - pos, 5299)
    return bytes(buf)

def g_SH_R05_0():
    return rnd_full(200, 520)

def g_SH_LIT_1():
    return rnd_alpha(512, 81, b'ABCD')

def g_SH_LIT_2():
    return rnd_alpha(512, 82, b'AB')

def g_SH_LIT_3():
    return rnd_alpha(1024, 83, b'ABCDEFGH')

def g_FD_REP0():
    n = 672
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 400)
    pos = 64
    while pos + 32 <= n:
        copy_from(buf, pos, 16, 32)
        pos += 32
    return bytes(buf)

def g_FD_REP1():
    n = 672
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 40)
    pos = 64
    idx = 0
    while pos + 32 <= n:
        d = 16 if idx % 2 == 0 else 32
        copy_from(buf, pos, d, 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_FD_REP2():
    n = 672
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 42)
    pos = 64
    ds = [16, 32, 48]
    idx = 0
    while pos + 32 <= n:
        copy_from(buf, pos, ds[idx % 3], 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_FD_REP3():
    n = 672
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 43)
    pos = 64
    ds = [16, 32, 48, 64]
    idx = 0
    while pos + 32 <= n:
        copy_from(buf, pos, ds[idx % 4], 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_FD_NEW():
    n = 672
    buf = bytearray(n)
    buf[0:64] = rnd_full(64, 44)
    pos = 64
    idx = 0
    while pos + 32 <= n:
        d = 64 + idx * 32
        assert d <= pos, f"d {d} > pos {pos}"
        copy_from(buf, pos, d, 32)
        pos += 32
        idx += 1
    return bytes(buf)

def g_CH_20_20():
    return make_fork(200, 60, 20, 200, 20, 100, 700, 400, tail_seed=7001)

def g_CH_20_21():
    return make_fork(200, 60, 20, 200, 21, 100, 701, 400, tail_seed=7011)

def g_CH_20_25():
    # FIX R2: base 300 total 500 (was 200/400, q_src neg). fork same lens/D.
    return make_fork(300, 60, 20, 100, 25, 300, 702, 500, tail_seed=7021)

def g_CH_20_26():
    # FIX R2: base 300 total 500 (was 200/400, p_src neg).
    return make_fork(300, 60, 20, 300, 26, 100, 703, 500, tail_seed=7031)

def g_CH_20_28():
    # FIX R2: base 300 total 500 (was 200/400, p_src neg).
    return make_fork(300, 60, 20, 300, 28, 100, 704, 500, tail_seed=7041)

def g_L9_A4_2048():
    return rnd_alpha(2048, 90, b'ABCD')

def g_L9_A2_1024():
    return rnd_alpha(1024, 91, b'AB')

def g_L0_CTRL():
    return rnd_full(64, 0)

CELLS_LIST = [
    ("RD-C06", g_RD_C06),
    ("RD-R02", g_RD_R02),
    ("RD-R03", g_RD_R03),
    ("RD-R05", g_RD_R05),
    ("RD-R10", g_RD_R10),
    ("RD-T03", g_RD_T03),
    ("RD-LIT08", g_RD_LIT08),
    ("SH-R02-1", g_SH_R02_1),
    ("SH-R02-2", g_SH_R02_2),
    ("SH-R02-0", g_SH_R02_0),
    ("SH-R03-1", g_SH_R03_1),
    ("SH-R03-2", g_SH_R03_2),
    ("SH-R03-0", g_SH_R03_0),
    ("SH-R10-1", g_SH_R10_1),
    ("SH-R10-0", g_SH_R10_0),
    ("SH-R10-2", g_SH_R10_2),
    ("SH-T03-1", g_SH_T03_1),
    ("SH-T03-2", g_SH_T03_2),
    ("SH-T03-3", g_SH_T03_3),
    ("SH-T03-4", g_SH_T03_4),
    ("SH-C06-1", g_SH_C06_1),
    ("SH-C06-2", g_SH_C06_2),
    ("SH-C06-0", g_SH_C06_0),
    ("SH-R05-1", g_SH_R05_1),
    ("SH-R05-2", g_SH_R05_2),
    ("SH-R05-0", g_SH_R05_0),
    ("SH-LIT-1", g_SH_LIT_1),
    ("SH-LIT-2", g_SH_LIT_2),
    ("SH-LIT-3", g_SH_LIT_3),
    ("FD-REP0", g_FD_REP0),
    ("FD-REP1", g_FD_REP1),
    ("FD-REP2", g_FD_REP2),
    ("FD-REP3", g_FD_REP3),
    ("FD-NEW", g_FD_NEW),
    ("CH-20-20", g_CH_20_20),
    ("CH-20-21", g_CH_20_21),
    ("CH-20-25", g_CH_20_25),
    ("CH-20-26", g_CH_20_26),
    ("CH-20-28", g_CH_20_28),
    ("L9-A4-2048", g_L9_A4_2048),
    ("L9-A2-1024", g_L9_A2_1024),
    ("L0-CTRL", g_L0_CTRL),
]

def run_one(cell_id, level, in_bytes):
    in_path = os.path.join(CELLS_DIR, f"{cell_id}.bin")
    enc_path = os.path.join(ENC_DIR, f"{cell_id}.{LEVEL_NAMES[level]}.enc")
    dec_path = os.path.join(DEC_DIR, f"{cell_id}.{LEVEL_NAMES[level]}.dec")
    if not os.path.exists(in_path):
        open(in_path, 'wb').write(in_bytes)
    cmd = [HARNESS, "enc", f"{level:x}", in_path, enc_path, dec_path]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return {"err": f"harness rc={p.returncode} out={p.stdout} err={p.stderr}"}
    try:
        parts = dict(kv.split('=') for kv in p.stdout.strip().split())
        enc_len = int(parts['enc'])
        dec_len = int(parts['dec'])
        mok = int(parts['mok'])
    except Exception as e:
        return {"err": f"parse fail {p.stdout!r} {e}"}
    fnv_in = fnv_hex(in_bytes)
    if enc_len > 0:
        enc_bytes = open(enc_path, 'rb').read()
        fnv_enc = fnv_hex(enc_bytes)
    else:
        fnv_enc = "0" * 16
    if dec_len > 0:
        dec_bytes = open(dec_path, 'rb').read()
        fnv_dec = fnv_hex(dec_bytes)
    else:
        if len(in_bytes) == 0:
            fnv_dec = fnv_hex(b'')
        else:
            try:
                dec_bytes = open(dec_path, 'rb').read()
                fnv_dec = fnv_hex(dec_bytes) if len(dec_bytes) else "0" * 16
            except FileNotFoundError:
                fnv_dec = "0" * 16
    return {"enc": enc_len, "dec": dec_len, "mok": mok, "fnv_in": fnv_in, "fnv_enc": fnv_enc, "fnv_dec": fnv_dec}

def main():
    import sys
    os.makedirs(CELLS_DIR, exist_ok=True)
    os.makedirs(ENC_DIR, exist_ok=True)
    os.makedirs(DEC_DIR, exist_ok=True)
    assert len(CELLS_LIST) == 42, f"count {len(CELLS_LIST)} != 42"
    only = sys.argv[1] if len(sys.argv) > 1 else None
    mode = 'w' if only is None else 'a'
    # if filtering, don't truncate; else fresh
    with open(RUNS, mode) as log:
        if only is None:
            log.write("# cell level in enc dec mok fnv_in fnv_enc fnv_dec\n")
        for cid, gen in CELLS_LIST:
            if only is not None and cid != only:
                continue
            try:
                ib = gen()
            except Exception as e:
                log.write(f"{cid} GENFAIL 0 0 0 0 - - - # {e}\n")
                print(f"{cid} GENFAIL {e}", flush=True)
                continue
            for lv in LEVELS:
                r = run_one(cid, lv, ib)
                if "err" in r:
                    log.write(f"{cid} {LEVEL_NAMES[lv]} {len(ib)} ERR 0 0 - - - # {r['err']}\n")
                    print(f"{cid} {LEVEL_NAMES[lv]} ERR {r['err']}", flush=True)
                else:
                    log.write(f"{cid} {LEVEL_NAMES[lv]} {len(ib)} {r['enc']} {r['dec']} {r['mok']} {r['fnv_in']} {r['fnv_enc']} {r['fnv_dec']}\n")
                    print(f"{cid} {LEVEL_NAMES[lv]} in={len(ib)} enc={r['enc']} dec={r['dec']} mok={r['mok']} {r['fnv_enc'][:8]}", flush=True)
    print(f"wrote {RUNS}", flush=True)

if __name__ == '__main__':
    main()
