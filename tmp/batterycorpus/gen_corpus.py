#!/usr/bin/env python3
"""batterycorpus generator — INDEPENDENT 77-seed divergence-battery corpora.

Deterministic, stdlib-only. No probe inputs replayed: every byte derives
from a domain-separated splitmix64 stream ("LZMESH-BATTERYCORPUS-v1"),
fresh seeds 0..76 in battery seed space. Encode-side inputs regenerate on
demand (regen recipe = this file + manifest); decode-side adversarial
vectors are stored under adv/ (tiny).

Layout of tmp/batterycorpus/:
  gen_corpus.py      this file (generator + manifest writer)
  corpus_adapter.py  manifest load/verify/iterate for battery ingest
  selftest.py        regen-identity + battery-ingest checks
  manifest.json      per-input sha256 + byte counts + per-seed aggregates
  adv/*.bin          decode-side adversarial vectors (kind=dec)
  README.md          directives, matrix, integration recipe
"""

import hashlib
import json
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(HERE, "manifest.json")
ADV_DIR = os.path.join(HERE, "adv")

DOMAIN = b"LZMESH-BATTERYCORPUS-v1"
N_SEEDS = 77
SELECTORS = ("e00", "e01", "e05", "e09")  # battery mandate; recorded only

# ---------------------------------------------------------------- PRNG ---
# splitmix64, hand-rolled: deterministic across machines/versions forever
# (no random.Random version dependence). Stream keyed by domain + coordinates.

MASK64 = (1 << 64) - 1


def stream_seed(*coords):
    h = hashlib.sha256(DOMAIN + repr(tuple(coords)).encode())
    return int.from_bytes(h.digest()[:8], "little")


class SplitMix:
    __slots__ = ("s",)

    def __init__(self, seed64):
        self.s = seed64 & MASK64

    def next(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK64
        z = self.s
        z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9 & MASK64
        z = (z ^ (z >> 27)) * 0x94D049BB133111EB & MASK64
        return (z ^ (z >> 31)) & MASK64

    def randbelow(self, n):
        # unbiased for our small n via rejection on 64-bit limb
        if n <= 0:
            raise ValueError(n)
        limit = (1 << 64) - ((1 << 64) % n)
        while True:
            v = self.next()
            if v < limit:
                return v % n

    def choice(self, seq):
        return seq[self.randbelow(len(seq))]

    def randbytes(self, n):
        out = bytearray()
        while len(out) < n:
            out += struct.pack("<Q", self.next())
        return bytes(out[:n])


def rng_for(seed, size, family, k):
    return SplitMix(stream_seed(seed, size, family, k))


# --------------------------------------------------------------- sizes ---
# Dense small sweep + T-boundaries from ALLOWED docs only (03 + 02 S1-S5 +
# scaffold sizing rationale) + off-boundary controls. Every boundary value
# appears as exact, -1, +1 (clamped >= 0).

_T_CENTERS = [
    9,      # 03: encoder min useful match 9 (also S3.9.c)
    10,     # 02 S5.5: mode test count<=10
    16,     # 02 S3.5.b: distance batch 16
    21, 22,  # 03 7.8: stored/compressed threshold on pure run
    31,     # 02 S3.9: 5-bit len_short limit 31
    32,     # 02 S4.2.e: scratch 32-byte rounding
    40,     # 02 S3.5.a: Huffman batch 40
    73,     # 02 S5.5.a: Huffman header bit-cost const
    128, 256, 512, 1024, 2048, 4096, 8192,  # 2^k
    3904,   # 02 S5.4.d: 0xf40 encoder scratch mirror
    16384,  # 02 S5.4: 0x4000 budget start + token/length caps
    32768,  # 02 S5.4: doubled budget
    62448,  # 02 S5.4: 0xf3f0 budget cap
    9503, 22028, 48503, 53000,  # 02 S5.4.e: observed block raw sizes
    65536,  # 02 S4.2: 64 KiB scratch figure
    100000, 262144,  # scaffold large tier ceiling
]

_OFF_BOUNDARY = [37, 100, 333, 1000, 5000, 12345, 33333, 99999, 200000]


def build_sizes():
    s = set(range(0, 65))
    for c in _T_CENTERS:
        for v in (c - 1, c, c + 1):
            if v >= 0:
                s.add(v)
    s.update(_OFF_BOUNDARY)
    return sorted(s)


SIZES = build_sizes()

# Boundary size set (for edge-family pairing + matrix report).
_T_SET = set()
for c in _T_CENTERS:
    for v in (c - 1, c, c + 1):
        if v >= 0:
            _T_SET.add(v)


# ------------------------------------------------------------- families --
FAMILIES = ("text", "random", "zeros", "runs", "mixed", "edge")

_WORDS = ("lorem ipsum dolor sit amet fox jumps over lazy dog quartz glyph "
          "fjord waltz jinx pack my box with five dozen liquor jugs "
          "sphinx of black quartz judge my vow binary stream packet frame "
          "window buffer cursor table symbol token length distance literal "
          "match block footer header scratch encode decode verify").split()


def gen_text(rng, size):
    if size == 0:
        return b""
    out = bytearray()
    while len(out) < size:
        w = rng.choice(_WORDS)
        out += w.encode()
        r = rng.randbelow(10)
        out += b"\n\n" if r == 0 else (b"\n" if r <= 2 else b" ")
    return bytes(out[:size])


def gen_random(rng, size):
    if size == 0:
        return b""
    k = rng.choice([2, 4, 16, 256])  # alphabet-restricted + full variants
    if k == 256:
        return rng.randbytes(size)
    alpha = rng.randbytes(k)
    return bytes(rng.choice(alpha) for _ in range(size))


def gen_zeros(rng, size):
    if size == 0:
        return b""
    if rng.randbelow(2) == 0:
        return bytes(size)
    b = bytearray(size)  # near-zero: sparse nonzero cells
    for _ in range(max(1, size // 64)):
        b[rng.randbelow(size)] = rng.randbelow(255) + 1
    return bytes(b)


def gen_runs(rng, size):
    if size == 0:
        return b""
    if rng.randbelow(2) == 0:
        return bytes([rng.randbelow(256)]) * size
    out = bytearray()
    while len(out) < size:
        ln = min(rng.randbelow(size) + 1, size - len(out))
        out += bytes([rng.randbelow(256)]) * ln
    return bytes(out)


def gen_mixed(rng, size):
    if size == 0:
        return b""
    out = bytearray()
    while len(out) < size:
        seg = rng.choice(["run", "period", "rand", "zeros", "text"])
        ln = min(rng.randbelow(1024) + 1, size - len(out))
        if seg == "run":
            out += bytes([rng.randbelow(256)]) * ln
        elif seg == "period":
            p = rng.choice([2, 3, 5, 7, 9, 13, 40])
            unit = rng.randbytes(p)
            out += (unit * ((ln // p) + 1))[:ln]
        elif seg == "rand":
            out += rng.randbytes(ln)
        elif seg == "zeros":
            out += bytes(ln)
        else:
            out += gen_text(rng, ln)
    return bytes(out)


def gen_edge(rng, size):
    # Threshold-adjacent CONTENT: run lengths / periods sitting on 8,9,10,
    # 21,22,31,40 decision edges, tiled to size. Independent construction.
    if size == 0:
        return b""
    out = bytearray()
    edges = [8, 9, 10, 21, 22, 31, 40]
    while len(out) < size:
        ln = min(rng.choice(edges), size - len(out))
        style = rng.randbelow(3)
        if style == 0:
            out += bytes([rng.randbelow(256)]) * ln
        elif style == 1:
            unit = rng.randbytes(rng.choice([1, 2, 3, 9]))
            out += (unit * ((ln // len(unit)) + 1))[:ln]
        else:
            out += rng.randbytes(ln)
    return bytes(out)


_GEN = {"text": gen_text, "random": gen_random, "zeros": gen_zeros,
        "runs": gen_runs, "mixed": gen_mixed, "edge": gen_edge}


def gen_input(seed, size, family, k=0):
    return _GEN[family](rng_for(seed, size, family, k), size)


def input_id(seed, size, family, k=0):
    sfx = "" if k == 0 else f"-v{k}"
    return f"s{seed:02d}-n{size:06d}-{family}{sfx}"


def plan_for_seed(seed):
    """(input_id, size, family, k) rows for one seed. Small sizes get 2
    families, larger get 1 — rotation covers every family at every seed."""
    rows = []
    for i, size in enumerate(SIZES):
        npat = 2 if size < 65 else 1
        for j in range(npat):
            fam = FAMILIES[(i + j + seed) % len(FAMILIES)]
            rows.append((input_id(seed, size, fam, j if npat > 1 else 0),
                         size, fam, j if npat > 1 else 0))
    return rows


# ------------------------------------------- adversarial (kind=dec) ------
# Forged containers built from 02 S2/S3 grammar (allowed reading). All
# small; stored as files. expect: refused | bounded (accept w/ exact bytes).

def _u16(v):
    return struct.pack("<H", v & 0xFFFF)


def _u32(v):
    return struct.pack("<I", v & 0xFFFFFFFF)


# S3.13 worked example (spec bytes, allowed): 'A'x16777216 -> 27 bytes.
S313 = bytes.fromhex(
    "01 00000001 1000 1000 4107fff6ffff00 0900 0100 0500 0100 0000 ff".replace(" ", "")
)


def build_adversarial():
    V = []  # (id, bytes, expect, note)

    def add(i, b, expect, note):
        V.append((i, bytes(b), expect, note))

    # -- raw-block forgeries --
    add("dec-empty", b"", "refused", "zero-length stream")
    add("dec-lone-end", b"\xff", "bounded", "CONTROL: valid empty stream")
    add("dec-end-trailing", b"\xff\x00", "bounded",
        "CONTROL?: trailing byte after END (walk stops at ff)")
    add("dec-badtag-02", b"\x02", "refused", "invalid tag 0x02")
    add("dec-badtag-fe", b"\xfe", "refused", "invalid tag 0xfe")
    add("dec-raw-size0", b"\x00" + _u32(0) + b"\xff", "refused",
        "raw decoded_size=0 violates S2.2/C2")
    add("dec-raw-trunc1", b"\x00\x01", "refused", "raw header truncated")
    add("dec-raw-trunc2", b"\x00" + _u32(4) + b"AB", "refused",
        "raw payload truncated")
    add("dec-raw-maxsize", b"\x00" + _u32(0x7FFFFFFF) + b"A" + b"\xff",
        "refused", "raw claims MAX_SIZE, file tiny")
    add("dec-raw-bit31", b"\x00" + _u32(0x80000000) + b"A" + b"\xff",
        "refused", "raw decoded_size bit31 (OF-02 guard)")
    add("dec-raw-fmax", b"\x00" + _u32(0xFFFFFFFF) + b"A" + b"\xff",
        "refused", "raw decoded_size=0xffffffff")
    add("dec-raw-noend", b"\x00" + _u32(1) + b"A", "refused",
        "raw block, missing END")
    add("dec-raw-badnext", b"\x00" + _u32(1) + b"A\x02", "refused",
        "raw block then invalid tag")

    # -- compressed-header forgeries (shape: tag+u32+u16+u16, 9 hdr) --
    add("dec-comp-trunc", b"\x01\x04\x00", "refused", "comp header truncated")
    add("dec-comp-size0", b"\x01" + _u32(0) + _u16(9) + _u16(9) + b"\xff",
        "refused", "comp decoded_size=0 (C2)")
    add("dec-comp-bso8", b"\x01" + _u32(16) + _u16(8) + _u16(20) + b"\xff",
        "refused", "bitstream_offset<9 (C4)")
    add("dec-comp-bso-gt-fo",
        b"\x01" + _u32(16) + _u16(30) + _u16(20) + b"\xff", "refused",
        "bitstream_offset>footer_offset (C5)")
    add("dec-comp-fo-ge-dec",
        b"\x01" + _u32(20) + _u16(9) + _u16(20) + bytes(30) + b"\xff",
        "refused", "footer_offset>=decoded_size (C6)")
    add("dec-comp-no-tail",
        b"\x01" + _u32(64) + _u16(9) + _u16(9) + bytes(10), "refused",
        "footer+10==remaining, no trailing byte (C7 strict)")
    add("dec-comp-maxtok",
        b"\x01" + _u32(64) + _u16(9) + _u16(9)
        + _u16(0) + _u16(0x4000) + _u16(0) + _u16(0) + _u16(0) + b"\xff",
        "refused", "token_count=0x4000 cap, empty region (C8/C9/scratch)")
    add("dec-comp-tokffff",
        b"\x01" + _u32(64) + _u16(9) + _u16(9)
        + _u16(0) + _u16(0xFFFF) + _u16(0) + _u16(0) + _u16(0) + b"\xff",
        "refused", "token_count=0xffff >> decoded_size (C9)")
    add("dec-comp-tok0",
        b"\x01" + _u32(64) + _u16(9) + _u16(9)
        + _u16(0) + _u16(0) + _u16(1) + _u16(1) + _u16(0) + b"\xff",
        "refused", "token_count=0 (C8)")
    add("dec-comp-dist-gt-tok",
        b"\x01" + _u32(64) + _u16(9) + _u16(9)
        + _u16(0) + _u16(1) + _u16(0) + _u16(0) + _u16(2) + b"\xff",
        "refused", "distance_count>token_count (C12)")
    add("dec-comp-mode3",
        b"\x01" + _u32(64) + _u16(9) + _u16(9)
        + _u16(0x0003) + _u16(1) + _u16(0) + _u16(0) + _u16(0) + b"\xff",
        "refused", "reserved mode value 3 (S2.5.b)")
    add("dec-comp-rsvdhi",
        b"\x01" + _u32(64) + _u16(9) + _u16(9)
        + _u16(0xF000) + _u16(1) + _u16(0) + _u16(0) + _u16(0) + b"\xff",
        "refused-or-ignore", "flags[15:12] nonzero (OF-03 TBC)")
    add("dec-comp-idxbits0",
        b"\x01" + _u32(64) + _u16(9) + _u16(12) + b"\x00\x00\x00" + bytes(10)
        + b"\xff", "refused", "index_bits=0 (S3.3.a range 1..23)")

    # -- S3.13 control + mutations (spec bytes, OUR cuts/flips) --
    add("dec-s313-control", S313, "bounded",
        "CONTROL: S3.13 worked example, must decode to 16MiB A-run")
    for cut in (1, 5, 9, 13, 16, 20, 24, 26):
        add(f"dec-s313-trunc{cut:02d}", S313[:cut], "refused",
            f"S3.13 cut at {cut}/27")
    for off in (0, 1, 5, 9, 16, 26):
        b = bytearray(S313)
        b[off] ^= 0x01
        add(f"dec-s313-flip{off:02d}", bytes(b), "refused-or-corrupt",
            f"S3.13 bitflip LSB at offset {off} (S4.6: may corrupt silently)")

    # -- maxlen escape: extra=0xff + u32 max inside S3.13 length_bytes --
    b = bytearray(S313)
    b[12:16] = _u32(0xFFFFFFFF)  # length_bytes u32 slot (S3.13 offsets 12..15)
    add("dec-s313-maxlen", bytes(b), "refused",
        "length escape u32=0xffffffff overflows decoded_size (C17)")

    # -- garbage streams (fresh PRNG, uninterpretable) --
    g = SplitMix(stream_seed("adv-garbage"))
    for n in (16, 64, 256):
        add(f"dec-garbage-{n}", g.randbytes(n), "refused",
            f"{n} fresh random bytes as stream")
    return V


# --------------------------------------------------------------- manifest --
def sha256(b):
    return hashlib.sha256(b).hexdigest()


def build_manifest(write_adv=True):
    inputs = []
    per_seed = []
    total_bytes = 0
    for seed in range(N_SEEDS):
        seed_h = hashlib.sha256()
        seed_bytes = 0
        n_in = 0
        for iid, size, fam, k in plan_for_seed(seed):
            data = gen_input(seed, size, fam, k)
            assert len(data) == size, (iid, len(data), size)
            h = sha256(data)
            inputs.append({"id": iid, "seed": seed, "size": size,
                           "family": fam, "k": k, "kind": "enc",
                           "sha256": h, "bytes": len(data)})
            seed_h.update(bytes.fromhex(h))
            seed_bytes += len(data)
            n_in += 1
        per_seed.append({"seed": seed, "inputs": n_in, "bytes": seed_bytes,
                         "sha256": seed_h.hexdigest()})
        total_bytes += seed_bytes
    adv = []
    adv_bytes = 0
    if write_adv:
        os.makedirs(ADV_DIR, exist_ok=True)
        for aid, blob, expect, note in build_adversarial():
            fn = os.path.join(ADV_DIR, aid + ".bin")
            with open(fn, "wb") as f:
                f.write(blob)
            adv.append({"id": aid, "kind": "dec", "file": "adv/" + aid + ".bin",
                        "expect": expect, "note": note,
                        "sha256": sha256(blob), "bytes": len(blob)})
            adv_bytes += len(blob)
    man = {"version": "batterycorpus-v1", "domain": DOMAIN.decode(),
           "seeds": N_SEEDS, "selectors": list(SELECTORS),
           "families": list(FAMILIES), "sizes": SIZES,
           "t_boundary_sizes": sorted(_T_SET),
           "off_boundary_sizes": _OFF_BOUNDARY,
           "counts": {"enc_inputs": len(inputs), "enc_bytes": total_bytes,
                       "adv_inputs": len(adv), "adv_bytes": adv_bytes},
           "per_seed": per_seed, "inputs": inputs, "adversarial": adv}
    return man


def main():
    man = build_manifest(write_adv=True)
    with open(MANIFEST, "w") as f:
        json.dump(man, f, indent=1)
    c = man["counts"]
    print(f"seeds={man['seeds']} enc_inputs={c['enc_inputs']} "
          f"enc_bytes={c['enc_bytes']} adv={c['adv_inputs']} "
          f"adv_bytes={c['adv_bytes']}")
    print(f"manifest={MANIFEST} "
          f"({os.path.getsize(MANIFEST)} bytes)")
    print(f"sizes={len(man['sizes'])} fams={man['families']}")


if __name__ == "__main__":
    sys.exit(main())
