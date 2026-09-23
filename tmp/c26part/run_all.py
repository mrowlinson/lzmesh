#!/usr/bin/env python3
"""c26part driver: grids (a)-(e) vs local c26 dlopen harness. deterministic, no deps."""
import hashlib, os, subprocess, sys

H = os.path.dirname(os.path.abspath(__file__))
C26 = os.path.join(H, "c26")
LOG = os.path.join(H, "logs")
INP = os.path.join(H, "inputs")
os.makedirs(LOG, exist_ok=True)
os.makedirs(INP, exist_ok=True)

def xorshift(n, seed=0x12345678):
    x = seed; out = bytearray()
    for _ in range(n):
        x ^= (x << 13) & 0xFFFFFFFF; x ^= (x >> 17); x ^= (x << 5) & 0xFFFFFFFF
        out.append((x >> 9) & 0xFF)
    return bytes(out)

def text(n):
    s = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "
    rep = (n // len(s)) + 1
    return (s * rep)[:n]

INPUTS = [
    ("i00_empty", b""),
    ("i01_1B", b"A"),
    ("i02_2B", b"AB"),
    ("i03_run21", b"A" * 21),
    ("i04_run22", b"A" * 22),
    ("i05_run100", b"A" * 100),
    ("i06_run1000", b"A" * 1000),
    ("i07_A4096", b"A" * 4096),
    ("i08_AB4096", b"AB" * 2048),
    ("i09_rand4096", xorshift(4096)),
    ("i10_text5000", text(5000)),
    ("i11_mix100k", text(50000) + xorshift(50000, 0xDEADBEEF)),
]

for name, data in INPUTS:
    open(os.path.join(INP, name + ".bin"), "wb").write(data)

def run(cmd, **kw):
    p = subprocess.run(cmd, capture_output=True, text=True, **kw)
    return p.returncode, p.stdout.strip(), p.stderr.strip()

def call(mode, algo, dstcap, srcpath, tag):
    outp = os.path.join(LOG, tag + ".bin")
    rc, so, se = run([C26, mode, hex(algo), str(dstcap), srcpath, outp])
    assert rc == 0, f"harness fail {tag}: rc={rc} {se}"
    # parse ret= srclen= dstcap= dirty= head=
    kv = {}
    for tok in so.split():
        if "=" in tok:
            k, v = tok.split("=", 1); kv[k] = v
    raw = open(outp, "rb").read() if dstcap else b""
    return {"ret": int(kv["ret"]), "dirty": int(kv["dirty"]), "head": kv.get("head", ""),
            "raw": raw, "srclen": int(kv["srclen"])}

def sha(b): return hashlib.sha256(b).hexdigest()[:16]

logf = open(os.path.join(LOG, "ALL_RAW.log"), "w")
def emit(s):
    logf.write(s + "\n"); logf.flush()

# ---------- (a)+(b): encoder dst-fit cliff ----------
FIT = {}  # (algo,name) -> F
for algo in (0xE05, 0xE01):
    for name, data in INPUTS:
        srcp = os.path.join(INP, name + ".bin")
        big = len(data) + 64
        r = call("enc", algo, big, srcp, f"fit_{algo:x}_{name}")
        assert r["ret"] > 0, f"fit fail {algo:x} {name}"
        FIT[(algo, name)] = r["ret"]
        emit(f"FIT algo={algo:#x} {name} srclen={len(data)} F={r['ret']} dirty={r['dirty']} sha={sha(r['raw'][:r['ret']])} fullhex={r['raw'][:r['ret']].hex() if r['ret']<=80 else r['raw'][:80].hex()+'...'}")

emit("---- grid A E05 ----")
resA = {}
for name, data in INPUTS:
    F = FIT[(0xE05, name)]
    srcp = os.path.join(INP, name + ".bin")
    for dc in ([0] if True else []) + [F - 1, F, F + 1, F + 8]:
        if dc < 0: continue
        r = call("enc", 0xE05, dc, srcp, f"A_{name}_d{dc}")
        resA[(name, dc)] = r
        emit(f"A E05 {name} F={F} dst={dc} ret={r['ret']} dirty={r['dirty']} hex={r['raw'].hex() if dc<=96 else r['raw'][:96].hex()+'...'}")

emit("---- grid B E01 ----")
resB = {}
for name, data in INPUTS:
    F = FIT[(0xE01, name)]
    srcp = os.path.join(INP, name + ".bin")
    for dc in [0, F - 1, F, F + 1, F + 8]:
        if dc < 0: continue
        r = call("enc", 0xE01, dc, srcp, f"B_{name}_d{dc}")
        resB[(name, dc)] = r
        emit(f"B E01 {name} F={F} dst={dc} ret={r['ret']} dirty={r['dirty']} hex={r['raw'].hex() if dc<=96 else r['raw'][:96].hex()+'...'}")

# ---------- (c): truncated decode, dst == N ----------
emit("---- grid C trunc-dec ----")
for name in ("i06_run1000", "i08_AB4096", "i10_text5000"):
    data = dict(INPUTS)[name]
    N = len(data)
    # full stream at E05
    srcp = os.path.join(INP, name + ".bin")
    F = FIT[(0xE05, name)]
    full = open(os.path.join(LOG, f"fit_e05_{name}.bin"), "rb").read()[:F]
    open(os.path.join(LOG, f"C_{name}_full.bin"), "wb").write(full)
    # control full decode
    c0 = call("dec", 0xE05, N, os.path.join(LOG, f"C_{name}_full.bin"), f"C_{name}_T0")
    emit(f"C {name} N={N} F={F} T=0 dst=N ret={c0['ret']} dirty={c0['dirty']} match={c0['raw'][:c0['ret']]==data if c0['ret']==N else False}")
    cuts = sorted(set([t for t in [1, 2, 3, 4, 8, 12, 16, 32, F // 2, F - 1] if 0 < t < F]))
    for T in cuts:
        tp = os.path.join(LOG, f"C_{name}_cut{T}.bin")
        open(tp, "wb").write(full[:F - T])
        r = call("dec", 0xE05, N, tp, f"C_{name}_T{T}")
        pre = 0
        for a, b in zip(r["raw"][:r["ret"]], data):
            if a == b: pre += 1
            else: break
        emit(f"C {name} N={N} F={F} T={T} kept={F-T} dst=N ret={r['ret']} dirty={r['dirty']} prefix_ok={pre}")

# ---------- (d): empty ----------
emit("---- grid D empty ----")
ep = os.path.join(INP, "i00_empty.bin")
for algo in (0xE05, 0xE01, 0xE00, 0xE09):
    for dc in (0, 1, 2, 8):
        r = call("enc", algo, dc, ep, f"D_enc_{algo:x}_d{dc}")
        emit(f"D enc algo={algo:#x} dst={dc} ret={r['ret']} dirty={r['dirty']} hex={r['raw'].hex()}")
ffp = os.path.join(LOG, "D_ff.bin"); open(ffp, "wb").write(bytes([0xFF]))
for srcp, slabel in ((ep, "srclen0"), (ffp, "srcFF")):
    for dc in (0, 1, 2, 64):
        r = call("dec", 0xE05, dc, srcp, f"D_dec_{slabel}_d{dc}")
        emit(f"D dec {slabel} dst={dc} ret={r['ret']} dirty={r['dirty']} hex={r['raw'].hex()}")

# ---------- (e): single byte detail ----------
emit("---- grid E 1B ----")
op = os.path.join(INP, "i01_1B.bin")
for algo in (0xE05, 0xE01):
    F = FIT[(algo, "i01_1B")]
    for dc in [0, F - 1, F, F + 1, F + 8]:
        r = call("enc", algo, dc, op, f"E_enc_{algo:x}_d{dc}")
        emit(f"E enc algo={algo:#x} F={F} dst={dc} ret={r['ret']} dirty={r['dirty']} hex={r['raw'].hex()}")
s7 = os.path.join(LOG, "E_7B.bin")
open(s7, "wb").write(open(os.path.join(LOG, "fit_e05_i01_1B.bin"), "rb").read()[:FIT[(0xE05, "i01_1B")]])
for dc in (0, 1, 6, 7, 8):
    r = call("dec", 0xE05, dc, s7, f"E_dec_d{dc}")
    emit(f"E dec 7B-stream dst={dc} ret={r['ret']} dirty={r['dirty']} hex={r['raw'].hex()}")

logf.close()
print("grids done")
print("FIT E05:", {n: FIT[(0xE05, n)] for n, _ in INPUTS})
print("FIT E01:", {n: FIT[(0xE01, n)] for n, _ in INPUTS})
