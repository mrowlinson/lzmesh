#!/usr/bin/env python3
"""g10_run: GAP-10 W1-W3 driver. gens + S2.8 walk + cell runner + MOK. Own code."""
import hashlib
import json
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODEC = os.path.join(HERE, "g10_codec")
LOG = os.path.join(HERE, "g10_run.log")
JSONL = os.path.join(HERE, "g10_cells.jsonl")

ALG = {"L0": 0xE00, "L1": 0xE01, "L5": 0xE05, "L9": 0xE09}

SENTS = [
    "the quick brown fox jumps over the lazy dog near the river bank",
    "pack my box with five dozen liquor jugs before the night falls",
    "how vexingly quick daft zebras jump across the wooden bridge",
    "bright vixens jump; dozy fowl quack loudly in the morning mist",
    "sphinx of black quartz judge my vow with silent careful eyes",
    "two driven jocks help fax my big quiz before the evening bell",
    "the five boxing wizards jump quickly over fences and hedges",
    "jackdaws love my big sphinx of quartz standing on the hill",
    "waltz bad nymph for quick jigs vex with steady rhythm",
    "glyph job vexed dwarf flungchez brief quartz task",  # varied lengths ok
    "a quick movement of the enemy will jeopardize six gunboats",
    "all questions asked by five watched experts amaze the judge",
]


def xorshift32(state):
    while True:
        state ^= (state << 13) & 0xFFFFFFFF
        state ^= state >> 17
        state ^= (state << 5) & 0xFFFFFFFF
        yield state & 0xFFFFFFFF


def gen_text(n, seed):
    out = bytearray()
    g = xorshift32(0x12345678 + seed)
    i = 0
    while len(out) < n:
        s = SENTS[i % len(SENTS)]
        j = next(g) % 7
        if j == 0:
            s = s + " " + str(next(g) % 1000)
        out += (s + ". ").encode()
        i += 1
    return bytes(out[:n])


def gen_p64(n, seed):
    return bytes(((i % 64) ^ 0xA5) for i in range(n))


def gen_mix_head(n, seed, frac_num=60):
    k = n * frac_num // 100
    g = xorshift32(0xDEADBEEF + seed)
    return bytes(next(g) & 0xFF for _ in range(k))


def gen_mix(n, seed, frac_num=60):
    head = gen_mix_head(n, seed, frac_num)
    tail = gen_text(n - len(head), seed + 999)
    return head + tail


def gen_run(n, seed):
    return b"A" * n


def gen_rmod(n, seed, m):
    g = xorshift32(0xBEEF + seed * 131 + m)
    return bytes((next(g) % m) for _ in range(n))


GENS = {"T": gen_text, "P64": gen_p64, "M60": lambda n, s: gen_mix(n, s, 60),
        "M80": lambda n, s: gen_mix(n, s, 80), "R": gen_run,
        "R4": lambda n, s: gen_rmod(n, s, 4), "R8": lambda n, s: gen_rmod(n, s, 8),
        "R12": lambda n, s: gen_rmod(n, s, 12), "R16": lambda n, s: gen_rmod(n, s, 16),
        "R24": lambda n, s: gen_rmod(n, s, 24), "R32": lambda n, s: gen_rmod(n, s, 32),
        "R8MIX": lambda n, s: gen_mix_head(n, s) + gen_rmod(n - len(gen_mix_head(n, s)), s + 999, 8)}


def walk_blocks(buf):
    """S2.8 walk. Returns list of (tag, off, blen, ds) + endpos. Raises on invalid."""
    pos, out = 0, []
    n = len(buf)
    while True:
        if pos >= n:
            raise ValueError("no END")
        tag = buf[pos]
        if tag == 0xFF:
            return out, pos
        if tag == 0x00:
            ds = struct.unpack_from("<I", buf, pos + 1)[0]
            out.append((tag, pos, 5 + ds, ds))
            pos += 5 + ds
        elif tag == 0x01:
            ds = struct.unpack_from("<I", buf, pos + 1)[0]
            fo = struct.unpack_from("<H", buf, pos + 7)[0]
            out.append((tag, pos, fo + 10, ds))
            pos += fo + 10
        else:
            raise ValueError(f"bad tag {tag:#x} at {pos}")


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def run_codec(*args):
    p = subprocess.run([CODEC] + [str(a) for a in args], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"codec {' '.join(map(str,args))}: {p.stderr.strip()}")
    return p.stdout.strip()


def enc_bytes(data, algname, tag, scratch_prefix=None):
    inp = os.path.join(HERE, f"cell_{tag}.in")
    outp = os.path.join(HERE, f"cell_{tag}.enc")
    with open(inp, "wb") as f:
        f.write(data)
    args = ["enc", hex(ALG[algname]), inp, outp]
    if scratch_prefix:
        args.append(scratch_prefix)
    line = run_codec(*args)
    with open(outp, "rb") as f:
        enc = f.read()
    return enc, line


def dec_check(enc, cap, algname, tag, expect):
    encp = os.path.join(HERE, f"cell_{tag}.enc")
    outp = os.path.join(HERE, f"cell_{tag}.dec")
    line = run_codec("dec", hex(ALG[algname]), encp, cap, outp)
    with open(outp, "rb") as f:
        dec = f.read()
    mok = (dec == expect)
    return dec, mok, line


def log(msg):
    with open(LOG, "a") as f:
        f.write(msg + "\n")
    print(msg, flush=True)


def cell_json(rec):
    with open(JSONL, "a") as f:
        f.write(json.dumps(rec) + "\n")


def do_PX(cell, content, seed, level, A, B, pred):
    full = GENS[content](B, seed)
    pref = full[:A]
    encF, lF = enc_bytes(full, level, f"{cell}F")
    encP, lP = enc_bytes(pref, level, f"{cell}P")
    _, mokF, dF = dec_check(encF, B, level, f"{cell}F", full)
    _, mokP, dP = dec_check(encP, A, level, f"{cell}P", pref)
    try:
        bF, eF = walk_blocks(encF)
        bP, eP = walk_blocks(encP)
        blkF = [(t, o, l, d) for (t, o, l, d) in bF]
        blkP = [(t, o, l, d) for (t, o, l, d) in bP]
        fbF = encF[bF[0][1]:bF[0][1] + bF[0][2]] if bF else b""
        fbP = encP[bP[0][1]:bP[0][1] + bP[0][2]] if bP else b""
        agree = (fbF == fbP)
        nb = (len(bF), len(bP))
    except ValueError as ex:
        agree, nb, blkF, blkP = None, (-1, -1), [], []
        log(f"{cell} WALK-FAIL {ex}")
    meas = "AGREE" if agree else ("DIVERGE" if agree is False else "WALKFAIL")
    ok = (meas == pred)
    log(f"{cell} PX {content}s{seed} {level} A={A} B={B} pred={pred} meas={meas} "
        f"fbF={len(fbF) if agree is not None else -1}B[{sha(fbF) if agree is not None else '?'}] "
        f"fbP={len(fbP) if agree is not None else -1}B[{sha(fbP) if agree is not None else '?'}] "
        f"nblk={nb} lenF={len(encF)} lenP={len(encP)} MOK={int(mokF)}{int(mokP)} {'HIT' if ok else 'MISS'}")
    cell_json({"cell": cell, "mode": "PX", "content": content, "seed": seed, "level": level,
               "A": A, "B": B, "pred": pred, "meas": meas, "lenF": len(encF), "lenP": len(encP),
               "nblk": nb, "mok": [mokF, mokP], "hit": ok})
    return ok


def do_SB(cell, content, seed, la, lb, N, pred):
    data = GENS[content](N, seed)
    encA, _ = enc_bytes(data, la, f"{cell}A")
    encB, _ = enc_bytes(data, lb, f"{cell}B")
    _, mokA, _ = dec_check(encA, N, la, f"{cell}A", data)
    _, mokB, _ = dec_check(encB, N, lb, f"{cell}B", data)
    try:
        bA, _ = walk_blocks(encA)
        bB, _ = walk_blocks(encB)
        nb = (len(bA), len(bB))
    except ValueError:
        nb = (-1, -1)
    meas = "AGREE" if encA == encB else "DIVERGE"
    ok = (meas == pred)
    log(f"{cell} SB {content}s{seed} {la}/{lb} N={N} pred={pred} meas={meas} "
        f"lenA={len(encA)}[{sha(encA)}] lenB={len(encB)}[{sha(encB)}] nblk={nb} "
        f"MOK={int(mokA)}{int(mokB)} {'HIT' if ok else 'MISS'}")
    cell_json({"cell": cell, "mode": "SB", "content": content, "seed": seed,
               "la": la, "lb": lb, "N": N, "pred": pred, "meas": meas,
               "lenA": len(encA), "lenB": len(encB), "nblk": nb,
               "mok": [mokA, mokB], "hit": ok})
    return ok


def do_SZ(cell, content, seed, N):
    data = GENS[content](N, seed)
    enc5, _ = enc_bytes(data, "L5", f"{cell}5")
    enc9, _ = enc_bytes(data, "L9", f"{cell}9")
    _, mok5, _ = dec_check(enc5, N, "L5", f"{cell}5", data)
    _, mok9, _ = dec_check(enc9, N, "L9", f"{cell}9", data)
    try:
        b5, _ = walk_blocks(enc5)
        b9, _ = walk_blocks(enc9)
        nb = (len(b5), len(b9))
    except ValueError:
        nb = (-1, -1)
    d = len(enc9) - len(enc5)
    pred = "delta<=0"
    ok = (d <= 0)
    log(f"{cell} SZ {content}s{seed} N={N} len5={len(enc5)} len9={len(enc9)} delta={d} "
        f"nblk={nb} pred={pred} MOK={int(mok5)}{int(mok9)} {'HIT' if ok else 'MISS'}")
    cell_json({"cell": cell, "mode": "SZ", "content": content, "seed": seed, "N": N,
               "len5": len(enc5), "len9": len(enc9), "delta": d, "nblk": nb,
               "mok": [mok5, mok9], "hit": ok})
    return ok


W1 = [
    ("W1-01", "M60", 1, "L0", 2046, 2047, "AGREE"),
    ("W1-02", "M60", 1, "L1", 2046, 2047, "DIVERGE"),
    ("W1-03", "M60", 1, "L5", 2046, 2047, "DIVERGE"),
    ("W1-04", "M60", 1, "L9", 2046, 2047, "DIVERGE"),
    ("W1-05", "M60", 1, "L0", 4094, 4095, "AGREE"),
    ("W1-06", "M60", 1, "L1", 4094, 4095, "DIVERGE"),
    ("W1-07", "M60", 1, "L5", 4094, 4095, "DIVERGE"),
    ("W1-08", "M60", 1, "L9", 4094, 4095, "DIVERGE"),
    ("W1-09", "M60", 1, "L0", 8190, 8191, "AGREE"),
    ("W1-10", "M60", 1, "L1", 8190, 8191, "AGREE"),
    ("W1-11", "M60", 1, "L5", 8190, 8191, "AGREE"),
    ("W1-12", "M60", 1, "L9", 8190, 8191, "DIVERGE"),
    ("W1-13", "M60", 1, "L5", 2039, 2046, "AGREE"),
    ("W1-14", "M60", 1, "L9", 2039, 2046, "AGREE"),
    ("W1-15", "M60", 1, "L5", 4087, 4094, "AGREE"),
    ("W1-16", "M60", 1, "L9", 4087, 4094, "AGREE"),
    ("W1-17", "M60", 1, "L5", 8183, 8190, "AGREE"),
    ("W1-18", "M60", 1, "L9", 8183, 8190, "AGREE"),
    ("W1-19", "T", 1, "L9", 2046, 2047, "AGREE"),
    ("W1-20", "T", 1, "L9", 4094, 4095, "AGREE"),
    ("W1-21", "T", 1, "L9", 8190, 8191, "AGREE"),
    ("W1-22", "M80", 2, "L5", 2046, 2047, "DIVERGE"),
    ("W1-23", "M80", 2, "L5", 4094, 4095, "DIVERGE"),
    ("W1-24", "M80", 2, "L5", 8190, 8191, "AGREE"),
]

W2PX = [
    ("W2-01", "T", 3, "L9", 131070, 131071, "AGREE"),
    ("W2-02", "T", 3, "L9", 262142, 262143, "AGREE"),
    ("W2-03", "T", 3, "L9", 524286, 524287, "AGREE"),
    ("W2-04", "T", 3, "L9", 1048574, 1048575, "AGREE"),
    ("W2-05", "T", 3, "L9", 2097150, 2097151, "AGREE"),
    ("W2-06", "T", 3, "L9", 131007, 131070, "AGREE"),
    ("W2-07", "T", 3, "L9", 262079, 262142, "AGREE"),
    ("W2-08", "T", 3, "L9", 524223, 524286, "AGREE"),
    ("W2-09", "T", 3, "L9", 1048511, 1048574, "AGREE"),
    ("W2-10", "T", 3, "L9", 2097087, 2097150, "AGREE"),
]

W2SB = [
    ("W2-11", "T", 3, "L5", "L9", 1024, "AGREE"),
    ("W2-12", "T", 3, "L5", "L9", 16384, "DIVERGE"),
    ("W2-13", "T", 3, "L5", "L9", 65536, "DIVERGE"),
    ("W2-14", "T", 3, "L5", "L9", 1048576, "DIVERGE"),
    ("W2-15", "T", 3, "L5", "L9", 4194304, "DIVERGE"),
    ("W2-16", "P64", 0, "L5", "L9", 1024, "AGREE"),
    ("W2-17", "P64", 0, "L5", "L9", 16384, "AGREE"),
    ("W2-18", "P64", 0, "L5", "L9", 65536, "AGREE"),
    ("W2-19", "P64", 0, "L5", "L9", 1048576, "AGREE"),
    ("W2-20", "P64", 0, "L5", "L9", 4194304, "AGREE"),
]

W3SZ = [16384, 65536, 262144, 1048576, 4194304]
W3SB = [("W3-06", "T", 3, "L5", "L9", 8192, "AGREE"),
        ("W3-07", "T", 3, "L5", "L9", 32768, "DIVERGE")]

W1X = [
    ("W1X-1", 2047, "L0", "FLAT"),
    ("W1X-2", 2047, "L5", "STEP"),
    ("W1X-3", 2047, "L9", "STEP"),
    ("W1X-4", 4095, "L0", "FLAT"),
    ("W1X-5", 4095, "L5", "STEP"),
    ("W1X-6", 4095, "L9", "STEP"),
    ("W1X-7", 8191, "L0", "FLAT"),
    ("W1X-8", 8191, "L5", "FLAT"),
    ("W1X-9", 8191, "L9", "STEP"),
]

W1Y = [
    ("W1Y-1", "R4", 10240, "SINGLE"),
    ("W1Y-2", "R4", 12288, "MULTI"),
    ("W1Y-3", "R4", 14336, "MULTI"),
    ("W1Y-4", "R8", 10240, "SINGLE"),
    ("W1Y-5", "R8", 12288, "SINGLE"),
    ("W1Y-6", "R8", 14336, "SINGLE"),
]

W2X = [
    ("W2X-1", "T", 3, "L9", 16382, 16383, "DIVERGE"),
    ("W2X-2", "T", 3, "L9", 32766, 32767, "DIVERGE"),
    ("W2X-3", "T", 3, "L9", 65534, 65535, "DIVERGE"),
    ("W2X-4", "T", 3, "L5", 16382, 16383, "AGREE"),
    ("W2X-5", "T", 3, "L5", 32766, 32767, "AGREE"),
    ("W2X-6", "T", 3, "L5", 65534, 65535, "AGREE"),
]


def do_ladder(cell, S, level, pred, content="M60"):
    votes = []
    for seed in range(1, 7):
        sizes = list(range(S - 4, S + 5))
        lens = []
        base = GENS[content](S + 5, seed)
        for n in sizes:
            enc, _ = enc_bytes(base[:n], level, f"{cell}s{seed}n{n}")
            _, mok, _ = dec_check(enc, n, level, f"{cell}s{seed}n{n}", base[:n])
            assert mok, f"{cell} MOK-FAIL seed={seed} n={n}"
            lens.append(len(enc))
        d = [lens[i + 1] - lens[i] for i in range(len(lens) - 1)]
        # S-boundary index: sizes[i]==S-1 -> sizes[i+1]==S
        bi = sizes.index(S) - 1
        amax = max(range(len(d)), key=lambda i: abs(d[i]))
        votes.append(1 if amax == bi else 0)
        log(f"{cell} seed={seed} lens={lens} d={d} stepHit={int(amax == bi)}")
    meas = "STEP" if sum(votes) >= 4 else "FLAT"
    ok = (meas == pred)
    log(f"{cell} LADDER {content} S={S} {level} votes={sum(votes)}/6 pred={pred} meas={meas} "
        f"{'HIT' if ok else 'MISS'}")
    cell_json({"cell": cell, "mode": "LADDER", "content": content, "S": S, "level": level,
               "votes": sum(votes), "pred": pred, "meas": meas, "hit": ok})
    return ok


W2B = [
    ("W2b-1", "R8", 3, "L9", 131070, 131071, "AGREE"),
    ("W2b-2", "R8", 3, "L9", 262142, 262143, "AGREE"),
    ("W2b-3", "R8", 3, "L9", 524286, 524287, "AGREE"),
    ("W2b-4", "R8", 3, "L9", 131007, 131070, "AGREE"),
    ("W2b-5", "R8", 3, "L9", 262079, 262142, "AGREE"),
    ("W2b-6", "R8", 3, "L9", 524223, 524286, "AGREE"),
]

W2XB = [
    ("W2Xb-1", "R8", 3, "L9", 16382, 16383, "DIVERGE"),
    ("W2Xb-2", "R8", 3, "L9", 32766, 32767, "DIVERGE"),
    ("W2Xb-3", "R8", 3, "L9", 65534, 65535, "DIVERGE"),
    ("W2Xb-4", "R8", 3, "L5", 16382, 16383, "AGREE"),
    ("W2Xb-5", "R8", 3, "L5", 32766, 32767, "AGREE"),
    ("W2Xb-6", "R8", 3, "L5", 65534, 65535, "AGREE"),
]

W1YB = [
    ("W1Yb-1", "R8", 8191, "SINGLE"),
    ("W1Yb-2", "R12", 8191, "MULTI"),
    ("W1Yb-3", "R16", 8191, "MULTI"),
    ("W1Yb-4", "R24", 8191, "MULTI|RAW"),
    ("W1Yb-5", "R32", 8191, "SINGLE"),
    ("W1Yb-6", "R12", 14336, "MULTI"),
]

W1XB = [
    ("W1Xb-1", 16383, "L9", "STEP", "R8"),
    ("W1Xb-2", 16383, "L5", "FLAT", "R8"),
    ("W1Xb-3", 131071, "L9", "FLAT", "R8"),
    ("W1Xb-4", 16383, "L9", "STEP", "T"),
]

W3X = [
    ("W3X-1", "T", 3, "L5", "L9", 2048, "DIVERGE"),
    ("W3X-2", "T", 3, "L5", "L9", 512, "DIVERGE"),
    ("W3X-3", "T", 3, "L5", "L9", 256, "AGREE"),
    ("W3X-4", "T", 3, "L5", "L9", 128, "AGREE"),
]

W1W = [
    ("W1W-1", 2047, "L9", "STEP", "R8MIX"),
    ("W1W-2", 4095, "L9", "STEP", "R8MIX"),
    ("W1W-3", 8191, "L9", "STEP", "R8MIX"),
    ("W1W-4", 8191, "L5", "FLAT", "R8MIX"),
    ("W1W-5", 4095, "L0", "FLAT", "R8MIX"),
]


def do_survey(cell, content, N, pred):
    data = GENS[content](N, 5)
    enc, _ = enc_bytes(data, "L5", f"{cell}")
    _, mok, _ = dec_check(enc, N, "L5", f"{cell}", data)
    b, _ = walk_blocks(enc)
    meas = "MULTI" if len(b) >= 2 else "SINGLE"
    israw = len(b) == 1 and b[0][0] == 0x00
    if pred == "MULTI|RAW":
        ok = (meas == "MULTI") or (meas == "SINGLE" and israw)
    else:
        ok = (meas == pred)
    blk1raw = b[0][3] if b else -1
    log(f"{cell} SURVEY {content} N={N} nblk={len(b)} blk1raw={blk1raw} len={len(enc)} "
        f"pred={pred} meas={meas} MOK={int(mok)} {'HIT' if ok else 'MISS'}")
    cell_json({"cell": cell, "mode": "SURVEY", "content": content, "N": N,
               "nblk": len(b), "blk1raw": blk1raw, "pred": pred, "meas": meas,
               "mok": mok, "hit": ok})
    return ok, (content, N, len(b), blk1raw)


def main(which):
    hits = miss = 0
    if "w1" in which:
        log("=== W1 ===")
        for c in W1:
            ok = do_PX(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w2" in which:
        log("=== W2PX ===")
        for c in W2PX:
            ok = do_PX(*c)
            hits, miss = hits + ok, miss + (not ok)
        log("=== W2SB ===")
        for c in W2SB:
            ok = do_SB(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w3" in which:
        log("=== W3SZ ===")
        for i, n in enumerate(W3SZ, 1):
            ok = do_SZ(f"W3-0{i}", "T", 3, n)
            hits, miss = hits + ok, miss + (not ok)
        log("=== W3SB ===")
        for c in W3SB:
            ok = do_SB(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w1x" in which:
        log("=== W1X ===")
        for c in W1X:
            ok = do_ladder(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w1y" in which:
        log("=== W1Y ===")
        for c in W1Y:
            ok, _ = do_survey(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w2x" in which:
        log("=== W2X ===")
        for c in W2X:
            ok = do_PX(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w2b" in which:
        log("=== W2b ===")
        for c in W2B:
            ok = do_PX(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w2xb" in which:
        log("=== W2Xb ===")
        for c in W2XB:
            ok = do_PX(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w1yb" in which:
        log("=== W1Yb ===")
        for c in W1YB:
            ok, _ = do_survey(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w1xb" in which:
        log("=== W1Xb ===")
        for c in W1XB:
            ok = do_ladder(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w3x" in which:
        log("=== W3X ===")
        for c in W3X:
            ok = do_SB(*c)
            hits, miss = hits + ok, miss + (not ok)
    if "w1w" in which:
        log("=== W1W ===")
        for c in W1W:
            ok = do_ladder(*c)
            hits, miss = hits + ok, miss + (not ok)
    log(f"SUBTOTAL hits={hits} miss={miss}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["w1", "w2", "w3"])

