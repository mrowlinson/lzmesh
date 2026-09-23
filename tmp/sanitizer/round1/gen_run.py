#!/usr/bin/env python3
"""SANITIZER-R1 corpus: synthesize R10-class + R6-E1 + valids + edges, run ASan DUT.
Black-box: drives build/port_cli only. 0-crash bar: any signal/abort/sanitizer
stderr on ANY cell is a finding (exit 0=ok / 10=refuse are the only legal exits).
"""
import os, subprocess, sys, hashlib

R = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/sanitizer/round1"
CLI = f"{R}/build/port_cli"
RAW = f"{R}/corpus/raw"; STM = f"{R}/corpus/stream"; MUT = f"{R}/corpus/mut"
for d in (RAW, STM, MUT): os.makedirs(d, exist_ok=True)
SELS = ["e00", "e01", "e05", "e09"]
ENV = {"DECODE_SIZE": "70000",
       "ASAN_OPTIONS": "abort_on_error=1",
       "UBSAN_OPTIONS": "print_stacktrace=1:halt_on_error=1"}

def run_cli(args, data, env_extra=None, timeout=30):
    env = dict(os.environ)
    env.update(ENV); env.update(env_extra or {})
    try:
        p = subprocess.run([CLI] + args, input=data, capture_output=True, timeout=timeout, env=env)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return "TIMEOUT", b"", b"TIMEOUT"

def is_san_hit(rc, err):
    e = err.decode("utf-8", "replace") if isinstance(err, bytes) else str(err)
    keys = ("AddressSanitizer", "runtime error", "SUMMARY:", "SEGV", "heap-buffer-overflow",
            "stack-buffer-overflow", "global-buffer-overflow", "heap-use-after-free",
            "undefined-behavior", "UBSan")
    return any(k in e for k in keys) or rc not in (0, 10, "TIMEOUT") or rc == "TIMEOUT"

# ---------- textures (synthesized from allowed shape descriptions) ----------
def xorshift(n, seed):
    x = seed or 0x12345678; out = bytearray()
    for _ in range(n):
        x ^= (x << 13) & 0xFFFFFFFF; x ^= x >> 17; x ^= (x << 5) & 0xFFFFFFFF
        out.append((x >> 9) & 0xFF)
    return bytes(out)

def tex(name, n, seed=1):
    if name == "zeros": return bytes(n)
    if name == "sparse":
        b = bytearray(n)
        for i in range(0, n, 17): b[i] = (i * 31 + seed) & 0xFF
        if n: b[n - 1] = 0x5A
        return bytes(b)
    if name.startswith("period"):
        p = int(name[6:]); return bytes((i % p) * 17 % 256 for i in range(n))
    if name == "alphabet": return bytes((i % 26) + 65 for i in range(n))
    if name == "runs":
        b = bytearray(); v = 0x41; i = 0
        while len(b) < n:
            ln = min(1 + (i % 5), n - len(b)); b += bytes([v]) * ln
            v = 0x41 + ((i * 7 + seed) % 26); i += 1
        return bytes(b)
    if name == "textlike": return xorshift(n, seed)
    raise ValueError(name)

EDGE_SIZES = [0, 1, 2, 21, 22, 24, 25]
R10_SIZES = [31, 32, 33, 64, 65, 100, 127, 128, 129, 255, 256, 257, 512, 513]
BIG = [("zeros", 4096), ("zeros", 16384), ("zeros", 62880), ("zeros", 62881),
       ("zeros", 65536), ("sparse", 4096), ("period8", 4096)]

valids = []   # (name, raw, sel, stream or None)
findings = []
stats = {"enc_ok": 0, "enc_ref": 0, "enc_bad": 0, "dec_ok": 0, "dec_ref": 0,
         "dec_bad": 0, "rt_mismatch": 0}

def enc_cell(name, raw, sel):
    rc, out, err = run_cli(["enc", sel], raw)
    if is_san_hit(rc, err):
        findings.append((f"ENC {name} {sel}", rc, err[:2000].decode("utf-8", "replace")))
        stats["enc_bad"] += 1; return None
    if rc == 0: stats["enc_ok"] += 1
    else: stats["enc_ref"] += 1
    fn = f"{name}.{sel}.bin"
    open(f"{RAW}/{fn}.raw", "wb").write(raw)
    open(f"{STM}/{fn}", "wb").write(out)
    return out

def dec_cell(tag, stream, expect_raw=None, env_extra=None):
    rc, out, err = run_cli(["dec", "e05"], stream, env_extra)
    if is_san_hit(rc, err):
        findings.append((tag, rc, err[:2000].decode("utf-8", "replace")))
        stats["dec_bad"] += 1; return rc, out
    if rc == 0:
        stats["dec_ok"] += 1
        if expect_raw is not None and out != expect_raw:
            stats["rt_mismatch"] += 1
            findings.append((tag + " ROUNDTRIP-MISMATCH", rc,
                             f"got {len(out)}B want {len(expect_raw)}B"))
    else:
        stats["dec_ref"] += 1
    return rc, out

# ---------- phase A: valids ----------
plan = []
for s in EDGE_SIZES:
    for t in ("zeros", "sparse", "period7", "alphabet"): plan.append((t, s))
for s in R10_SIZES:
    for t in ("sparse", "period8", "alphabet"): plan.append((t, s))
plan += BIG
plan += [("runs", 24), ("zeros", 43), ("runs", 43)]  # R6 E1 floor shapes
for (t, n) in plan:
    raw = tex(t, n)
    for sel in SELS:
        name = f"{t}-n{n:06d}"
        stm = enc_cell(name, raw, sel)
        valids.append((name, raw, sel, stm))
        if stm is not None:
            dec_cell(f"DEC-VALID {name} {sel}", stm, expect_raw=raw,
                     env_extra={"DECODE_SIZE": str(n + 1024)})
# no-env walk-path subset (small streams only)
for (name, raw, sel, stm) in valids[::7]:
    if stm is not None and len(stm) < 2000:
        e = dict(ENV); e.pop("DECODE_SIZE", None); env_save = dict(ENV); ENV.clear(); ENV.update(e)
        dec_cell(f"DEC-VALID-NOENV {name} {sel}", stm, expect_raw=raw)
        ENV.clear(); ENV.update(env_save)

# ---------- phase B: mutants (R10 op mix) ----------
import random
def mutate(op, data, rng):
    d = bytearray(data)
    if op == "append_garbage":
        return bytes(d) + bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64)))
    if op == "dup_concat": return bytes(d) + bytes(d)
    if not d: return b"\x00"
    if op == "byte1":
        d[rng.randrange(len(d))] = rng.randrange(256)
    elif op == "swap2" and len(d) >= 2:
        i = rng.randrange(len(d) - 1); d[i], d[i+1] = d[i+1], d[i]
    elif op == "bit1":
        i = rng.randrange(len(d)); d[i] ^= 1 << rng.randrange(8)
    elif op == "bit3":
        for _ in range(3):
            i = rng.randrange(len(d)); d[i] ^= 1 << rng.randrange(8)
    elif op == "byte4":
        for _ in range(min(4, len(d))):
            d[rng.randrange(len(d))] = rng.randrange(256)
    elif op == "splice_ins":
        i = rng.randrange(len(d)); ins = bytes(rng.randrange(256) for _ in range(1 + rng.randrange(16)))
        d = d[:i] + bytearray(ins) + d[i:]
    return bytes(d)

OPS = ["append_garbage", "dup_concat", "byte1", "swap2", "bit1", "bit3", "byte4", "splice_ins"]
bases = [v for v in valids if v[3] and 20 <= len(v[3]) <= 600]
rng = random.Random(0x5EED)
pick = []
persel = {}
for v in bases:
    persel.setdefault(v[2], []).append(v)
for sel in SELS:
    pick += persel.get(sel, [])[:12]
for (name, raw, sel, stm) in pick:
    for op in OPS:
        for rep in range(2):
            m = mutate(op, stm, rng)
            fn = f"{name}.{sel}.{op}.{rep}.bin"
            open(f"{MUT}/{fn}", "wb").write(m)
            dec_cell(f"DEC-MUT {fn} baselen={len(stm)}", m)

# ---------- phase C: truncations + garbage ----------
for (name, raw, sel, stm) in pick:
    for k in (0, 1, 2, 5, 7, 8, 9, 10, 15, 20, max(0, len(stm) - 1)):
        if k <= len(stm):
            dec_cell(f"DEC-TRUNC {name}.{sel} cut={k}/{len(stm)}", stm[:k])
for ln in (0, 1, 7, 8, 27, 100, 1000):
    dec_cell(f"DEC-GARBAGE zeros-{ln}", bytes(ln))
    dec_cell(f"DEC-GARBAGE ff-{ln}", bytes([0xFF]) * ln)
    dec_cell(f"DEC-GARBAGE rand-{ln}", xorshift(ln, 99))

print("STATS:", stats)
print("FINDINGS:", len(findings))
for (tag, rc, err) in findings[:40]:
    print(f"--- {tag} rc={rc}\n{err[:1500]}")
sys.exit(0)
