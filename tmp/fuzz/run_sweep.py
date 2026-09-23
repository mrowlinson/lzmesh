#!/usr/bin/env python3
"""Randomized differential sweep for LZMESH 0xE05 — clean-room.
Own generator + driver; codec calls via own C harness (harness.c).
Seed-fixed, deterministic. No LZMESH repo reads.
Provenance of asserts: walk from KICKOFF black-box paragraph [MEASURED]
+ 02 S2.8 [MEASURED]; API from Apple SDK compression.h [APPLE-DOC].
"""
import os
import random
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(HERE, "lzmesh_fuzz")
T_ORIG = os.path.join(HERE, "t_orig.bin")
T_MUT = os.path.join(HERE, "t_mut.bin")
REPRO = os.path.join(HERE, "repro")
BASEDIR = os.path.join(HERE, "bases")
FUZZMD = os.path.join(HERE, "FUZZ.md")
MASTER = 0xE05
TIMEOUT = 5

TEXT_ALPH = b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,;\n"


def randbytes(rng, n):
    if n <= 0:
        return b""
    if hasattr(rng, "randbytes"):
        return rng.randbytes(n)
    return bytes(rng.getrandbits(8) for _ in range(n))


def mapped(rng, n, alphabet):
    if n <= 0:
        return b""
    raw = randbytes(rng, n)
    la = len(alphabet)
    table = bytes(alphabet[b % la] for b in range(256))
    return raw.translate(table)


def period_bytes(rng, p, n):
    if n <= 0:
        return b""
    if p <= 0:
        p = 1
    base = randbytes(rng, p)
    return (base * ((n + p - 1) // p))[:n]


def sparse_mut(rng, data, ndiff):
    if not data or ndiff <= 0:
        return data
    ba = bytearray(data)
    n = len(ba)
    for _ in range(ndiff):
        ba[rng.randrange(n)] = rng.randrange(256)
    return bytes(ba)


def gen_cases():
    cases = []  # (desc, bytes)

    # Part A: sizes 0..300, mixed patterns (301)
    for n in range(301):
        mode = n % 5
        rng = random.Random(MASTER * 1000003 + n * 97 + 11)
        if mode == 0:
            d = randbytes(rng, n)
            pat = "rand"
        elif mode == 1:
            d = b"\x00" * n
            pat = "zeros"
        elif mode == 2:
            d = mapped(rng, n, TEXT_ALPH)
            pat = "text"
        elif mode == 3:
            d = period_bytes(rng, 4, n)
            pat = "per4"
        else:
            d = mapped(rng, n, b"AB")
            pat = "alph2"
        cases.append((f"A-size{n:03d}-{pat}", d))

    # Part B: random sizes to 64K, seed-fixed (4200)
    rng = random.Random(MASTER)
    for i in range(4200):
        r = rng.random()
        if r < 0.40:
            size = rng.randint(0, 65536)
        elif r < 0.60:
            size = rng.randint(0, 2048)
        elif r < 0.75:
            size = rng.randint(2049, 16384)
        elif r < 0.90:
            size = rng.randint(16385, 65536)
        else:
            base = rng.choice([9503, 22028, 48503, 53000, 62448, 65535, 65536])
            size = max(0, min(65536, base + rng.randint(-64, 64)))
        ct = rng.random()
        if ct < 0.25:
            d = randbytes(rng, size)
            pat = "rand"
        elif ct < 0.45:
            az = rng.choice([2, 3, 4, 8, 16])
            alph = bytes(rng.sample(range(256), az))
            d = mapped(rng, size, alph)
            pat = f"alph{az}"
        elif ct < 0.65:
            d = mapped(rng, size, TEXT_ALPH)
            pat = "text"
        elif ct < 0.80:
            p = rng.choice([1, 2, 3, 4, 5, 7, 8, 9, 16, 32, 64, 128, 256])
            d = period_bytes(rng, p, size)
            if size > 0 and rng.random() < 0.5:
                d = sparse_mut(rng, d, rng.randint(0, max(1, size // 200)))
            pat = f"per{p}"
        else:
            if rng.random() < 0.5:
                d = sparse_mut(rng, b"\x00" * size, rng.randint(0, 16) if size else 0)
                pat = "sparse0"
            else:
                d = randbytes(rng, size)
                # force a repeated window: copy prefix chunk elsewhere
                if size >= 512:
                    ba = bytearray(d)
                    w = rng.randint(16, min(512, size // 4))
                    so = rng.randint(0, size - w)
                    do = rng.randint(0, size - w)
                    ba[do:do + w] = d[so:so + w]
                    d = bytes(ba)
                pat = "winrep"
        cases.append((f"B-{i:04d}-sz{size}-{pat}", d))

    # Part C: structured
    crng = random.Random(MASTER * 7919 + 1)
    # C1 periods x lengths (18x10=180)
    for p in [1, 2, 3, 4, 5, 7, 8, 9, 13, 16, 31, 32, 64, 128, 255, 256, 1024, 4096]:
        for L in [21, 22, 255, 256, 300, 1000, 5000, 16000, 53000, 64000]:
            d = period_bytes(crng, p, L)
            cases.append((f"C-per{p}-L{L}", d))
    # C2 repeats (4x14=56)
    for v in [0x00, 0xFF, 0x41, 0x55]:
        for L in [0, 1, 2, 3, 21, 22, 255, 256, 257, 1000, 4096, 16384, 32768, 65536]:
            cases.append((f"C-rep{v:02x}-L{L}", bytes([v]) * L))
    # C3 sparse diffs (3x5x5=75)
    for bt in ["zeros", "per16", "text"]:
        for L in [64, 256, 1024, 4096, 16384]:
            for nd in [1, 2, 4, 8, 16]:
                if bt == "zeros":
                    d = b"\x00" * L
                elif bt == "per16":
                    d = period_bytes(crng, 16, L)
                else:
                    d = mapped(crng, L, TEXT_ALPH)
                d = sparse_mut(crng, d, nd)
                cases.append((f"C-sp-{bt}-L{L}-n{nd}", d))
    # C4 boundaries 21/22/255/256 x 20 patterns (80)
    pats = ["rand", "zeros", "ff", "text", "per1", "per2", "per3", "per4",
            "per7", "per8", "per16", "alph2", "alph4", "alph16", "z1diff",
            "randsparse", "aa", "inc", "dec", "alt"]
    for L in [21, 22, 255, 256]:
        for pi, pn in enumerate(pats):
            prng = random.Random(MASTER * 31 + L * 100 + pi)
            if pn == "rand":
                d = randbytes(prng, L)
            elif pn == "zeros":
                d = b"\x00" * L
            elif pn == "ff":
                d = b"\xff" * L
            elif pn == "text":
                d = mapped(prng, L, TEXT_ALPH)
            elif pn.startswith("per"):
                d = period_bytes(prng, int(pn[3:]), L)
            elif pn.startswith("alph"):
                az = int(pn[4:])
                alph = bytes(prng.sample(range(256), az))
                d = mapped(prng, L, alph)
            elif pn == "z1diff":
                d = sparse_mut(prng, b"\x00" * L, 1)
            elif pn == "randsparse":
                d = sparse_mut(prng, randbytes(prng, L), 4)
            elif pn == "aa":
                d = b"A" * L
            elif pn == "inc":
                d = bytes(i & 0xFF for i in range(L))
            elif pn == "dec":
                d = bytes((255 - i) & 0xFF for i in range(L))
            else:
                d = bytes((0x55 if i % 2 == 0 else 0xAA) for i in range(L))
            cases.append((f"C-bnd-L{L}-{pn}", d))
    # C5 block-neighborhood (15x5=75)
    nb = [9501, 9503, 9505, 22026, 22028, 22030, 48501, 48503, 48505,
          52998, 53000, 53002, 62446, 62448, 62450]
    for L in nb:
        for pn in ["rand", "text", "per32", "alph4", "z8diff"]:
            prng = random.Random(MASTER * 131 + L + hash(pn) % 1000)
            if pn == "rand":
                d = randbytes(prng, L)
            elif pn == "text":
                d = mapped(prng, L, TEXT_ALPH)
            elif pn == "per32":
                d = period_bytes(prng, 32, L)
            elif pn == "alph4":
                alph = bytes(prng.sample(range(256), 4))
                d = mapped(prng, L, alph)
            else:
                d = sparse_mut(prng, b"\x00" * L, 8)
            cases.append((f"C-nb-L{L}-{pn}", d))

    # Part D: top-up to 5200 with mixed compressible
    need = 5200 - len(cases)
    drng = random.Random(MASTER * 17 + 5)
    for i in range(max(0, need)):
        size = drng.randint(100, 65536)
        k = drng.random()
        if k < 0.3:
            d = mapped(drng, size, TEXT_ALPH)
            pat = "text"
        elif k < 0.5:
            p = drng.choice([2, 3, 5, 8, 13, 32, 128])
            d = period_bytes(drng, p, size)
            pat = f"per{p}"
        elif k < 0.7:
            az = drng.choice([2, 4, 8])
            alph = bytes(drng.sample(range(256), az))
            d = mapped(drng, size, alph)
            pat = f"alph{az}"
        elif k < 0.85:
            d = sparse_mut(drng, b"\x00" * size, drng.randint(1, 32))
            pat = "sparse0"
        else:
            d = randbytes(drng, size)
            pat = "rand"
        cases.append((f"D-{i:04d}-sz{size}-{pat}", d))
    return cases


def parse_kv(line):
    out = {}
    for tok in line.strip().split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            out[k] = v
    return out


def run_harness(args):
    t0 = time.time()
    try:
        p = subprocess.run([HARNESS] + args, capture_output=True, text=True,
                           timeout=TIMEOUT)
        el = time.time() - t0
        return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip(), el, False
    except subprocess.TimeoutExpired as e:
        el = time.time() - t0
        out = ""
        try:
            out = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        except Exception:
            out = ""
        return None, out, "TIMEOUT", el, True


def main():
    os.makedirs(REPRO, exist_ok=True)
    os.makedirs(BASEDIR, exist_ok=True)
    cases = gen_cases()
    n = len(cases)
    print(f"generated cases={n}", flush=True)

    anomalies = []  # (id, desc, kind, detail, elapsed)
    ok_enc_bytes = 0
    ok_orig_bytes = 0
    n_raw_only = 0
    n_comp = 0
    n_empty = 0
    max_blocks = 0
    max_enc = 0
    t_start = time.time()

    for idx, (desc, data) in enumerate(cases):
        with open(T_ORIG, "wb") as f:
            f.write(data)
        rc, out, err, el, timed_out = run_harness(["sweep", T_ORIG])
        if timed_out:
            anomalies.append((idx, desc, "timeout", f"elapsed>{TIMEOUT}s", el))
            with open(os.path.join(REPRO, f"anom_{idx}.bin"), "wb") as f:
                f.write(data)
            with open(os.path.join(REPRO, f"anom_{idx}.txt"), "w") as f:
                f.write(f"id={idx} desc={desc} kind=timeout elapsed={el:.2f}\n")
            continue
        if rc is None or rc < 0:
            anomalies.append((idx, desc, "crash", f"rc={rc} err={err}", el))
            with open(os.path.join(REPRO, f"anom_{idx}.bin"), "wb") as f:
                f.write(data)
            with open(os.path.join(REPRO, f"anom_{idx}.txt"), "w") as f:
                f.write(f"id={idx} desc={desc} kind=crash rc={rc} out={out} err={err}\n")
            continue
        kv = parse_kv(out.splitlines()[0] if out else "")
        if rc == 0 and kv.get("status") == "ok":
            try:
                enc = int(kv.get("enc", "0"))
                nb = int(kv.get("blocks", "0"))
                nr = int(kv.get("raw", "0"))
                nc = int(kv.get("comp", "0"))
            except ValueError:
                enc, nb, nr, nc = 0, 0, 0, 0
            ok_enc_bytes += enc
            ok_orig_bytes += len(data)
            max_blocks = max(max_blocks, nb)
            max_enc = max(max_enc, enc)
            if len(data) == 0:
                n_empty += 1
            elif nc > 0:
                n_comp += 1
            else:
                n_raw_only += 1
            if el > TIMEOUT:
                anomalies.append((idx, desc, "slow", f"elapsed={el:.2f}s>5s but passed", el))
        else:
            kind = kv.get("kind", f"rc={rc}")
            anomalies.append((idx, desc, kind, out, el))
            with open(os.path.join(REPRO, f"anom_{idx}.bin"), "wb") as f:
                f.write(data)
            with open(os.path.join(REPRO, f"anom_{idx}.txt"), "w") as f:
                f.write(f"id={idx} desc={desc} kind={kind} elapsed={el:.3f} rc={rc}\nout={out}\nerr={err}\norig_len={len(data)}\n")
            # try saving encoder output for walk/roundtrip failures
            try:
                rc2, out2, _, _, _ = run_harness(["encdump", T_ORIG,
                                                  os.path.join(REPRO, f"anom_{idx}.lzm")])
            except Exception:
                pass
        if (idx + 1) % 1000 == 0:
            print(f"  progress {idx+1}/{n} anomalies={len(anomalies)} elapsed={time.time()-t_start:.1f}s",
                  flush=True)

    sweep_time = time.time() - t_start
    print(f"sweep done cases={n} anomalies={len(anomalies)} time={sweep_time:.1f}s", flush=True)

    # ---- mutation phase ----
    # 8 bases
    brng = random.Random(MASTER * 555 + 7)
    base_defs = [
        ("base0-zeros4k", b"\x00" * 4096),
        ("base1-rand4k", randbytes(brng, 4096)),
        ("base2-text8k", mapped(brng, 8192, TEXT_ALPH)),
        ("base3-per16-16k", period_bytes(brng, 16, 16384)),
        ("base4-alph4-1k", mapped(brng, 1000, bytes(brng.sample(range(256), 4)))),
        ("base5-rand255", randbytes(brng, 255)),
        ("base6-text256", mapped(brng, 256, TEXT_ALPH)),
        ("base7-per3-64k", period_bytes(brng, 3, 64000)),
    ]
    bases = []  # (name, orig_path, enc_bytes, orig_len)
    for name, data in base_defs:
        op = os.path.join(BASEDIR, name + ".bin")
        ep = os.path.join(BASEDIR, name + ".lzm")
        with open(op, "wb") as f:
            f.write(data)
        rc, out, err, el, to = run_harness(["sweep", op])
        if to or rc != 0:
            print(f"BASE FAIL {name} rc={rc} out={out} err={err}", flush=True)
            continue
        rc2, out2, err2, el2, to2 = run_harness(["encdump", op, ep])
        if rc2 != 0:
            print(f"BASE ENCDUMP FAIL {name}", flush=True)
            continue
        with open(ep, "rb") as f:
            enc = f.read()
        bases.append((name, op, enc, len(data)))
    print(f"bases ready={len(bases)}/8", flush=True)

    mut_rng = random.Random(MASTER * 1009 + 3)
    flip_stats = {"zero": 0, "len-same": 0, "len-diff": 0, "other": 0,
                  "timeout": 0, "crash": 0, "io-error": 0}
    trunc_stats = {"zero": 0, "len-same": 0, "len-diff": 0, "other": 0,
                   "timeout": 0, "crash": 0, "io-error": 0}
    flip_details = []
    trunc_details = []
    mut_anoms = []  # timeouts/crashes only (verdicts are data, not anomalies)

    # flips x200 = 25 per base
    for bi, (name, op, enc, olen) in enumerate(bases):
        for j in range(25):
            bitpos = mut_rng.randrange(len(enc) * 8)
            by = bitpos // 8
            bt = bitpos % 8
            m = bytearray(enc)
            m[by] ^= (1 << bt)
            with open(T_MUT, "wb") as f:
                f.write(m)
            rc, out, err, el, to = run_harness(["decchk", T_MUT, op])
            key = f"{name}-flip{j}-byte{by}-bit{bt}"
            if to:
                flip_stats["timeout"] += 1
                mut_anoms.append((key, "timeout", el))
                flip_details.append((key, "timeout", el))
                continue
            if rc is None or rc < 0:
                flip_stats["crash"] += 1
                mut_anoms.append((key, f"crash rc={rc}", el))
                flip_details.append((key, f"crash rc={rc}", el))
                continue
            kv = parse_kv(out.splitlines()[0] if out else "")
            if kv.get("status") != "ok":
                flip_stats["io-error"] += 1
                flip_details.append((key, "io-error " + out, el))
                continue
            v = kv.get("verdict", "?")
            mt = kv.get("match", "n/a")
            if v == "zero":
                flip_stats["zero"] += 1
            elif v == "len" and mt == "same":
                flip_stats["len-same"] += 1
            elif v == "len" and mt == "diff":
                flip_stats["len-diff"] += 1
            else:
                flip_stats["other"] += 1
            flip_details.append((key, f"verdict={v} match={mt} dec={kv.get('dec')}", el))

    # truncations x200 = 25 per base
    for bi, (name, op, enc, olen) in enumerate(bases):
        L = len(enc)
        cuts = [0, 1, 2, 5, max(0, L - 3), max(0, L - 2), max(0, L - 1)]
        while len(cuts) < 25:
            cuts.append(mut_rng.randrange(max(1, L)))
        cuts = cuts[:25]
        for j, cut in enumerate(cuts):
            with open(T_MUT, "wb") as f:
                f.write(enc[:cut])
            rc, out, err, el, to = run_harness(["decchk", T_MUT, op])
            key = f"{name}-trunc{j}-cut{cut}of{L}"
            if to:
                trunc_stats["timeout"] += 1
                mut_anoms.append((key, "timeout", el))
                trunc_details.append((key, "timeout", el))
                continue
            if rc is None or rc < 0:
                trunc_stats["crash"] += 1
                mut_anoms.append((key, f"crash rc={rc}", el))
                trunc_details.append((key, f"crash rc={rc}", el))
                continue
            kv = parse_kv(out.splitlines()[0] if out else "")
            if kv.get("status") != "ok":
                trunc_stats["io-error"] += 1
                trunc_details.append((key, "io-error " + out, el))
                continue
            v = kv.get("verdict", "?")
            mt = kv.get("match", "n/a")
            if v == "zero":
                trunc_stats["zero"] += 1
            elif v == "len" and mt == "same":
                trunc_stats["len-same"] += 1
            elif v == "len" and mt == "diff":
                trunc_stats["len-diff"] += 1
            else:
                trunc_stats["other"] += 1
            trunc_details.append((key, f"verdict={v} match={mt} dec={kv.get('dec')} cut={cut}", el))

    nflip = sum(flip_stats.values())
    ntrunc = sum(trunc_stats.values())
    print(f"mutation done flips={nflip} {flip_stats}", flush=True)
    print(f"mutation done truncs={ntrunc} {trunc_stats}", flush=True)

    total_anoms = len(anomalies) + len(mut_anoms)
    # ---- write FUZZ.md ----
    with open(FUZZMD, "w") as f:
        f.write("# FUZZ — randomized differential sweep (0xE05)\n\n")
        f.write(f"CASES={n}\nANOMALIES={len(anomalies)}\n")
        f.write(f"MUT_FLIPS={nflip}\nMUT_TRUNCS={ntrunc}\n")
        f.write(f"MUT_ANOMALIES={len(mut_anoms)} (timeouts/crashes only)\n\n")
        f.write("Provenance: walk [MEASURED], API [APPLE-DOC], verdicts [MEASURED].\n")
        f.write(f"Seed: MASTER=0xE05 fixed. Timeout: {TIMEOUT}s per codec call. Host: macOS 27.0 26A428 arm64.\n\n")
        f.write("## Sweep counts\n\n")
        f.write(f"- cases: {n}\n")
        f.write(f"- pass: {n - len(anomalies)}\n")
        f.write(f"- anomalies: {len(anomalies)}\n")
        f.write(f"- empty-input cases: {n_empty}\n")
        f.write(f"- with >=1 compressed block: {n_comp}\n")
        f.write(f"- raw-only (nonempty): {n_raw_only}\n")
        f.write(f"- max blocks in one stream: {max_blocks}\n")
        f.write(f"- max enc size: {max_enc}\n")
        f.write(f"- total orig bytes: {ok_orig_bytes}\n")
        f.write(f"- total enc bytes (passes): {ok_enc_bytes}\n")
        f.write(f"- sweep wall time: {sweep_time:.1f}s\n\n")
        f.write("Per-case asserts: walk-exact (tags/advances/sums/FF-final/zero-trailing + stored-payload bytes) + roundtrip bytes + determinism 2x.\n\n")
        f.write("## Anomaly list (sweep)\n\n")
        if not anomalies:
            f.write("None. Clean bill.\n\n")
        else:
            for (idx, desc, kind, detail, el) in anomalies:
                f.write(f"- id={idx} desc={desc} kind={kind} elapsed={el:.2f}s detail={detail} repro=repro/anom_{idx}.bin\n")
            f.write("\n")
        f.write("## Mutation: single-bit flips x200\n\n")
        f.write(f"- verdicts: {flip_stats}\n")
        f.write("- expect: mix of zero (structural reject) + len-diff (silent corrupt, no checksum) + rare len-same (bit in pad/unused).\n\n")
        f.write("## Mutation: truncations x200\n\n")
        f.write(f"- verdicts: {trunc_stats}\n")
        f.write("- expect: ~all zero.\n\n")
        f.write("## Mutation anomalies (timeout/crash only)\n\n")
        if not mut_anoms:
            f.write("None. No hangs, no crashes across 400 mutated decodes.\n\n")
        else:
            for (key, kind, el) in mut_anoms:
                f.write(f"- {key} kind={kind} elapsed={el:.2f}s\n")
            f.write("\n")
        f.write("## Reproducers\n\n")
        f.write("- sweep anomaly i: `repro/anom_<i>.bin` orig bytes + `repro/anom_<i>.txt` meta; enc (when encodable): `repro/anom_<i>.lzm`.\n")
        f.write("- rerun one: `./lzmesh_fuzz sweep repro/anom_<i>.bin` (timeout 5s).\n")
        f.write("- mutation bases: `bases/base*.bin` (orig) + `bases/base*.lzm` (enc). Flip/trunc keys above give byte/bit/cut.\n")
        f.write("- generator: `run_sweep.py` MASTER=0xE05; case desc encodes part/size/pattern.\n\n")
        f.write("## Unresolved\n\n")
        if not anomalies and not mut_anoms:
            f.write("None.\n")
        else:
            f.write(f"- sweep anomalies: {len(anomalies)}, mutation hangs/crashes: {len(mut_anoms)}. See lists above.\n")

    print(f"EVIDENCE CASES={n} ANOMALIES={len(anomalies)}", flush=True)
    if anomalies:
        print("ANOMALY IDS: " + ",".join(str(a[0]) for a in anomalies), flush=True)
    print(f"MUT flips={flip_stats} truncs={trunc_stats} mut_anoms={len(mut_anoms)}", flush=True)
    return 0 if (not anomalies and not mut_anoms) else 1


if __name__ == "__main__":
    sys.exit(main())
