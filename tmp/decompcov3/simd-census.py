#!/usr/bin/env python3
"""SIMD/accel census over disasm logs. own file.
usage: simd-census.py <cap|llvm|otool|r2|ipsw> <log> <bounds.txt> [bounds2.txt...]
emits per-class counts + hit addrs inside bounds ranges.
"""
import re, sys
kind, log_p = sys.argv[1], sys.argv[2]
ranges = []
for bp in sys.argv[3:]:
    for line in open(bp):
        if line.startswith('#') or not line.strip():
            continue
        p = line.split()
        a, s = int(p[0], 16), int(p[1])
        ranges.append((a, a + s, p[3]))
def inrange(a):
    return any(lo <= a < hi for (lo, hi, _) in ranges)
CRYPTO_MN = """aesd aese aesimc aesmc sha1c sha1h sha1m sha1p sha1su0 sha1su1
sha256h sha256h2 sha256su0 sha256su1 sha512h sha512h2 sha512su0 sha512su1
sm3partw1 sm3partw2 sm3ss1 sm3tt1a sm3tt1b sm3tt2a sm3tt2b sm4e sm4ekey
eor3 rax1 xar bcax pmull pmull2 crc32b crc32h crc32w crc32x crc32cb crc32ch crc32cw crc32cx""".split()
SME_MN = {'smstart', 'smstop', 'mopa', 'mops', 'fmopa', 'smopa', 'umopa', 'bfmopa'}
SVE_MN = {'ptrue', 'ptrues', 'whilelo', 'whilelt', 'whilele', 'whilehs', 'rdffr', 'rdffrs',
          'wrffr', 'sel', 'ld1w', 'ld1d', 'ld1h', 'ld1b', 'st1w', 'st1d', 'st1h', 'st1b',
          'ldff1w', 'ldff1d', 'ldff1h', 'ldff1b', 'cntb', 'cnth', 'cntw', 'cntd', 'index',
          'uqdecb', 'sqdecb', 'uqdech', 'uqdecw', 'uqdecd'}
NEON_MN = {'movi', 'mvni', 'dup', 'ins', 'umov', 'smov', 'ld1', 'ld2', 'ld3', 'ld4',
           'st1', 'st2', 'st3', 'st4', 'tbl', 'tbx', 'trn1', 'trn2', 'uzp1', 'uzp2',
           'zip1', 'zip2', 'addp', 'faddp', 'shll', 'xtn', 'sqxtn', 'uqxtn'}
def classify(mn, ops):
    m = mn.lower().rstrip('.')
    if m in CRYPTO_MN:
        return 'CRYPTO'
    if m in SME_MN or re.search(r'\bza\b', ops):
        return 'SME'
    if m in SVE_MN or re.search(r'\bz\d+\b', ops) or re.search(r'\bp([0-9]|1[0-5])\b', ops) or 'ffr' in ops:
        return 'SVE'
    if m in NEON_MN or re.search(r'\bv\d+\b', ops) or re.search(r'\bq\d+\b', ops) or re.search(r'\.\d+[bhsdq]\b', ops):
        return 'NEON'
    if re.search(r'\b[sd]\d+\b', ops) and m.startswith('f'):
        return 'FPscalar'
    return None
# extract (addr, mn, ops) per format
items = []
if kind == 'cap':
    for line in open(log_p, errors='replace'):
        m = re.match(r'^(0x[0-9a-f]+):\s+(?:<invalid:[0-9a-f]+>|(\S+)\s*(.*))$', line.rstrip())
        if m and m.group(2):
            items.append((int(m.group(1), 16), m.group(2), m.group(3) or ''))
elif kind == 'llvm':
    for line in open(log_p, errors='replace'):
        m = re.match(r'^\s*([0-9a-f]+):\s+[0-9a-f]{8}\s+(\S+)\s*(.*)$', line)
        if m:
            items.append((int(m.group(1), 16), m.group(2), m.group(3) or ''))
elif kind == 'otool':
    for line in open(log_p, errors='replace'):
        # otool: ADDR \t mnemonic \t operands (no bytes column)
        m = re.match(r'^([0-9a-f]{9,16})\t(\S+)\t(.*)$', line)
        if not m:
            m = re.match(r'^([0-9a-f]{9,16})\s+([a-z][a-z0-9.]*)\s*(.*)$', line)
        if m:
            try:
                items.append((int(m.group(1), 16), m.group(2), m.group(3) or ''))
            except ValueError:
                pass
elif kind == 'r2':
    for line in open(log_p, errors='replace'):
        m = re.search(r'(0x[0-9a-f]{9})\s+[0-9a-f]{8}\s+(\S+)\s*(.*)$', line)
        if m:
            items.append((int(m.group(1), 16), m.group(2), m.group(3) or ''))
elif kind == 'ipsw':
    for line in open(log_p, errors='replace'):
        m = re.match(r'^(0x[0-9a-f]+):\s+[0-9a-f ]{11,}\s+(\S+)\s*(.*)$', line)
        if m:
            items.append((int(m.group(1), 16), m.group(2), m.group(3) or ''))
from collections import Counter, defaultdict
cnt = Counter()
hits = defaultdict(list)
total = 0
for (a, mn, ops) in items:
    if not inrange(a):
        continue
    total += 1
    c = classify(mn, ops)
    if c:
        cnt[c] += 1
        if len(hits[c]) < 12:
            hits[c].append((a, mn, ops.strip()[:60]))
print(f"# SIMD kind={kind} log={log_p} insns_in_range={total}")
for c in ['NEON', 'SVE', 'SME', 'CRYPTO', 'FPscalar']:
    print(f"{c}={cnt[c]}")
    for (a, mn, ops) in hits[c]:
        print(f"  {a:#x} {mn} {ops}")
print("# AMX=N/A(arm64;x86-only)")
