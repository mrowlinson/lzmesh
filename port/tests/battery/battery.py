#!/usr/bin/env python3
# SPDX-License-Identifier: 0BSD
"""Stage-6 divergence battery framework — black-box, format-agnostic.

Compares two byte-pipe CLIs (Apple oracle vs port) over a seeded corpus.
Treats both sides as opaque byte functions: stdin bytes in, stdout bytes
out, exit code out. NO codec logic, NO format constants, NO tag parsing.

Adapter contract (both CLIs):
    <cmd> enc <selector-hex>   # stdin: raw input, stdout: encoded bytes
    <cmd> dec <selector-hex>   # stdin: encoded bytes, stdout: decoded bytes
    exit 0  -> success, stdout holds output bytes
    exit 10 -> codec returned 0 (refused), stdout ignored
    else    -> harness/adapter failure (counts against the SIDE, not the test)
    dec ops get DECODE_SIZE env = expected output length + slack.

Cell matrix per (seed, input, selector):
    ENC      oracle_enc(input) vs port_enc(input)          # byte-identity, encode
    DEC_A    oracle_dec(A) vs port_dec(A), A=oracle_enc    # decode Apple bytes
    DEC_P    oracle_dec(P) vs port_dec(P), P=port_enc      # decode port bytes
    ROUND    port round-trip == input; oracle round-trip  # sanity + self-consistency
    DETERM   enc twice per side -> identical               # determinism

Usage:
    battery.py --oracle ./oracle_probe --port ./port_cli --out results/a
    battery.py --seeds 77 --tier full ...
    battery.py --selftest   # loopback adapters, proves framework with zero codec
"""

import argparse
import base64
import hashlib
import json
import os
import plistlib
import random
import subprocess
import sys
import time

EXIT_REFUSED = 10          # codec returned 0 (clean refusal, not a crash)
DEFAULT_TIMEOUT = 60       # seconds per single CLI invocation
DEFAULT_SEEDS = 77

# Size classes. Dense small sweep (catches degenerate + threshold behaviour
# without naming any threshold), powers-of-two +/-1, then larger tiers.
SIZES_SMALL = list(range(0, 65))
SIZES_MID = [65, 100, 127, 128, 129, 255, 256, 257, 511, 512, 513,
             1000, 1024, 1025, 4095, 4096, 4097]
SIZES_LARGE = [9999, 16384, 32768, 65535, 65536, 65537, 100000, 262144]

PATTERNS = ("run", "period", "alphabet", "random", "textlike", "sparse")

# XL addition (1.0.1 large-input battery; corpus-only, smoke/full untouched):
# sizes the full tier never covers (256 KiB - 2 MiB) x legacy + large-shape
# patterns. Same seed yields same bytes on any machine. New cells are
# additive; comparison/classification untouched (F6 precedent).
SIZES_XL = [262144, 524288, 786432, 1048576, 2097152]
XL_PATTERNS = PATTERNS + ("krun", "longrun", "html", "json", "mixedseg",
                          "repnoise", "prose")

# F6 E2-class coverage (LANE-E2 / HINT-SPARSEPOS-R1 fact1): deterministic
# single-outlier vectors. Additive to the full tier only; the smoke tier is
# untouched (gate stays 1232 cells) and the legacy full-tier rotation is
# untouched (same seed yields same legacy bytes in same order; F6 vectors
# append after and consume no rng state).
E2_FIXED = ((27, 12), (31, 16), (31, 17), (31, 18), (31, 19),
            (33, 18), (33, 19), (34, 19))
E2_SWEEP_NS = tuple(range(16, 41))
E2_SPARSEPOS_BG = (0x00, 0xFF, 0x42)
E2_SPARSEPOS_POX = (0x01, 0x41, 0xFF, 0x7F)

# --- divergence taxonomy: every bucket is observable-only -------------------
# FAIL buckets (block ship, threshold 0 — see VERDICT.md):
#   ENC_DIFF        both encoded, bytes differ
#   ENC_ZERO_ASYM   exactly one side refused to encode
#   DEC_DIFF        both decoded, bytes differ (on Apple bytes or port bytes)
#   DEC_ZERO_ASYM   exactly one side refused to decode
#   CROSS_FAIL      decoded output != original input (wrong bytes, right size or not)
#   ROUNDTRIP_FAIL  a side does not round-trip its own output
#   ORACLE_BAD      Apple itself failed to round-trip (invalidates battery, not port)
#   NONDET          same side+input encoded twice -> different bytes
#   CRASH           signal / traceback / harness error on either side
#   TIMEOUT         per-invocation timeout exceeded
# PASS: IDENTICAL (bytes equal, both succeeded, round-trips hold).

FAIL_BUCKETS = {"ENC_DIFF", "ENC_ZERO_ASYM", "DEC_DIFF", "DEC_ZERO_ASYM",
                "CROSS_FAIL", "ROUNDTRIP_FAIL", "ORACLE_BAD", "NONDET",
                "CRASH", "TIMEOUT"}


class Side:
    """One byte-pipe CLI under test."""

    def __init__(self, argv, timeout=DEFAULT_TIMEOUT):
        self.argv = argv
        self.timeout = timeout

    def run(self, op, selector, data, dec_size=None):
        """Returns (status, out_bytes). status in {ok, refused, crash, timeout}."""
        cmd = self.argv + [op, format(selector, "x")]
        env = None
        if op == "dec":
            # Buffer API needs destination capacity up front. Expected output
            # is the original input length; +slack so over-long decodes are
            # observable (and still fail comparison) instead of truncated.
            env = dict(os.environ, DECODE_SIZE=str((dec_size or 0) + 1024))
        try:
            p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, timeout=self.timeout,
                               env=env)
        except subprocess.TimeoutExpired:
            return ("timeout", b"")
        if p.returncode == 0:
            return ("ok", p.stdout)
        if p.returncode == EXIT_REFUSED:
            return ("refused", b"")
        return ("crash", p.stderr[:512])


class LoopbackSide:
    """Self-test adapter: enc prepends marker, dec strips it. Zero codec."""

    def __init__(self, tag=b"LB", sabotage=False):
        self.tag = tag
        self.sabotage = sabotage
        self.calls = 0

    def run(self, op, selector, data, dec_size=None):
        self.calls += 1
        if op == "enc":
            out = self.tag + data
            if self.sabotage and self.calls % 2 == 0:
                out += b"!"
            return ("ok", out)
        if data.startswith(self.tag):
            return ("ok", data[len(self.tag):])
        return ("refused", b"")


# --- seeded corpus ------------------------------------------------------------

def gen_input(rng, size, pattern):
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


def gen_single_pox(size, pos, bg=0x00, pox=0x41):
    """One outlier at pos over a flat background. Closed form, no rng."""
    b = bytearray([bg]) * size
    b[pos] = pox
    return bytes(b)


# --- XL large-shape generators (tier "large" only) ---------------------------
# Deterministic from the caller's rng; no other tier calls these.

def gen_krun(rng, size):
    """Clean k-runs: k>=2 runs, every run >=3, adjacent values differ."""
    k = rng.choice([2, 3, 5, 8, 11, 20, 64, 256, 1024])
    k = min(k, size // 3)
    base = size // k
    out = bytearray()
    prev = None
    for i in range(k):
        v = rng.randrange(256)
        while v == prev:
            v = rng.randrange(256)
        prev = v
        ln = base + rng.randrange(-(base // 4), base // 4 + 1) if base >= 8 \
            else base
        ln = max(3, ln if i < k - 1 else size - len(out))
        out += bytes([v]) * ln
    return bytes(out[:size]) if len(out) >= size else \
        bytes(out + bytes([(prev + 1) % 256]) * (size - len(out)))


def gen_longrun(rng, size):
    """Few very long runs (k=2..8, equal lengths)."""
    k = rng.choice([2, 3, 4, 5, 6, 7, 8])
    base = size // k
    out = bytearray()
    prev = None
    for i in range(k):
        v = rng.randrange(256)
        while v == prev:
            v = rng.randrange(256)
        prev = v
        ln = base if i < k - 1 else size - len(out)
        out += bytes([v]) * ln
    return bytes(out)


def gen_html(rng, size):
    """HTML-ish: nested tags with varying ids/classes/text."""
    tags = ["div", "span", "p", "a", "li", "ul", "section", "article",
            "header", "footer", "nav", "main", "aside", "h1", "h2"]
    words = ["lorem", "ipsum", "dolor", "sit", "amet", "consectetur",
             "adipiscing", "elit", "sed", "do", "eiusmod", "tempor"]
    out = bytearray()
    uid = 0
    while len(out) < size:
        t = rng.choice(tags)
        uid += 1
        cls = rng.choice(["row", "col", "item", "active", "hidden",
                          "main", "side"])
        txt = " ".join(rng.choice(words)
                       for _ in range(rng.randrange(2, 9)))
        out += ('<%s id="n%d" class="%s">%s</%s>\n'
                % (t, uid, cls, txt, t)).encode()
    return bytes(out[:size])


def gen_json(rng, size):
    """JSON-ish: array of records with varying fields."""
    names = ["amy", "bob", "cid", "dan", "eve", "fin", "gus", "hal",
             "ivy", "jay", "kim", "leo"]
    out = bytearray(b"[")
    i = 0
    while len(out) < size:
        rec = ('{"id":%d,"name":"%s%d","score":%.3f,"tags":["%s","%s"],'
               '"active":%s},'
               % (i, rng.choice(names), i, rng.random() * 100,
                  rng.choice(names), rng.choice(names),
                  "true" if rng.randrange(2) else "false")).encode()
        out += rec
        i += 1
    out[-1:] = b"]"
    return bytes(out[:size])


def gen_mixedseg(rng, size):
    """Alternating 32 KiB compressible / incompressible segments."""
    words = ["the", "mesh", "block", "token", "stream", "Apple", "codec",
             "battery", "seed", "diverge", "bytes", "encode", "decode"]
    out = bytearray()
    seg = 0
    while len(out) < size:
        n = min(32768, size - len(out))
        if seg % 2 == 0:
            frag = bytearray()
            while len(frag) < n:
                frag += rng.choice(words).encode() + b" "
            out += frag[:n]
        else:
            out += bytes(rng.randrange(256) for _ in range(n))
        seg += 1
    return bytes(out)


def gen_repnoise(rng, size):
    """One random block tiled over the input + ~0.2% noise bytes."""
    blen = rng.choice([1024, 4096, 16384, 65536])
    blk = bytes(rng.randrange(256) for _ in range(blen))
    out = bytearray((blk * ((size // blen) + 1))[:size])
    for _ in range(max(1, size // 500)):
        out[rng.randrange(size)] = rng.randrange(256)
    return bytes(out)


def gen_prose(rng, size):
    """Natural-language-ish: larger vocab + punctuation + newlines."""
    words = ["the", "quick", "brown", "fox", "jumps", "over", "lazy",
             "dog", "apple", "mesh", "codec", "stream", "block",
             "packet", "server", "client", "cache", "buffer", "window",
             "match", "literal", "token", "distance", "length",
             "entropy", "huffman", "parse", "finder", "battery",
             "oracle", "conformance", "release", "notes", "report",
             "summer", "winter", "river", "mountain", "forest",
             "garden", "window", "candle", "paper", "pencil", "table",
             "chair", "music", "dance", "story", "dream", "light"]
    out = bytearray()
    while len(out) < size:
        sent = " ".join(rng.choice(words).capitalize()
                        if j == 0 else rng.choice(words)
                        for j in range(rng.randrange(5, 15)))
        out += (sent + rng.choice([". ", "! ", "? ", ".\n"])).encode()
    return bytes(out[:size])


XL_GEN = {"krun": gen_krun, "longrun": gen_longrun, "html": gen_html,
          "json": gen_json, "mixedseg": gen_mixedseg,
          "repnoise": gen_repnoise, "prose": gen_prose}


# --- webarchive tier (tier "webarchive" only) --------------------------------
# E01-class coverage: binary-plist webarchives whose main resource is HTML
# prose with one inline rnd->b64 blob (the 50KB+ base64 trigger), plus 1-3
# CSS/PNG-like subresources. Corpus-only addition; smoke/full/large bytes
# untouched (own elif + return below, own shapes, XL precedent).
WA_SHAPES = (
    # (tag, plist_target, b64_rnd_bytes, ((kind, size), ...))
    ("200k", 200_000, 50_000,
     (("css", 8192),)),
    ("300k", 300_000, 75_000,
     (("css", 10240), ("png", 20480))),
    ("500k", 500_000, 100_000,
     (("css", 15360), ("png", 40960))),
    ("750k", 750_000, 150_000,
     (("css", 12288), ("png", 30720), ("css", 8192))),
    ("1m", 1_000_000, 200_000,
     (("css", 20480), ("png", 51200), ("png", 30720))),
    ("1.5m", 1_500_000, 300_000,
     (("css", 20480), ("png", 61440), ("css", 15360))),
)

WA_WORDS = ("the", "quick", "brown", "fox", "jumps", "over", "lazy",
            "dog", "apple", "mesh", "codec", "stream", "block",
            "packet", "server", "client", "cache", "buffer", "window",
            "match", "literal", "token", "distance", "length",
            "entropy", "huffman", "parse", "finder", "battery",
            "oracle", "conformance", "release", "notes", "report",
            "summer", "winter", "river", "mountain", "forest",
            "garden", "window", "candle", "paper", "pencil", "table",
            "chair", "music", "dance", "story", "dream", "light")


def gen_wa_html(rng, size):
    """HTML article: prose sentences in <p> with inline tags."""
    out = bytearray(
        b"<html><head><title>Article</title></head><body><article>")
    uid = 0
    while len(out) < size:
        words = [rng.choice(WA_WORDS)
                 for _ in range(rng.randrange(5, 15))]
        words[0] = words[0].capitalize()
        sent = " ".join(words) + rng.choice([". ", "! ", "? "])
        uid += 1
        wrap = rng.randrange(4)
        if wrap == 0:
            out += b"<p><b>" + sent.encode() + b"</b></p>"
        elif wrap == 1:
            out += (f'<p><a href="https://example.com/p{uid}">'
                    f"{sent}</a></p>").encode()
        else:
            out += b"<p>" + sent.encode() + b"</p>"
    out += b"</article></body></html>"
    return bytes(out)


def gen_wa_css(rng, size):
    """CSS-like: numbered rules with varying colors/sizes."""
    out = bytearray()
    i = 0
    while len(out) < size:
        out += (".c%d{color:#%06x;margin:%dpx;padding:%dpx;"
                "font-size:%dpx}\n"
                % (i, rng.randrange(0x1000000), rng.randrange(48),
                   rng.randrange(48), rng.randrange(8, 33))).encode()
        i += 1
    return bytes(out[:size])


def gen_wa_png(rng, size):
    """PNG-like: magic + rng bytes (no external files)."""
    return (b"\x89PNG\r\n\x1a\n"
            + bytes(rng.randrange(256) for _ in range(size - 8)))


def gen_webarchive(rng, seed, tag, target, rndsz, subs):
    """Binary-plist webarchive: HTML prose + 1 inline rnd->b64 blob + subs.

    Deterministic from rng; stdlib only. HTML budget fills whatever the
    base64 blob + subresources leave of the plist target."""
    sub_blobs = []
    for kind, size in subs:
        if kind == "css":
            sub_blobs.append(("text/css", gen_wa_css(rng, size)))
        else:
            sub_blobs.append(("image/png", gen_wa_png(rng, size)))
    b64 = base64.b64encode(bytes(rng.randrange(256)
                                 for _ in range(rndsz)))
    html_budget = (target - len(b64)
                   - sum(len(d) for _, d in sub_blobs) - 4096)
    html = gen_wa_html(rng, html_budget)
    html = html.replace(b"</article>",
                        b'<img src="data:image/jpeg;base64,'
                        + b64 + b'">' + b"</article>")
    main = {"WebResourceData": html, "WebResourceMIMEType": "text/html",
            "WebResourceURL": "https://example.com/a%d-%s" % (seed, tag),
            "WebResourceTextEncodingName": "utf-8"}
    subrecs = [{"WebResourceData": d, "WebResourceMIMEType": mt,
                "WebResourceURL": "https://example.com/s%d-%s-%d.%s"
                % (seed, tag, i,
                   "css" if mt == "text/css" else "png"),
                "WebResourceFrameName": ""}
               for i, (mt, d) in enumerate(sub_blobs)]
    return plistlib.dumps({"WebMainResource": main,
                           "WebSubresources": subrecs},
                          fmt=plistlib.FMT_BINARY)


# --- webarchive-raw tier (tier "webarchive-raw" only) ------------------------
# RAW-class coverage: bplist webarchives with WebSubresources FIRST in file
# order + WebMainResource LAST (sort_keys=False insertion order), random /
# JSON / near-incompressible subs, hermetic seeded-HTML main. Corpus-only
# addition; smoke/full/large/webarchive bytes untouched (own elif + return
# below, own shapes, WA/XL precedent).

WARAW_RND = (88584, 129696, 192998, 171405)
WARAW_JSON = (10510, 189)
WARAW_BIN = (256, 50938)     # near-incompressible: PNG magic + rng bytes
WARAW_BIN2 = 2134            # binary sub (same PNG-magic shape)
WARAW_HTML_TOTAL = 102674
WARAW_STYLE_EL = 55996       # <style>...</style> element total
WARAW_LD_SIZE = 7636         # ld+json script body
WARAW_JS_SIZE = 19393        # JS body split over 4 <script> blocks
WARAW_BUDGET = sum(WARAW_RND)          # 582683 random-blob budget (RAW4)
WARAW4_COUNTS = (2, 4, 6, 8)           # seed-picked blob count (RAW4)
WARAW_HTML8M = 8 * 1024 * 1024         # addendum HTML/text case size

WARAW_WORDS = ("the", "quick", "brown", "fox", "jumps", "over", "lazy",
               "dog", "apple", "mesh", "codec", "stream", "block",
               "packet", "server", "client", "cache", "buffer", "window",
               "match", "literal", "token", "distance", "length",
               "entropy", "huffman", "parse", "finder", "battery",
               "oracle", "conformance", "release", "notes", "report",
               "summer", "winter", "river", "mountain", "forest",
               "garden", "window", "candle", "paper", "pencil", "table",
               "chair", "music", "dance", "story", "dream", "light")


def gen_waraw_css(rng, size):
    """CSS-like: numbered rules with varying colors/sizes."""
    out = bytearray()
    i = 0
    while len(out) < size:
        out += (".r%d{color:#%06x;margin:%dpx %dpx;padding:%dpx;"
                "font-size:%dpx;border:%dpx solid #%06x}\n"
                % (i, rng.randrange(0x1000000), rng.randrange(48),
                   rng.randrange(48), rng.randrange(48),
                   rng.randrange(8, 33), rng.randrange(6),
                   rng.randrange(0x1000000))).encode()
        i += 1
    return bytes(out[:size])


def gen_waraw_js(rng, size):
    """JS-like: numbered function decls with seeded constants."""
    verbs = ("get", "set", "load", "save", "parse", "render", "match",
             "find", "fold", "scan", "emit", "pack")
    out = bytearray()
    i = 0
    while len(out) < size:
        out += ("function %s%d(x,y){var t=(x*%d+y%%%d)>>%d;"
                "return t*t+%d;}\n"
                % (rng.choice(verbs), i, rng.randrange(1, 999),
                   rng.randrange(2, 997), rng.randrange(1, 8),
                   rng.randrange(10000))).encode()
        i += 1
    return bytes(out[:size])


def gen_waraw_markup(rng, size):
    """HTML-ish: nested tags with ids/classes/prose."""
    tags = ("div", "span", "p", "a", "li", "ul", "section", "article",
            "header", "footer", "nav", "main", "aside", "h1", "h2")
    out = bytearray()
    uid = 0
    while len(out) < size:
        t = rng.choice(tags)
        uid += 1
        words = [rng.choice(WARAW_WORDS)
                 for _ in range(rng.randrange(5, 15))]
        words[0] = words[0].capitalize()
        sent = " ".join(words) + rng.choice([". ", "! ", "? "])
        if rng.randrange(3) == 0:
            out += (f'<{t} id="m{uid}" class="row">{sent}</{t}>\n').encode()
        else:
            out += (f"<{t}>{sent}</{t}>").encode()
    return bytes(out[:size])


def gen_waraw_json(rng, size):
    """JSON-ish: array of records (hermetic, exact size)."""
    out = bytearray(b"[")
    i = 0
    while len(out) < size - 1:
        out += ('{"id":%d,"name":"item-%d","value":%d,"tag":"%s"},'
                % (i, i, rng.randrange(100000),
                   rng.choice(["alpha", "beta", "gamma", "delta"]))).encode()
        i += 1
    out = bytes(out[:size - 1]) + b"]"
    if len(out) < size:
        out = out[:-1] + b" " * (size - len(out)) + b"]"
    return bytes(out[:size])


def gen_waraw_bin(rng, size):
    """Near-incompressible: PNG magic + rng bytes (no external files)."""
    if size <= 8:
        return bytes(rng.randrange(256) for _ in range(size))
    return (b"\x89PNG\r\n\x1a\n"
            + bytes(rng.randrange(256) for _ in range(size - 8)))


def gen_waraw_ld(rng, size):
    """ld+json-ish: schema.org article records with seeded headlines."""
    out = bytearray()
    while len(out) < size:
        w = " ".join(rng.choice(WARAW_WORDS)
                     for _ in range(rng.randrange(4, 10)))
        out += ('{"@context":"https://schema.org","@type":"Article",'
                '"headline":"%s %d."} '
                % (w, rng.randrange(100000))).encode()
    return bytes(out[:size])


def gen_waraw_html(rng, style_el, ld_size, js_size, total):
    """HTML main: <style> + 5 scripts (ld+json + 4 JS) + markup, exact total."""
    style = b"<style>" + gen_waraw_css(
        rng, style_el - len(b"<style></style>")) + b"</style>"
    assert len(style) == style_el, (len(style), style_el)
    scripts = [b'<script type="application/ld+json">'
               + gen_waraw_ld(rng, ld_size) + b"</script>"]
    js = gen_waraw_js(rng, js_size)
    q = len(js) // 4
    for pt in (js[0:q], js[q:2 * q], js[2 * q:3 * q], js[3 * q:]):
        scripts.append(b"<script>" + pt + b"</script>")
    head = b"<html><head>" + style + b"</head><body>"
    tail = b"</body></html>"
    other_need = total - len(head) - sum(len(s) for s in scripts) - len(tail)
    assert other_need > 0, other_need
    html = head + b"".join(scripts) + gen_waraw_markup(rng, other_need) + tail
    assert len(html) == total, (len(html), total)
    return html


def gen_waraw_html8m(rng, size):
    """Addendum case: pure HTML/text mix (style/script/markup), exact size."""
    out = bytearray(b"<html><head><title>Big article</title></head><body>")
    n = 0
    while len(out) < size - len(b"</body></html>"):
        pick = n % 4
        if pick == 0:
            out += (b"<style>"
                    + gen_waraw_css(rng, rng.randrange(2000, 8000))
                    + b"</style>")
        elif pick == 1:
            out += (b"<script>"
                    + gen_waraw_js(rng, rng.randrange(2000, 8000))
                    + b"</script>")
        else:
            out += gen_waraw_markup(rng, rng.randrange(4000, 12000))
        n += 1
    out += b"</body></html>"
    if len(out) < size:
        out += b" " * (size - len(out))
    return bytes(out[:size])


def waraw4_split(seed):
    """RAW4: seed-picked blob count, ~582K budget split across blobs."""
    n = WARAW4_COUNTS[seed % len(WARAW4_COUNTS)]
    q, r = divmod(WARAW_BUDGET, n)
    return tuple([q + 1] * r + [q] * (n - r))


def waraw_shapes(seed):
    """Per-seed (tag, plist-kwargs) list. RAW4 blob count is seed-picked."""
    base = dict(rnd_sizes=WARAW_RND, json_sizes=WARAW_JSON,
                bin_sizes=WARAW_BIN, bin2_size=WARAW_BIN2,
                style_el=WARAW_STYLE_EL, ld_size=WARAW_LD_SIZE,
                js_size=WARAW_JS_SIZE, html_total=WARAW_HTML_TOTAL,
                main_first=False)

    def scaled(f):
        return dict(base,
                    rnd_sizes=tuple(int(s * f) for s in WARAW_RND),
                    json_sizes=tuple(int(s * f) for s in WARAW_JSON),
                    bin_sizes=tuple(int(s * f) for s in WARAW_BIN),
                    bin2_size=int(WARAW_BIN2 * f),
                    style_el=int(WARAW_STYLE_EL * f),
                    ld_size=int(WARAW_LD_SIZE * f),
                    js_size=int(WARAW_JS_SIZE * f),
                    html_total=int(WARAW_HTML_TOTAL * f))

    return [
        ("raw0", base),
        ("raw1", scaled(0.5)),
        ("raw2", scaled(2.0)),
        ("raw3", dict(base, main_first=True)),
        ("raw4", dict(base, rnd_sizes=waraw4_split(seed))),
        ("raw5", dict(base, json_sizes=())),
        ("html8m", None),  # pure-HTML addendum case, not a plist
    ]


def gen_waraw_plist(rng, seed, tag, rnd_sizes, json_sizes, bin_sizes,
                    bin2_size, style_el, ld_size, js_size, html_total,
                    main_first):
    """Bplist webarchive: subs (+file order) then HTML main (or reversed)."""
    parts = ([("image/jpeg", "jpg",
               bytes(rng.randrange(256) for _ in range(s)))
              for s in rnd_sizes]
             + [("application/json", "json", gen_waraw_json(rng, s))
                for s in json_sizes]
             + [("image/png", "png", gen_waraw_bin(rng, s))
                for s in bin_sizes]
             + ([("application/octet-stream", "bin",
                  gen_waraw_bin(rng, bin2_size))] if bin2_size else []))
    subs = [{"WebResourceData": d, "WebResourceMIMEType": mt,
             "WebResourceURL": "https://example.com/r%d-%s-%d.%s"
             % (seed, tag, i, ext),
             "WebResourceFrameName": ""}
            for i, (mt, ext, d) in enumerate(parts)]
    html = gen_waraw_html(rng, style_el, ld_size, js_size, html_total)
    main = {"WebResourceData": html, "WebResourceMIMEType": "text/html",
            "WebResourceURL": "https://example.com/a%d-%s" % (seed, tag),
            "WebResourceTextEncodingName": "utf-8"}
    d = {}
    # Insertion order = file order (sort_keys=False): subs first, main last
    # (RAW3 reverses: main first).
    if main_first:
        d["WebMainResource"] = main
        d["WebSubresources"] = subs
    else:
        d["WebSubresources"] = subs
        d["WebMainResource"] = main
    return plistlib.dumps(d, fmt=plistlib.FMT_BINARY, sort_keys=False)


def corpus_for_seed(seed, tier):
    """Deterministic input list for one seed. Yields (input_id, bytes)."""
    rng = random.Random(seed)
    if tier == "smoke":
        sizes = [0, 1, 2, 9, 21, 22, 64, 256, 4096]
        patterns = ("run", "random")
    elif tier == "full":
        sizes = SIZES_SMALL + SIZES_MID + SIZES_LARGE
        patterns = PATTERNS
    elif tier == "large":
        # XL: 5 sizes x 2 rotating patterns (13-shape wheel: 6 legacy
        # via gen_input + 7 XL via XL_GEN). 10 inputs/seed.
        for si, size in enumerate(SIZES_XL):
            for j in range(2):
                pat = XL_PATTERNS[(si * 2 + j + seed) % len(XL_PATTERNS)]
                if pat in XL_GEN:
                    yield (f"s{seed:02d}-n{size}-{pat}",
                           XL_GEN[pat](rng, size))
                else:
                    yield (f"s{seed:02d}-n{size}-{pat}",
                           gen_input(rng, size, pat))
        return
    elif tier == "webarchive":
        # WA: 6 binary-plist webarchives/seed (200K-1.5M plist totals).
        for tag, target, rndsz, subs in WA_SHAPES:
            yield (f"s{seed:02d}-wa{tag}",
                   gen_webarchive(rng, seed, tag, target, rndsz, subs))
        return
    elif tier == "webarchive-raw":
        # WARAW: 6 bplist vectors/seed (raw0 exact ~750K, raw1 0.5x,
        # raw2 2x, raw3 main-first, raw4 blob-count sweep, raw5 no-json)
        # + html8m pure-HTML addendum case (8 MiB).
        for tag, kw in waraw_shapes(seed):
            if kw is None:
                yield (f"s{seed:02d}-wr{tag}",
                       gen_waraw_html8m(rng, WARAW_HTML8M))
            else:
                yield (f"s{seed:02d}-wr{tag}",
                       gen_waraw_plist(rng, seed, tag, **kw))
        return
    else:
        raise ValueError(tier)
    # Per (size) pick 1-2 patterns deterministically: keeps full tier bounded
    # (~77 * ~90 sizes * ~1.3 patterns ~= 9k inputs) while covering all
    # patterns at every seed via rotation.
    for i, size in enumerate(sizes):
        npat = 2 if size < 65 else 1
        for j in range(npat):
            pat = patterns[(i + j + seed) % len(patterns)]
            yield (f"s{seed:02d}-n{size}-{pat}", gen_input(rng, size, pat))
    if tier == "full":
        # F6-1 singlepox: the 8 E2-fixed cells at memo values (bg00/pox41).
        # Every seed: gates every run, including single-seed slices.
        for (n, pos) in E2_FIXED:
            yield (f"s{seed:02d}-n{n}p{pos}-singlepox",
                   gen_single_pox(n, pos))
        # F6-2 sparsepos: per-seed rotating (n,pos,bg,pox) slice over the
        # memo n16-40 range. Full positional sweeps emerge across seeds;
        # 25 vectors/seed keep the tier bounded (+33/seed total).
        for k, n in enumerate(E2_SWEEP_NS):
            pos = (seed * 7 + k * 13) % n
            bg = E2_SPARSEPOS_BG[(seed + k) % len(E2_SPARSEPOS_BG)]
            pox = E2_SPARSEPOS_POX[(seed * 3 + k) % len(E2_SPARSEPOS_POX)]
            if pox == bg:
                pox = 0x41 if bg != 0x41 else 0x01
            yield (f"s{seed:02d}-n{n}p{pos}-sparsepos",
                   gen_single_pox(n, pos, bg, pox))


# --- cell execution -----------------------------------------------------------

def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def run_cell(oracle, port, selector, input_id, data):
    """Run full 5-check matrix for one input. Returns list of finding dicts."""
    F = []
    ctx = {"input": input_id, "size": len(data), "selector": hex(selector)}

    o_enc = oracle.run("enc", selector, data)
    p_enc = port.run("enc", selector, data)

    for tag, res in (("oracle", o_enc), ("port", p_enc)):
        if res[0] == "timeout":
            F.append(ctx | {"check": "ENC", "bucket": "TIMEOUT", "side": tag})
        elif res[0] == "crash":
            F.append(ctx | {"check": "ENC", "bucket": "CRASH", "side": tag,
                            "detail": res[1][:200].decode("utf8", "replace")})
    if F and any(f["bucket"] in ("CRASH", "TIMEOUT") for f in F):
        return F  # no further checks meaningful

    if o_enc[0] == "refused" and p_enc[0] == "refused":
        return F  # both refused: agreed behaviour, nothing to classify
    if (o_enc[0] == "refused") != (p_enc[0] == "refused"):
        F.append(ctx | {"check": "ENC", "bucket": "ENC_ZERO_ASYM",
                        "oracle": o_enc[0], "port": p_enc[0]})
        return F
    if sha(o_enc[1]) != sha(p_enc[1]):
        F.append(ctx | {"check": "ENC", "bucket": "ENC_DIFF",
                        "o_len": len(o_enc[1]), "p_len": len(p_enc[1]),
                        "o_sha": sha(o_enc[1]), "p_sha": sha(p_enc[1])})

    # Decode both encoded forms with both sides.
    for label, blob in (("DEC_A", o_enc[1]), ("DEC_P", p_enc[1])):
        o_dec = oracle.run("dec", selector, blob, dec_size=len(data))
        p_dec = port.run("dec", selector, blob, dec_size=len(data))
        for tag, res in (("oracle", o_dec), ("port", p_dec)):
            if res[0] == "timeout":
                F.append(ctx | {"check": label, "bucket": "TIMEOUT", "side": tag})
            elif res[0] == "crash":
                F.append(ctx | {"check": label, "bucket": "CRASH", "side": tag})
        if any(f.get("check") == label and f["bucket"] in ("CRASH", "TIMEOUT")
               for f in F):
            continue
        if (o_dec[0] == "refused") != (p_dec[0] == "refused"):
            F.append(ctx | {"check": label, "bucket": "DEC_ZERO_ASYM",
                            "oracle": o_dec[0], "port": p_dec[0]})
            continue
        if o_dec[0] == "refused":
            continue
        if sha(o_dec[1]) != sha(p_dec[1]):
            F.append(ctx | {"check": label, "bucket": "DEC_DIFF",
                            "o_len": len(o_dec[1]), "p_len": len(p_dec[1]),
                            "o_sha": sha(o_dec[1]), "p_sha": sha(p_dec[1])})
        # Cross-check vs original input.
        if o_dec[1] != data and label == "DEC_A":
            F.append(ctx | {"check": label, "bucket": "ORACLE_BAD",
                            "got_len": len(o_dec[1])})
        if p_dec[1] != data:
            F.append(ctx | {"check": label, "bucket": "CROSS_FAIL",
                            "side": "port", "got_len": len(p_dec[1])})
        if o_dec[1] != data and label == "DEC_P":
            # Apple cannot decode port output: port bytes are off-spec
            # (or oracle quirk — either way a divergence to triage).
            F.append(ctx | {"check": label, "bucket": "CROSS_FAIL",
                            "side": "oracle-on-port-bytes",
                            "got_len": len(o_dec[1])})

    # Round-trip self-consistency per side (encode own, decode own).
    for tag, side, enc in (("oracle", oracle, o_enc), ("port", port, p_enc)):
        dec = side.run("dec", selector, enc[1], dec_size=len(data))
        if dec[0] == "ok" and dec[1] != data:
            F.append(ctx | {"check": "ROUND", "bucket":
                            "ORACLE_BAD" if tag == "oracle" else "ROUNDTRIP_FAIL",
                            "side": tag})

    # Determinism: re-encode, must be byte-identical.
    o_enc2 = oracle.run("enc", selector, data)
    p_enc2 = port.run("enc", selector, data)
    if o_enc2[0] == "ok" and o_enc2[1] != o_enc[1]:
        F.append(ctx | {"check": "DETERM", "bucket": "NONDET", "side": "oracle"})
    if p_enc2[0] == "ok" and p_enc2[1] != p_enc[1]:
        F.append(ctx | {"check": "DETERM", "bucket": "NONDET", "side": "port"})

    return F


# --- driver -------------------------------------------------------------------

def run_battery(oracle, port, seeds, selectors, tier, out_dir, save_vectors=True):
    os.makedirs(out_dir, exist_ok=True)
    vec_dir = os.path.join(out_dir, "vectors")
    if save_vectors:
        os.makedirs(vec_dir, exist_ok=True)
    findings_path = os.path.join(out_dir, "findings.jsonl")
    counts = {}
    cells = 0
    t0 = time.time()
    with open(findings_path, "w") as fh:
        for seed in seeds:
            for input_id, data in corpus_for_seed(seed, tier):
                for sel in selectors:
                    cells += 1
                    found = run_cell(oracle, port, sel, input_id, data)
                    for f in found:
                        counts[f["bucket"]] = counts.get(f["bucket"], 0) + 1
                        fh.write(json.dumps(f) + "\n")
                        fh.flush()
                        if save_vectors:
                            with open(os.path.join(
                                    vec_dir, f"{input_id}-{sel:#x}.bin"),
                                    "wb") as vf:
                                vf.write(data)
    fails = sum(n for b, n in counts.items() if b in FAIL_BUCKETS)
    summary = {"cells": cells, "fail_cells": fails, "buckets": counts,
               "seconds": round(time.time() - t0, 1), "tier": tier,
               "seeds": [seeds[0], seeds[-1], len(seeds)],
               "selectors": [hex(s) for s in selectors],
               "verdict": "PASS" if fails == 0 else "FAIL"}
    with open(os.path.join(out_dir, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    return summary


def selftest():
    print("selftest 1: loopback vs loopback (expect PASS)...")
    s = run_battery(LoopbackSide(), LoopbackSide(), seeds=list(range(77)),
                    selectors=[0xE05], tier="smoke", out_dir="tmp-selftest-pass",
                    save_vectors=False)
    assert s["verdict"] == "PASS", s
    print("  PASS cells=%d" % s["cells"])
    print("selftest 2: loopback vs sabotaged loopback (expect FAIL with ENC_DIFF)...")
    s = run_battery(LoopbackSide(), LoopbackSide(sabotage=True), seeds=[0],
                    selectors=[0xE05], tier="smoke", out_dir="tmp-selftest-fail",
                    save_vectors=False)
    assert s["verdict"] == "FAIL" and s["buckets"].get("ENC_DIFF"), s
    print("  FAIL as expected buckets=%s" % s["buckets"])
    print("selftest OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--oracle", nargs="+", help="oracle CLI argv")
    ap.add_argument("--port", nargs="+", help="port CLI argv")
    ap.add_argument("--out", default="results")
    ap.add_argument("--seeds", type=int, default=DEFAULT_SEEDS)
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--selectors", default="e05",
                    help="comma hex list, e.g. e00,e01,e05,e09")
    ap.add_argument("--tier", default="full",
                    choices=("smoke", "full", "large", "webarchive",
                             "webarchive-raw"))
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.oracle or not a.port:
        ap.error("--oracle and --port required (or --selftest)")
    seeds = list(range(a.seed_offset, a.seed_offset + a.seeds))
    selectors = [int(x, 16) for x in a.selectors.split(",")]
    summary = run_battery(Side(a.oracle, a.timeout), Side(a.port, a.timeout),
                          seeds, selectors, a.tier, a.out)
    print(json.dumps(summary, indent=2))
    return 0 if summary["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
