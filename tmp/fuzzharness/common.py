#!/usr/bin/env python3
"""fuzzharness common — shared byte-pipe runner + corpus + finding helpers.

Black-box only: both sides are opaque byte functions behind the battery
CLI contract (<cli> enc|dec <selector-hex>, stdin/stdout bytes, exit
0/10, DECODE_SIZE for dec). NO codec logic, NO format constants.

Stdlib only. Format-agnostic.
"""

import hashlib
import json
import os
import random
import signal
import subprocess

EXIT_REFUSED = 10
DEFAULT_TIMEOUT = 60

PATTERNS = ("run", "period", "alphabet", "random", "textlike", "sparse")

# Reuses battery taxonomy buckets (see stage6scaf VERDICT.md):
# ENC_DIFF, ENC_ZERO_ASYM, DEC_DIFF, DEC_ZERO_ASYM, CROSS_FAIL,
# ROUNDTRIP_FAIL, ORACLE_BAD, NONDET, CRASH, TIMEOUT.


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def signo_name(code):
    """Map negative returncode to signal name, e.g. -11 -> SIGSEGV."""
    if code >= 0:
        return "exit-%d" % code
    try:
        return signal.Signals(-code).name
    except ValueError:
        return "SIG%d" % -code


def run_case(argv, op, selector, data, dec_size=None, timeout=DEFAULT_TIMEOUT):
    """Run one CLI case in a fresh child proc.

    Returns dict(status, out, detail):
      ok      exit 0; out holds stdout bytes
      refused exit 10; codec returned 0
      crash   signal / other exit; detail has returncode + signame + stderr head
      timeout per-invocation timeout exceeded
    """
    cmd = list(argv) + [op, format(selector, "x")]
    env = None
    if op == "dec":
        env = dict(os.environ, DECODE_SIZE=str((dec_size or 0) + 1024))
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "out": b"", "detail": "timeout>%ss" % timeout}
    except (OSError, ValueError) as e:
        return {"status": "crash", "out": b"",
                "detail": "spawn-fail: %s" % str(e)[:200]}
    if p.returncode == 0:
        return {"status": "ok", "out": p.stdout, "detail": ""}
    if p.returncode == EXIT_REFUSED:
        return {"status": "refused", "out": b"", "detail": ""}
    return {"status": "crash", "out": b"",
            "detail": "rc=%d/%s stderr=%s" % (
                p.returncode, signo_name(p.returncode),
                p.stderr[:300].decode("utf8", "replace"))}


class Side:
    """One byte-pipe CLI under test."""

    def __init__(self, argv, timeout=DEFAULT_TIMEOUT):
        self.argv = list(argv)
        self.timeout = timeout

    def run(self, op, selector, data, dec_size=None):
        r = run_case(self.argv, op, selector, data, dec_size, self.timeout)
        return (r["status"], r["out"], r["detail"])


def gen_input(rng, size, pattern):
    """Seeded structured input. Same generator shape as battery corpus."""
    if size == 0:
        return b""
    if pattern == "run":
        return bytes([rng.randrange(256)]) * size
    if pattern == "period":
        p = rng.choice([1, 2, 3, 4, 8, 16, 64])
        unit = bytes(rng.randrange(256) for _ in range(p))
        return (unit * ((size // p) + 1))[:size]
    if pattern == "alphabet":
        k = rng.choice([2, 4, 16, 256])
        alpha = bytes(rng.randrange(256) for _ in range(k))
        return bytes(rng.choice(alpha) for _ in range(size))
    if pattern == "random":
        return bytes(rng.randrange(256) for _ in range(size))
    if pattern == "textlike":
        words = ["the", "mesh", "block", "token", "stream", "Apple", "codec",
                 "battery", "seed", "diverge", "bytes", "encode", "decode"]
        out = bytearray()
        while len(out) < size:
            out += rng.choice(words).encode() + b" "
        return bytes(out[:size])
    if pattern == "sparse":
        b = bytearray(size)
        for _ in range(max(1, size // 64)):
            b[rng.randrange(size)] = rng.randrange(1, 256)
        return bytes(b)
    raise ValueError(pattern)


def structured_inputs(seed, sizes, patterns=PATTERNS):
    """Yield (input_id, bytes) deterministically from seed."""
    rng = random.Random(seed)
    for i, size in enumerate(sizes):
        pat = patterns[(i + seed) % len(patterns)]
        yield (f"s{seed:02d}-n{size}-{pat}", gen_input(rng, size, pat))


def write_finding(fh, finding):
    fh.write(json.dumps(finding) + "\n")
    fh.flush()


def dump_summary(out_dir, summary):
    with open(os.path.join(out_dir, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)


def extract_dut_argvs(argv, dut_opts, known_opts):
    """Pre-split raw argv so DUT CLIs may carry their own flags.

    Tokens after --oracle/--port/--cmd are swallowed verbatim until the
    next framework-level flag (member of known_opts). Returns
    (stripped_argv, {opt: dut_argv}). Callers parse stripped_argv with
    argparse, then replace the placeholder with the stashed DUT argv.
    """
    stashed, out, i = {}, [], 0
    n = len(argv)
    while i < n:
        tok = argv[i]
        if tok in dut_opts:
            i += 1
            dut = []
            while i < n and argv[i] not in known_opts:
                dut.append(argv[i])
                i += 1
            stashed[tok] = dut
            out += [tok, "@@%s@@" % tok.strip("-").upper()]
        else:
            out.append(tok)
            i += 1
    return out, stashed
