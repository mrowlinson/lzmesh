#!/usr/bin/env python3
"""Differential-driver corpus builder (clean-room track, 03 section 7.8 ladder).

Generates ONLY this lane's files under inputs/ (+ MANIFEST.md alongside).
Does NOT build LxD sweep files or random-alphabet files (sibling lanes).

Semantics (documented, deterministic):
  run_A_n<N>   : b"A" * N              (length N; N=0 -> empty file)
  run_AB_n<N>  : b"AB" * N             (length 2N; python repeat-count semantics)
  period_p<P>  : unit bytes(0x30+i for i in range(P)), tiled + truncated to L
                 (unit bytes all distinct -> minimal period exactly P)
  lit_*        : tiny literal files; canonical 1/2/3-byte ASCII + 00/FF variants
  lorem/code/csv/json : structured families, prefix-nested
                 (4K file = first 4K of 64K file = first 64K of 1M file);
                 byte-exact via truncation, may end mid-token/row/line.

Regenerate:  python3 gen.py   (from this directory; stdlib only)
Seeds: CODE_SEED=0xC0DE01, CSV_SEED=0xC57E77, JSON_SEED=0x150909 (see below).
"""
import hashlib
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "inputs"

N_LADDER = list(range(0, 41)) + [64, 256, 1024, 65536, 1048576]
PERIODS = [3, 4, 8, 16, 64]
PERIOD_LENS = [1024, 65536]
STRUCT_LENS = [4096, 65536, 1048576]
MAXLEN = max(STRUCT_LENS)

CODE_SEED = 0xC0DE01
CSV_SEED = 0xC57E77
JSON_SEED = 0x150909

LOREM_WORDS = (
    "Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor "
    "incididunt ut labore et dolore magna aliqua Ut enim ad minim veniam quis nostrud "
    "exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat Duis aute "
    "irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla "
    "pariatur Excepteur sint occaecat cupidatat non proident sunt in culpa qui officia "
    "deserunt mollit anim id est laborum Sed ut perspiciatis unde omnis iste natus error "
    "sit voluptatem accusantium doloremque laudantium totam rem aperiam eaque ab illo "
    "inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo"
).split()

CODE_KW = ["fn", "let", "mut", "if", "else", "for", "while", "return", "struct",
           "impl", "match", "const", "type", "pub", "use", "mod", "enum", "trait",
           "where", "loop", "break", "continue", "as", "ref", "self", "Self",
           "move", "async", "await"]
CODE_ID = ["alpha", "beta", "gamma", "delta", "node", "mesh", "block", "codec",
           "table", "symbol", "cursor", "scratch", "buffer", "length", "distance",
           "window", "token", "stream", "header", "footer", "encode", "decode",
           "huffman", "match", "literal", "offset"]
CODE_OP = ["=", "==", "!=", "+", "-", "*", "/", "%", "&", "|", "^", "<<", ">>",
           "&&", "||", "!", "<", ">", "<=", ">=", "->", "=>", "::", ":", ";",
           ",", ".", "..", "{", "}", "(", ")", "[", "]"]
CODE_LIT = ["0", "1", "2", "7", "9", "42", "255", "1024", "65536", "0xE05",
            "0xFF", '"str"', "'c'", "true", "false", "3.14"]

CSV_NAMES = ["ada", "grace", "alan", "Edsger", "barbara", "dennis", "ken",
             "linus", "bjarne", "anders"]
CSV_COLORS = ["red", "green", "blue", "alpha", "beta", "gamma"]

JSON_WORDS = ["mesh", "block", "codec", "table", "symbol", "cursor", "window",
              "token", "stream", "header", "footer", "encode", "decode",
              "literal", "offset", "scratch"]


def w(name: str, data: bytes) -> tuple:
    p = OUT / name
    p.write_bytes(data)
    return (name, len(data), hashlib.sha256(data).hexdigest())


def build_lorem(n: int) -> bytes:
    buf = bytearray()
    rep = 0
    words = LOREM_WORDS
    k = len(words)
    while len(buf) < n:
        rot = (rep * 7) % k
        sent = " ".join(words[(rot + i) % k] for i in range(k))
        buf += (sent + "\n").encode("ascii")
        rep += 1
    return bytes(buf[:n])


def build_code(n: int) -> bytes:
    rng = random.Random(CODE_SEED)
    buf = bytearray()
    col = 0
    while len(buf) < n:
        r = rng.random()
        if r < 0.30:
            tok = rng.choice(CODE_KW)
        elif r < 0.60:
            tok = rng.choice(CODE_ID)
        elif r < 0.85:
            tok = rng.choice(CODE_OP)
        else:
            tok = rng.choice(CODE_LIT)
        sep = " "
        col += 1
        if col >= 8 and rng.random() < 0.5:
            sep = "\n" + (" " * (4 * rng.randint(0, 3)))
            col = 0
        elif tok in ("{", ";", "}"):
            sep = "\n" + (" " * (4 * rng.randint(0, 2)))
            col = 0
        buf += (tok + sep).encode("ascii")
    return bytes(buf[:n])


def build_csv(n: int) -> bytes:
    rng = random.Random(CSV_SEED)
    buf = bytearray(b"id,name,score,active,color\n")
    i = 0
    while len(buf) < n:
        row = "%d,%s%d,%.2f,%s,%s\n" % (
            i, rng.choice(CSV_NAMES), i % 1000,
            rng.randint(0, 100000) / 100.0,
            rng.choice(["true", "false"]),
            rng.choice(CSV_COLORS))
        buf += row.encode("ascii")
        i += 1
    return bytes(buf[:n])


def build_json(n: int) -> bytes:
    rng = random.Random(JSON_SEED)
    buf = bytearray()
    i = 0
    while len(buf) < n:
        obj = {
            "id": i,
            "name": "%s-%d" % (rng.choice(JSON_WORDS), i),
            "tags": sorted(rng.sample(JSON_WORDS, rng.randint(1, 4))),
            "score": round(rng.randint(0, 100000) / 100.0, 2),
            "active": bool(rng.getrandbits(1)),
            "meta": {"a": rng.randint(0, 2**31 - 1),
                     "b": rng.choice(JSON_WORDS)},
        }
        buf += (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")
        i += 1
    return bytes(buf[:n])


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []

    # 1. runs
    for n in N_LADDER:
        rows.append(w("run_A_n%07d.bin" % n, b"A" * n))
    for n in N_LADDER:
        rows.append(w("run_AB_n%07d.bin" % n, b"AB" * n))

    # 2a. fixed-period patterns
    for p in PERIODS:
        unit = bytes(0x30 + i for i in range(p))
        for ln in PERIOD_LENS:
            rows.append(w("period_p%02d_len%06d.bin" % (p, ln),
                          (unit * ((ln // p) + 1))[:ln]))

    # 2b. one/two/three-literal files (canonical ASCII + 00/FF variants)
    rows.append(w("lit_1_A.bin", b"A"))
    rows.append(w("lit_2_AB.bin", b"AB"))
    rows.append(w("lit_3_ABC.bin", b"ABC"))
    rows.append(w("lit_1_00.bin", b"\x00"))
    rows.append(w("lit_1_FF.bin", b"\xff"))
    rows.append(w("lit_2_00.bin", b"\x00" * 2))
    rows.append(w("lit_2_FF.bin", b"\xff" * 2))
    rows.append(w("lit_3_00.bin", b"\x00" * 3))
    rows.append(w("lit_3_FF.bin", b"\xff" * 3))

    # 2c. structured texts (prefix-nested per family)
    fams = [("lorem", "txt", build_lorem, "word-rotation"),
            ("code", "txt", build_code, "seed=0xC0DE01"),
            ("csv", "csv", build_csv, "seed=0xC57E77"),
            ("json", "ndjson", build_json, "seed=0x150909")]
    for fam, ext, fn, seednote in fams:
        full = fn(MAXLEN)
        for ln in STRUCT_LENS:
            rows.append(w("%s_%06d.%s" % (fam, ln, ext), full[:ln]))

    rows.sort()
    total = sum(b for _, b, _ in rows)

    gen = {
        "run_A": 'b"A"*N',
        "run_AB": 'b"AB"*N (len 2N)',
        "period": "unit=bytes(0x30+i), tiled+truncated",
        "lit": "fixed bytes (see filename)",
        "lorem": "lorem word-rotation, prefix-nested",
        "code": "token soup seed=0xC0DE01, prefix-nested",
        "csv": "csv rows seed=0xC57E77, prefix-nested",
        "json": "ndjson docs seed=0x150909, prefix-nested",
    }

    def gennote(name: str) -> str:
        for k in ("run_AB", "run_A", "period", "lit", "lorem", "code", "csv", "json"):
            if name.startswith(k):
                return gen[k]
        return "?"

    lines = ["# Corpus manifest (differential-driver lane)",
             "",
             "Generator: `python3 gen.py` run in this directory (stdlib only).",
             "Regenerates inputs/ and this file deterministically.",
             "NOT built here (sibling lanes): LxD sweep files, random-alphabet files.",
             "",
             "Semantics: run_A len=N; run_AB len=2N; period minimal period exact;",
             "structured families prefix-nested, byte-exact via truncation",
             "(may end mid-token/row/line).",
             "",
             "| file | bytes | sha256 | generator |",
             "|---|---|---|---|"]
    for name, nb, h in rows:
        lines.append("| %s | %d | %s | %s |" % (name, nb, h, gennote(name)))
    lines += ["",
              "FILES=%d BYTES=%d" % (len(rows), total),
              ""]
    (HERE / "MANIFEST.md").write_text("\n".join(lines), encoding="utf-8")
    print("FILES=%d BYTES=%d" % (len(rows), total))


if __name__ == "__main__":
    main()
