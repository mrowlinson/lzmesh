#!/usr/bin/env python3
"""PORTGAP-1 decoder differential probe (own measurements, black-box).

Compares oracle_probe dec vs port_cli dec on valid Apple bytes plus
mutations (truncate / bitflip / splice / empty / foreign), across the
4 accepted selectors. Battery DEC checks cover only valid encoder
outputs; this probe covers malformed inputs (refusal symmetry).

Usage: python3 decprobe.py --outdir <dir> [--workers 8]
Outputs: findings-decgap.jsonl, summary-decgap.json
"""
import argparse, concurrent.futures, hashlib, json, os, random, subprocess, sys, time

ORACLE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe"
PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/port_cli"
EXIT_REFUSED = 10
TIMEOUT = 20
SELECTORS = (0xE00, 0xE01, 0xE05, 0xE09)

def gen_input(rng, size, pattern):
    if size == 0: return b""
    if pattern == "run": return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        u = bytes(rng.randrange(256) for _ in range(p))
        return (u * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        a = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(a) for _ in range(size))
    if pattern == "random": return bytes(rng.randrange(256) for _ in range(size))
    if pattern == "textlike":
        w = ["the","mesh","block","token","stream","Apple","codec","seed","bytes"]
        o = bytearray()
        while len(o) < size: o += rng.choice(w).encode() + b" "
        return bytes(o[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)): b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
    raise ValueError(pattern)

def run_cli(argv, op, sel, data, dec_size):
    cmd = [argv, op, format(sel, "x")]
    env = dict(os.environ, DECODE_SIZE=str(dec_size + 1024)) if op == "dec" else None
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0: return ("ok", p.stdout)
    if p.returncode == EXIT_REFUSED: return ("refused", b"")
    return ("crash", p.stderr[:200])

def mutations(blob, rng):
    n = len(blob); out = [("valid", blob)]
    cuts = {0, 1, 2, n - 2, n - 1, n}
    if n <= 256: cuts.update(range(n + 1))
    else:
        step = max(1, n // 40)
        cuts.update(range(0, n + 1, step))
    for c in sorted(c for c in cuts if 0 <= c <= n):
        if c != n: out.append((f"trunc{c}", blob[:c]))
    pos = sorted({0, 1, 2, n - 2, n - 1} | set(range(0, n, max(1, n // 12))))
    for i in pos:
        if 0 <= i < n:
            for x in (0x01, 0xFF):
                b = bytearray(blob); b[i] ^= x
                out.append((f"flip{i}x{x:02x}", bytes(b)))
    if n >= 4:
        out.append(("swaphalves", blob[n//2:] + blob[:n//2]))
        out.append(("dropmid", blob[:n//4] + blob[3*n//4:]))
        out.append(("dup", blob + blob))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    t0 = time.time()
    rng = random.Random(0x9E3779B9)
    sizes = (0, 1, 64, 1000, 4096)
    patterns = ("run", "period", "alphabet", "random", "textlike", "sparse")
    cases = []
    nref = 0
    for sel in SELECTORS:
        for si, size in enumerate(sizes):
            for pi, pat in enumerate(patterns):
                r = random.Random(1000 + si * 131 + pi * 17)
                raw = gen_input(r, size, pat)
                st, blob = run_cli(ORACLE, "enc", sel, raw, 0)
                if st != "ok":
                    nref += 1
                    continue
                for mname, mblob in mutations(blob, rng):
                    cases.append((sel, size, pat, len(raw), mname, mblob))
                # foreign blobs (raw-ish, never valid LZMESH w.h.p.)
                for fi in range(6):
                    fr = random.Random(5000 + si * 37 + pi * 11 + fi)
                    flen = fr.choice([1, 2, 7, 33, 64, 200])
                    cases.append((sel, size, pat, len(raw), f"foreign{fi}",
                                  bytes(fr.randrange(256) for _ in range(flen))))
    print(f"blobs ok; oracle-enc-refused={nref} cases={len(cases)}", flush=True)

    def one(c):
        sel, size, pat, olen, mname, mblob = c
        so, bo = run_cli(ORACLE, "dec", sel, mblob, olen)
        sp, bp = run_cli(PORT, "dec", sel, mblob, olen)
        ok = (so == sp) and (bo == bp if so == "ok" else True)
        return (c, so, sp, bo, bp, ok)

    gaps = []
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for (c, so, sp, bo, bp, ok) in ex.map(one, cases):
            done += 1
            if done % 2000 == 0: print(f"  {done}/{len(cases)}", flush=True)
            if not ok:
                sel, size, pat, olen, mname, mblob = c
                gaps.append({"selector": hex(sel), "size": size, "pattern": pat,
                    "orig_len": olen, "mut": mname, "blob_len": len(mblob),
                    "blob_sha": hashlib.sha256(mblob).hexdigest()[:16],
                    "oracle": so, "port": sp,
                    "olen": len(bo) if so == "ok" else -1,
                    "plen": len(bp) if sp == "ok" else -1,
                    "osha": hashlib.sha256(bo).hexdigest()[:16] if so == "ok" else "",
                    "psha": hashlib.sha256(bp).hexdigest()[:16] if sp == "ok" else ""})
    with open(os.path.join(a.outdir, "findings-decgap.jsonl"), "w") as f:
        for g in gaps: f.write(json.dumps(g) + "\n")
    summ = {"cases": len(cases), "gaps": len(gaps),
            "seconds": round(time.time() - t0, 1),
            "oracle_enc_refused": nref}
    json.dump(summ, open(os.path.join(a.outdir, "summary-decgap.json"), "w"))
    print(json.dumps(summ), flush=True)

if __name__ == "__main__":
    main()
