#!/usr/bin/env python3
"""Byte-level mutation operators for the decode fuzzer.

Format-agnostic: raw ops on opaque bytes. No codec logic, no constants.
Deterministic given the caller's rng. Each op returns (mut_name, bytes).
"""

import random


def _flip_bit(rng, b, n=1):
    b = bytearray(b)
    for _ in range(n):
        if not b:
            break
        i = rng.randrange(len(b))
        b[i] ^= 1 << rng.randrange(8)
    return bytes(b)


def _flip_byte(rng, b, n=1):
    b = bytearray(b)
    for _ in range(n):
        if not b:
            break
        b[rng.randrange(len(b))] = rng.randrange(256)
    return bytes(b)


OPS = {}


def _op(name):
    def deco(fn):
        OPS[name] = fn
        return fn
    return deco


@_op("bit1")
def _bit1(rng, b):
    return _flip_bit(rng, b, 1) if b else b"X"


@_op("bit3")
def _bit3(rng, b):
    return _flip_bit(rng, b, 3) if b else b"XYZ"


@_op("byte1")
def _byte1(rng, b):
    return _flip_byte(rng, b, 1) if b else b"\x00"


@_op("byte4")
def _byte4(rng, b):
    return _flip_byte(rng, b, 4) if b else b"\x00\xff\x00\xff"


@_op("trunc1")
def _trunc1(rng, b):
    return b[:-1] if b else b""


@_op("truncN")
def _truncN(rng, b):
    if not b:
        return b""
    return b[:rng.randrange(len(b))]


@_op("trunc_half")
def _trunc_half(rng, b):
    return b[:len(b) // 2]


@_op("empty")
def _empty(rng, b):
    return b""


@_op("onebyte")
def _onebyte(rng, b):
    return bytes([rng.randrange(256)])


@_op("head_cut")
def _head_cut(rng, b):
    if not b:
        return b""
    return b[rng.randrange(1, len(b) + 1):]


@_op("append_garbage")
def _append_garbage(rng, b):
    return b + bytes(rng.randrange(256) for _ in range(rng.choice([1, 4, 64])))


@_op("prepend_garbage")
def _prepend_garbage(rng, b):
    return bytes(rng.randrange(256) for _ in range(rng.choice([1, 4, 16]))) + b


@_op("splice_del")
def _splice_del(rng, b):
    if len(b) < 2:
        return b""
    i = rng.randrange(len(b))
    j = rng.randrange(i + 1, min(len(b) + 1, i + 65))
    return b[:i] + b[j:]


@_op("splice_ins")
def _splice_ins(rng, b):
    i = rng.randrange(len(b) + 1)
    chunk = bytes(rng.randrange(256) for _ in range(rng.choice([1, 8, 64])))
    return b[:i] + chunk + b[i:]


@_op("swap2")
def _swap2(rng, b):
    if len(b) < 2:
        return b[::-1] if b else b""
    b = bytearray(b)
    i, j = rng.randrange(len(b)), rng.randrange(len(b))
    b[i], b[j] = b[j], b[i]
    return bytes(b)


@_op("dup_concat")
def _dup_concat(rng, b):
    return b + b


@_op("zeros")
def _zeros(rng, b):
    return bytes(len(b)) if b else b"\x00"


@_op("ff_fill")
def _ff_fill(rng, b):
    return b"\xff" * len(b) if b else b"\xff"


MUT_NAMES = sorted(OPS)


def mutate(rng, data, idx):
    """Deterministic pick: rotate ops, rng drives operands."""
    name = MUT_NAMES[idx % len(MUT_NAMES)]
    return name, OPS[name](rng, data)


def mutate_layered(rng, data, idx, layers=3):
    """Apply `layers` stacked mutations; name joins op names with '+'."""
    names = []
    b = data
    for k in range(layers):
        n, b = mutate(rng, b, idx + k)
        names.append(n)
    return "+".join(names), b


if __name__ == "__main__":
    rng = random.Random(0)
    sample = bytes(range(64))
    for i in range(len(MUT_NAMES)):
        n, m = mutate(rng, sample, i)
        print("%-14s %d -> %d bytes" % (n, len(sample), len(m)))
