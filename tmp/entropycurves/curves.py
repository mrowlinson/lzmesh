#!/usr/bin/env python3
"""Entropy-curve measurement vs live host codec. Own code, scratch dir only.
Generates fixed-seed random-alphabet inputs (>=64KB), encodes each through
LZMESH(0xE05)/LZFSE(0x801)/ZLIB(0x205) via ./enc, computes zero-order entropy
excess ratios, tracking deltas, text anchor. Writes curves.csv + CURVES.md.
"""
import collections, csv, hashlib, math, os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "enc")
INDIR = os.path.join(HERE, "inputs")
OUTDIR = os.path.join(HERE, "encout")
CSV_PATH = os.path.join(HERE, "curves.csv")
MD_PATH = os.path.join(HERE, "CURVES.md")

SEED = 20260916
SEED2 = 20260917
N64 = 65536
CODECS = [("LZMESH", "0xE05"), ("LZFSE", "0x801"), ("ZLIB", "0x205")]
ALPHABETS = [2, 4, 8, 16, 32, 64, 128, 256]

os.makedirs(INDIR, exist_ok=True)
os.makedirs(OUTDIR, exist_ok=True)

def gen_random_alphabet(path, alphabet, n, seed):
    rng = random.Random(seed)
    # byte value = uniform int in [0, alphabet)
    data = bytes(rng.randrange(alphabet) for _ in range(n))
    with open(path, "wb") as f:
        f.write(data)
    return data

def empirical_entropy(data):
    n = len(data)
    c = collections.Counter(data)
    h = 0.0
    for k, v in c.items():
        p = v / n
        h -= p * math.log2(p)
    return h, len(c)

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()

def run_enc(algo, in_path, out_path):
    p = subprocess.run([ENC, algo, in_path, out_path],
                       capture_output=True, text=True, cwd=HERE)
    line = (p.stdout.strip().splitlines() or [""])[0]
    kv = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            kv[k] = v
    return {
        "algo": kv.get("algo", ""),
        "src": int(kv.get("src", "-1")),
        "enc": int(kv.get("enc", "-1")),
        "dec": int(kv.get("dec", "-1")),
        "match": int(kv.get("match", "-1")),
        "enc_scratch": kv.get("enc_scratch", "?"),
        "dec_scratch": kv.get("dec_scratch", "?"),
        "rc": p.returncode,
        "raw": line,
        "stderr": p.stderr.strip()[:200],
    }

TEXT_PARA = (
    "The codec compresses blocks of bytes by finding repeated matches and coding the remaining "
    "literals with a length-limited entropy coder. Each block carries its own tables, so decoding "
    "starts fresh at every boundary except for the recent match distances. Short experiments beat "
    "long theories: feed the encoder crafted inputs, measure every byte, and let the numbers argue. "
)

WORDLIST = ("codec block match literal distance token entropy huffman length window scratch "
            "stream header footer lane symbol table encode decode apple silicon macos runtime "
            "cache probe cursor cumprt bit byte offset count flag mode raw repeat").split()

def gen_text_repeat(path, n):
    blob = (TEXT_PARA * ((n // len(TEXT_PARA)) + 1))[:n].encode()
    with open(path, "wb") as f:
        f.write(blob)
    return blob

def gen_text_words(path, n, seed):
    rng = random.Random(seed)
    words = []
    total = 0
    while total < n:
        w = rng.choice(WORDLIST)
        words.append(w)
        total += len(w) + 1
    blob = (" ".join(words) + " ")[:n].encode()
    with open(path, "wb") as f:
        f.write(blob)
    return blob

rows = []
def measure(dataset, in_path, data, alphabet_or_tag, seed, codecs=CODECS, determinism_codec="0xE05"):
    H, distinct = empirical_entropy(data)
    n = len(data)
    ideal_emp = H * n / 8.0
    if isinstance(alphabet_or_tag, int):
        A = alphabet_or_tag
        ideal_theory = n * math.log2(A) / 8.0
        alpha_str = str(A)
    else:
        ideal_theory = float("nan")
        alpha_str = alphabet_or_tag
    for cname, algo in codecs:
        out = os.path.join(OUTDIR, f"{dataset}.{cname}.bin")
        r = run_enc(algo, in_path, out)
        enc = r["enc"]
        ratio_emp = enc / ideal_emp if ideal_emp > 0 else float("nan")
        excess_emp = (ratio_emp - 1.0) * 100.0 if ideal_emp > 0 else float("nan")
        ratio_th = enc / ideal_theory if ideal_theory and not math.isnan(ideal_theory) else float("nan")
        bps = enc * 8.0 / n if n else float("nan")
        digest = sha256_file(out) if enc > 0 and os.path.exists(out) else "-"
        det = ""
        if algo == determinism_codec:
            out2 = out + ".det2"
            r2 = run_enc(algo, in_path, out2)
            d2 = sha256_file(out2) if r2["enc"] > 0 and os.path.exists(out2) else "-"
            det = "IDENTICAL" if (d2 == digest and r2["enc"] == enc) else f"MISMATCH({digest[:12]} vs {d2[:12]})"
            if os.path.exists(out2):
                os.remove(out2)
            r["det"] = det
        rows.append({
            "dataset": dataset, "alphabet": alpha_str, "N": n, "seed": seed,
            "codec": cname, "algo": algo, "enc": enc, "dec": r["dec"],
            "match": r["match"], "H_emp_bits": round(H, 5), "distinct": distinct,
            "ideal_emp_bytes": round(ideal_emp, 2), "ideal_theory_bytes": (round(ideal_theory, 2) if ideal_theory == ideal_theory else "n/a"),
            "ratio_emp": round(ratio_emp, 5) if ratio_emp == ratio_emp else "n/a",
            "excess_pct_emp": round(excess_emp, 3) if excess_emp == excess_emp else "n/a",
            "ratio_theory": round(ratio_th, 5) if ratio_th == ratio_th else "n/a",
            "bps": round(bps, 5),
            "ratio_to_orig": round(enc / n, 5) if n else "n/a",
            "sha256": digest[:16] + "…",
            "determinism": r.get("det", ""),
            "enc_scratch": r["enc_scratch"], "dec_scratch": r["dec_scratch"],
        })
        print(f"{dataset:22s} A={alpha_str:>4s} N={n:>6d} {cname:6s} enc={enc:>6d} "
              f"H={H:.4f} ideal={ideal_emp:9.1f} ratio={ratio_emp:.4f} match={r['match']} {r.get('det','')}",
              flush=True)

print("=== primary sweep: 8 alphabets x 64KB x 3 codecs, seed %d ===" % SEED)
for A in ALPHABETS:
    ds = f"randA{A}_64k"
    ip = os.path.join(INDIR, ds + ".bin")
    data = gen_random_alphabet(ip, A, N64, SEED)
    measure(ds, ip, data, A, SEED)

print("=== N-sweep (overhead slope): A in {2,256} x N in {16k,64k,256k} ===")
for A in (2, 256):
    for N in (16384, 262144):
        ds = f"randA{A}_{N//1024}k"
        ip = os.path.join(INDIR, ds + ".bin")
        data = gen_random_alphabet(ip, A, N, SEED)
        measure(ds, ip, data, A, SEED)

print("=== seed-variance check: A in {2,256} x 64KB, seed2 %d, LZMESH only ===" % SEED2)
for A in (2, 256):
    ds = f"randA{A}_64k_seed2"
    ip = os.path.join(INDIR, ds + ".bin")
    data = gen_random_alphabet(ip, A, N64, SEED2)
    measure(ds, ip, data, A, SEED2, codecs=[("LZMESH", "0xE05")])

print("=== text anchors, 64KB ===")
tp = os.path.join(INDIR, "text_repeat_64k.bin")
td = gen_text_repeat(tp, N64)
measure("text_repeat_64k", tp, td, "text-rep", SEED)
wp = os.path.join(INDIR, "text_words_64k.bin")
wd = gen_text_words(wp, N64, SEED)
measure("text_words_64k", wp, wd, "text-words", SEED)

# --- write CSV ---
with open(CSV_PATH, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print("wrote", CSV_PATH, len(rows), "rows")

# --- summary for report lines ---
by = {}
for r in rows:
    by.setdefault((r["dataset"], r["codec"]), r)
print("\n--- EXCESS (LZMESH, empirical-entropy ratio) ---")
for A in ALPHABETS:
    r = by[(f"randA{A}_64k", "LZMESH")]
    print(f"A={A:>3d} enc={r['enc']} ideal={r['ideal_emp_bytes']} ratio={r['ratio_emp']} excess={r['excess_pct_emp']}%")
print("\n--- TRACKING (LZMESH vs LZFSE/ZLIB, same input) ---")
for A in ALPHABETS:
    m = by[(f"randA{A}_64k", "LZMESH")]["enc"]
    l = by[(f"randA{A}_64k", "LZFSE")]["enc"]
    z = by[(f"randA{A}_64k", "ZLIB")]["enc"]
    print(f"A={A:>3d} mesh={m} lzfse={l} ({(m-l)/l*100:+.2f}%) zlib={z} ({(m-z)/z*100:+.2f}%)")
print("\n--- TEXT ---")
for ds in ("text_repeat_64k", "text_words_64k"):
    for c in ("LZMESH", "LZFSE", "ZLIB"):
        r = by[(ds, c)]
        print(f"{ds} {c} enc={r['enc']} ratio_to_orig={r['ratio_to_orig']}")
print("\n--- ROUNDTRIP FAILS ---")
fails = [r for r in rows if r["match"] != 1]
print("fails:", len(fails))
for r in fails:
    print(r)
print("--- DETERMINISM ---")
mism = [r for r in rows if r["determinism"].startswith("MISMATCH")]
print("mismatches:", len(mism))
for r in mism:
    print(r["dataset"], r["determinism"])
