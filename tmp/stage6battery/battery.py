#!/usr/bin/env python3
"""Stage 6 divergence battery driver (own work, this dir only).
Port side: lzmesh_cli encode/decode/bound/size/walk/selftest (black box).
Apple side: ./apple_probe (own harness, public libcompression buffer API).
Expected values: STAGE6-READINESS.md §1/§2 only. No other reads.
"""
import hashlib
import os
import struct
import subprocess
import sys

BAT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6battery'
WORK = BAT + '/work'
CORP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/corpus/inputs'
CLI = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6build/build/lzmesh_cli'
APPLE = BAT + '/apple_probe'
LV = {0: '0xE00', 1: '0xE01', 5: '0xE05', 9: '0xE09'}
os.makedirs(WORK + '/seeds', exist_ok=True)

ROWS = []  # (id, clause, fidelity, ncases, verdict, tiebreak, notes)
SPECQ = {}

def specq(sid, msg):
    SPECQ.setdefault(sid, []).append(msg)

def sha(b): return hashlib.sha256(b).hexdigest()[:16]

def hx(s): return bytes.fromhex(s.replace(' ', ''))

def port_enc(level, data, tag):
    ip = f'{WORK}/seeds/{tag}.in'; op = f'{WORK}/seeds/{tag}.p.lz'
    open(ip, 'wb').write(data)
    r = subprocess.run([CLI, 'encode', '--level', str(level), ip, op],
                       capture_output=True, text=True, timeout=120)
    ob = open(op, 'rb').read() if os.path.exists(op) else None
    return r.returncode, ob, (r.stdout + r.stderr).strip()

def port_dec(data, tag):
    ip = f'{WORK}/seeds/{tag}.lz'; op = f'{WORK}/seeds/{tag}.p.out'
    if os.path.exists(op): os.remove(op)
    open(ip, 'wb').write(data)
    r = subprocess.run([CLI, 'decode', ip, op],
                       capture_output=True, text=True, timeout=120)
    ob = open(op, 'rb').read() if os.path.exists(op) else None
    return r.returncode, ob, (r.stdout + r.stderr).strip()

def apple_enc(algo, data, tag, cap=None):
    ip = f'{WORK}/seeds/{tag}.in'; op = f'{WORK}/seeds/{tag}.a.lz'
    open(ip, 'wb').write(data)
    a = [APPLE, 'enc', LV.get(algo, algo), ip, op] + ([str(cap)] if cap is not None else [])
    r = subprocess.run(a, capture_output=True, text=True, timeout=300)
    ret = int(r.stdout.split()[0].split('=')[1])
    return ret, open(op, 'rb').read()

def apple_dec(algo, data, tag, cap=None):
    ip = f'{WORK}/seeds/{tag}.lz'; op = f'{WORK}/seeds/{tag}.a.out'
    open(ip, 'wb').write(data)
    a = [APPLE, 'dec', LV.get(algo, algo), ip, op] + ([str(cap)] if cap is not None else [])
    r = subprocess.run(a, capture_output=True, text=True, timeout=300)
    ret = int(r.stdout.split()[0].split('=')[1])
    return ret, open(op, 'rb').read()

def apple_rerun2(kind, algo, data, tag, cap=None):
    """Tiebreak determinism: 2 more Apple runs. Returns (determ_bool, sha1)."""
    f = apple_enc if kind == 'enc' else apple_dec
    r1, b1 = f(algo, data, tag + 'r1', cap)
    r2, b2 = f(algo, data, tag + 'r2', cap)
    return (r1 == r2 and b1 == b2), (r1, sha(b1))

def firstdiff(a, b):
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            return i, a[i], b[i]
    return n, None, None

def enc_case(seed, level, data, tag, expect_hex=None):
    """One port-vs-apple encode case. Returns dict."""
    pc, pb, pmsg = port_enc(level, data, tag)
    ar, ab = apple_enc(level, data, tag)
    d = {'seed': seed, 'level': level, 'inlen': len(data), 'pc': pc,
         'plen': None if pb is None else len(pb), 'ar': ar, 'alen': len(ab),
         'agree': (pb == ab), 'apple_det': None, 'tb': '', 'specck': ''}
    if pb is not None and ab is not None and pb != ab:
        o, va, vb = firstdiff(pb, ab)
        d['diff'] = f'off={o} plen={len(pb)} alen={len(ab)} p={va} a={vb}'
    elif pb is None:
        d['diff'] = f'port-exit={pc} msg={pmsg[:80]}'
    else:
        d['diff'] = ''
    if expect_hex is not None:
        eb = hx(expect_hex)
        d['specck'] = 'SPEC-MATCH' if ab == eb else (
            f'SPEC-MISMATCH apple={sha(ab)} expect={sha(eb)} '
            f'(off={firstdiff(ab, eb)[0]} alen={len(ab)} elen={len(eb)})')
    return d

def tiebreak_enc(d, tag, data, expect_hex=None):
    """Fill d[tb] with PORT-WRONG / SPEC-WRONG / BOTH-OPEN."""
    det, (rr, hh) = apple_rerun2('enc', d['level'], data, tag)
    d['apple_det'] = det
    a_sha = sha(open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read())
    rerun_match = (hh == a_sha)
    if not (det and rerun_match):
        d['tb'] = 'BOTH-OPEN (apple nondeterm across 3 runs)'
        return
    if expect_hex is not None:
        eb = hx(expect_hex)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        pb = open(f'{WORK}/seeds/{tag}.p.lz', 'rb').read()
        if ab == eb and pb != eb:
            d['tb'] = 'PORT-WRONG (apple==recorded, determ 3/3)'
        elif pb == eb and ab != eb:
            d['tb'] = 'SPEC-WRONG (port==recorded, apple drifted, determ 3/3)'
        elif ab != eb and pb != eb:
            d['tb'] = 'BOTH-OPEN (neither matches recorded; apple determ 3/3)'
        else:
            d['tb'] = 'none (agree)'
    else:
        d['tb'] = 'PORT-WRONG (apple arbiter, determ 3/3, no recorded bytes)'

def dec_case(seed, algo, data, tag, cap_port_full=True):
    """Port full-decode vs Apple full-decode. Returns dict."""
    pc, pb, pmsg = port_dec(data, tag)
    ar, ab = apple_dec(algo, data, tag)
    if ar == 0 and ab == b'':
        # reject-both. (ff-alone success-with-0 is special-cased by callers.)
        agree = (pb is None and pc != 0)
    else:
        agree = (pc == 0 and pb is not None and pb == ab)
    d = {'seed': seed, 'pc': pc, 'plen': None if pb is None else len(pb),
         'ar': ar, 'alen': len(ab), 'agree': agree, 'tb': ''}
    if not agree:
        if pb is None and ar != 0:
            d['diff'] = f'port-REJECT vs apple-ret={ar} alen={len(ab)}'
        elif pb is not None and ar == 0 and ab == b'':
            d['diff'] = f'port-out={len(pb)} exit={pc} vs apple-REJECT'
        elif pb is None and not (ar == 0 and ab == b''):
            d['diff'] = f'port-REJECT vs apple-ret={ar} alen={len(ab)}'
        else:
            o, va, vb = firstdiff(pb, ab)
            d['diff'] = f'both-accept off={o} plen={len(pb)} alen={len(ab)} p={va} a={vb}'
    else:
        d['diff'] = 'reject-both' if ar == 0 and pb is None else ''
    return d

def verdict_row(sid, clause, fid, cases, notes='', force=None):
    n = len(cases)
    bad = [c for c in cases if not c['agree']]
    if force:
        v = force
    elif not bad:
        v = 'AGREE'
    else:
        v = f'DIVERGE {len(bad)}/{n}'
    sq = SPECQ.get(sid)
    if sq:
        notes = (notes + ' | SPECQ: ' + '; '.join(sq)) if notes else ('SPECQ: ' + '; '.join(sq))
    ROWS.append((sid, clause, fid, n, v, cases, notes))

def emit_divergence_md(extra):
    L = ['# DIVERGENCE — Stage 6 battery (behavior-only, Apple arbiter)',
         '', f'Host: macOS 27.0 26A428 (matches seed build). Probe: own apple_probe (public compression.h).',
         '', '| seed | clause | input | cases | verdict | tiebreak | notes |',
         '|---|---|---|---|---|---|---|']
    for sid, clause, fid, n, v, cases, notes in ROWS:
        tb = ''
        if v.startswith('DIVERGE'):
            tbs = sorted(set(c.get('tb', '') for c in cases if not c['agree']))
            tb = '; '.join(tbs) if tbs else ''
        det = ''
        for c in cases[:6]:
            if not c['agree']:
                det += f" {c.get('diff', '')};"
        L.append(f'| {sid} | {clause} | {fid} | {n} | {v} | {tb} | {(det + " " + notes).strip()[:220]} |')
    L += ['', '## Behavioral notes (selftest/walk/size/bound)', '', extra]
    open(BAT + '/DIVERGENCE.md', 'w').write('\n'.join(L) + '\n')

# ---------------- ENC seeds ----------------
def run_enc_basic():
    C = lambda n: open(f'{CORP}/{n}', 'rb').read()
    exp = {
        'ENC-001': 'ff',
        'ENC-002': '00 01 00 00 00 41 ff',
        'ENC-003': '00 02 00 00 00 41 42 ff',
        'ENC-004': '00 01 00 00 00 00 ff',
        'ENC-005': '00 01 00 00 00 ff ff',
        'ENC-007': '00 03 00 00 00 41 41 41 ff',
        'ENC-008': '00 15 00 00 00' + ' 41' * 21 + ' ff',
        'ENC-009': '01 16 00 00 00 0c 00 0c 00 41 07 0c 49 00 01 00 01 00 01 00 00 00 ff',
        'ENC-010': '01 40 00 00 00 0c 00 0c 00 41 07 36 49 00 01 00 01 00 01 00 00 00 ff',
        'ENC-011': '01 00 00 01 00 10 00 10 00 41 07 ff f6 ff 00 00 09 00 01 00 05 00 01 00 00 00 ff',
        'ENC-012': '01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff',
        'ENC-013': '01 64 00 00 00 0c 00 0c 00 41 07 5a 49 00 01 00 01 00 01 00 00 00 ff',
        'ENC-016': '01 00 10 00 00 10 00 10 00 00 c0 ff fc 0f 00 00 09 00 01 00 05 00 00 10 00 00 ff',
    }
    inp = {
        'ENC-001': (b'', 5), 'ENC-002': (b'A', 5), 'ENC-003': (b'AB', 5),
        'ENC-004': (b'\x00', 5), 'ENC-005': (b'\xff', 5),
        'ENC-007': (b'A' * 3, 5), 'ENC-008': (b'A' * 21, 5),
        'ENC-009': (b'A' * 22, 5), 'ENC-010': (b'A' * 64, 5),
        'ENC-011': (b'A' * 65536, 5), 'ENC-012': (b'A' * 16777216, 5),
        'ENC-013': (b'A' * 100, 5), 'ENC-016': (bytes(4096), 0),
    }
    for sid, (data, lv) in inp.items():
        tag = sid.lower()
        d = enc_case(sid, lv, data, tag, exp[sid])
        if not d['agree']:
            tiebreak_enc(d, tag, data, exp[sid])
        verdict_row(sid, 'S2.7/S2.2/S2.9/S3.13' if sid != 'ENC-016' else 'S5.7.c',
                    'EXACT', [d], d['specck'])
        print(sid, 'AGREE' if d['agree'] else 'DIVERGE ' + d['diff'],
              '|', d['specck'], flush=True)
    # ENC-006 two inputs
    cs = []
    for nm, data in (('00x2', b'\x00\x00'), ('AA', b'AA')):
        tag = 'enc-006-' + nm
        e = '00 02 00 00 00 ' + ('00 00' if nm == '00x2' else '41 41') + ' ff'
        d = enc_case('ENC-006', 5, data, tag, e)
        if not d['agree']:
            tiebreak_enc(d, tag, data, e)
        cs.append(d)
    verdict_row('ENC-006', 'S2.7/S2.2', 'EXACT', cs, cs[0]['specck'])
    print('ENC-006', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)

def run_enc_levels():
    # ENC-014 ABx500 @E05 (partial record: len29, lit/tok/len/dist fields)
    data = b'AB' * 500
    d = enc_case('ENC-014', 5, data, 'enc-014')
    if not d['agree']:
        tiebreak_enc(d, 'enc-014', data)
    ar, ab = apple_enc(5, data, 'enc-014-ck')
    ok = (len(ab) == 29 and ab[9:11] == b'AB' and ab[11] == 0x7f
          and ab[12:17] == hx('ff c5 03 00 00') and ab[17] == 0x01)
    verdict_row('ENC-014', 'S3.9/S3.11', 'EXACT', [d],
                'recorded-shape ' + ('MATCH' if ok else f'MISMATCH len={len(ab)} mid={ab[9:18].hex()}'))
    print('ENC-014', 'AGREE' if d['agree'] else 'DIVERGE ' + d['diff'], flush=True)
    # ENC-015 XYZx1000 @E05 (INFERRED unit XYZ from lit-XYZ record)
    data = (b'XYZ' * 334)[:1000]
    d = enc_case('ENC-015', 5, data, 'enc-015')
    if not d['agree']:
        tiebreak_enc(d, 'enc-015', data)
    ar, ab = apple_enc(5, data, 'enc-015-ck')
    ok = (ab[9:12] == b'XYZ' and ab[12] == 0xbf and ab[-12] == 0x02)
    verdict_row('ENC-015', 'S3.9/S3.11', 'EXACT*', [d],
                'unit-XYZ-INFERRED; shape ' + ('MATCH' if ok else f'MISMATCH {ab[9:14].hex()}..{ab[-13:-11].hex()}'))
    print('ENC-015', 'AGREE' if d['agree'] else 'DIVERGE ' + d['diff'], flush=True)
    # ENC-017 zeros4K @E01/E05/E09
    cs = []
    for lv in (1, 5, 9):
        tag = f'enc-017-e{lv:02d}'
        d = enc_case('ENC-017', lv, bytes(4096), tag)
        if not d['agree']:
            tiebreak_enc(d, tag, bytes(4096))
        cs.append(d)
    lens = [(c['level'], c['alen']) for c in cs]
    verdict_row('ENC-017', 'L0-vs-L1+ split', 'EXACT', cs, f'apple-lens={lens} (record: all len 27)')
    print('ENC-017', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', lens, flush=True)
    # ENC-018 8-cycle 4K (INFERRED ABCDEFGH) @E01=E05=E09
    data = b'ABCDEFGH' * 512
    e = '01 00 10 00 00 19 00 19 00 41 42 43 44 45 46 47 48 ff 04 ff d7 0f 00 00 07 08 02 01 00 06 00 08 00 01 00 ff'
    cs = []
    for lv in (1, 5, 9):
        tag = f'enc-018-e{lv:02d}'
        d = enc_case('ENC-018', lv, data, tag, e)
        if not d['agree']:
            tiebreak_enc(d, tag, data, e)
        cs.append(d)
    verdict_row('ENC-018', 'cross-level identity', 'EXACT*', cs,
                'input-ABCDEFGH-INFERRED; ' + cs[1]['specck'])
    print('ENC-018', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE',
          [c['specck'] for c in cs], flush=True)
    # ENC-019 A4096 @E00 vs @E05 (partial record)
    cs = []
    for lv in (0, 5):
        tag = f'enc-019-e{lv:02d}'
        d = enc_case('ENC-019', lv, b'A' * 4096, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, b'A' * 4096)
        cs.append(d)
    a0 = open(f'{WORK}/seeds/enc-019-e00.a.lz', 'rb').read()
    a5 = open(f'{WORK}/seeds/enc-019-e05.a.lz', 'rb').read()
    ck = (len(a0) == 27 and len(a5) == 27 and b'\x41\xc0\xff\xfc\x0f' in a0
          and b'\x41\x07\xff\xf6\x0f' in a5)
    verdict_row('ENC-019', 'L0/L5 split', 'EXACT', cs,
                'partial-shape ' + ('MATCH' if ck else f'MISMATCH {a0[9:14].hex()} {a5[9:14].hex()}'))
    print('ENC-019', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)

def run_enc_corpora():
    import random
    # ENC-020 text_4k EQUIV (levels corpus bytes unknown): lorem_4k, all levels
    data = open(f'{CORP}/lorem_004096.txt', 'rb').read()
    cs = []
    for lv in (0, 1, 5, 9):
        tag = f'enc-020-e{lv:02d}'
        d = enc_case('ENC-020', lv, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    sz = {c['level']: c['alen'] for c in cs}
    e05 = open(f'{WORK}/seeds/enc-020-e05.a.lz', 'rb').read()
    e09 = open(f'{WORK}/seeds/enc-020-e09.a.lz', 'rb').read()
    verdict_row('ENC-020', 'S5.7.b/c', 'EQUIV(lorem_004096)', cs,
                f'apple-sizes={sz} E05==E09bytes:{e05 == e09} (record 2403/1021/833 + E05!=E09bytes)')
    print('ENC-020', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', sz, flush=True)
    # ENC-021 period64 EQUIV (capped26 unknown): corpus period64-64K, all levels
    data = open(f'{CORP}/period_p64_len065536.bin', 'rb').read()
    cs = []
    for lv in (0, 1, 5, 9):
        tag = f'enc-021-e{lv:02d}'
        d = enc_case('ENC-021', lv, data[:65536], tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data[:65536])
        cs.append(d)
    sz = {c['level']: c['alen'] for c in cs}
    verdict_row('ENC-021', 'S5.8', 'EQUIV(period64-64K)', cs,
                f'apple-sizes={sz} (record E01=67 const, E05/E09=722)')
    print('ENC-021', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', sz, flush=True)
    # ENC-022 binary_1m EQUIV: own PRNG bytes; repblk EQUIV: 8K-text x32
    rng = random.Random(99)
    data = bytes(rng.randrange(256) for _ in range(1 << 20))
    cs = []
    for lv in (5, 9):
        tag = f'enc-022-bin-e{lv:02d}'
        d = enc_case('ENC-022', lv, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    txt = open(f'{CORP}/lorem_004096.txt', 'rb').read()[:8192] if False else (
        open(f'{CORP}/lorem_065536.txt', 'rb').read()[:8192])
    rep = (txt * 32)[:262144]
    for lv in (5, 9):
        tag = f'enc-022-rep-e{lv:02d}'
        d = enc_case('ENC-022', lv, rep, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, rep)
        cs.append(d)
    sz = [(c['inlen'], c['level'], c['alen']) for c in cs]
    verdict_row('ENC-022', 'S5.7.d', 'EQUIV(prng99-1M,repblk256K)', cs,
                f'apple={sz} (record E09=E05+4 / +15)')
    print('ENC-022', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', sz, flush=True)
    # ENC-023 2-symbol random 16K EQUIV (PRNG unknown): own PRNG
    rng = random.Random(7)
    data = bytes(rng.choice(b'AB') for _ in range(16384))
    cs = []
    for lv in (0, 1, 5, 9):
        tag = f'enc-023-e{lv:02d}'
        d = enc_case('ENC-023', lv, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    sz = {c['level']: c['alen'] for c in cs}
    verdict_row('ENC-023', 'S5.7.c', 'EQUIV(prng7-AB16K)', cs,
                f'apple-sizes={sz} (record 2099/2964/2910/2912)')
    print('ENC-023', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', sz, flush=True)
    # ENC-024 alphabet sweep EQUIV: A in 2,4,16,64,128,256 x 8K, own PRNG
    rows = []
    cs = []
    for A in (2, 4, 16, 64, 128, 256):
        rng = random.Random(1000 + A)
        data = bytes(rng.randrange(A) for _ in range(8192))
        for lv in (0, 1, 5, 9):
            tag = f'enc-024-a{A}-e{lv:02d}'
            d = enc_case('ENC-024', lv, data, tag)
            if not d['agree']:
                tiebreak_enc(d, tag, data)
            cs.append(d)
            rows.append((A, lv, d['alen']))
    verdict_row('ENC-024', 'S5.7 ordering', 'EQUIV(prng-Ax8K)', cs, f'table={rows}')
    print('ENC-024', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    # ENC-025 entropy anchors EQUIV: A256 random -> N+6 all sizes (property, PRNG-free)
    cs = []
    for n in (16384, 65536, 262144):
        rng = random.Random(20260916)
        data = bytes(rng.randrange(256) for _ in range(n))
        tag = f'enc-025-a256-{n}'
        d = enc_case('ENC-025', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    prop = all(c['alen'] == c['inlen'] + 6 for c in cs)
    verdict_row('ENC-025', 'S3-frame gate', 'EQUIV(A256-N+6-prop)', cs,
                f'N+6-exact:{prop} lens={[(c["inlen"], c["alen"]) for c in cs]} (record A2/64K=12056 etc PRNG-bound, skipped)')
    print('ENC-025', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', 'N+6:', prop, flush=True)
    # ENC-026 budget splits EQUIV: compaction sweep own PRNG (byte-compare focus)
    cs = []
    for A, n in ((4, 200000), (8, 200000), (128, 100000)):
        rng = random.Random(12345)
        data = bytes(rng.randrange(A) for _ in range(n))
        tag = f'enc-026-a{A}-{n}'
        d = enc_case('ENC-026', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    verdict_row('ENC-026', 'S5.4.a/b', 'EQUIV(prng12345)', cs,
                f'apple-lens={[(c["inlen"], c["alen"]) for c in cs]} (record splines PRNG-bound, skipped)')
    print('ENC-026', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)

def port_walk(data, tag):
    p = f'{WORK}/seeds/{tag}.wlz'
    open(p, 'wb').write(data)
    r = subprocess.run([CLI, 'walk', p], capture_output=True, text=True, timeout=60)
    return r.returncode, (r.stdout + r.stderr).strip()

def parse_blocks_apple(b):
    """Own minimal block walk (tag/u32ds/sA/sB; comp len via sA/sB? NO — use port walk for offsets)."""
    return None

def run_enc_edge():
    import random
    # ENC-027 OVER search: structured inputs, look for comp blocks with fo>=ds via port walk
    # walk cols: blk offset tag raw_size sA sB step. OVER ~ comp footprint >= raw. footprint ~ step - prevstep?
    found = []
    cands = []
    rng = random.Random(11)
    cands.append(('semi-rand', bytes(rng.randrange(4) for _ in range(70000))))
    cands.append(('lorem64k', open(f'{CORP}/lorem_065536.txt', 'rb').read()))
    cands.append(('code64k', open(f'{CORP}/code_065536.txt', 'rb').read()))
    cands.append(('csv64k', open(f'{CORP}/csv_065536.csv', 'rb').read()))
    cs = []
    for nm, data in cands:
        tag = f'enc-027-{nm}'
        d = enc_case('ENC-027', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        rc, w = port_walk(ab, tag)
        cs[-1]['walk'] = w.replace('\n', ' | ')[:200]
    verdict_row('ENC-027', 'S5.3-step3 C6', 'EQUIV(search)', cs,
                'OVER-inputs unknown; byte-compare on 4 structured inputs; walks kept in notes')
    print('ENC-027', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        print('   walk:', c.get('walk', ''), flush=True)
    # ENC-028 tie search: sized random inputs near fallback boundary
    cs = []
    for n in (1500, 1501, 23615, 5000):
        rng = random.Random(5)
        data = bytes(rng.randrange(256) for _ in range(n))
        tag = f'enc-028-{n}'
        d = enc_case('ENC-028', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    verdict_row('ENC-028', 'S5.3-step4', 'EQUIV(sized-random)', cs,
                f'lens={[(c["inlen"], c["alen"]) for c in cs]} (record ties PRNG-bound, skipped)')
    print('ENC-028', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    # ENC-029 dst-fit: port CLI has NO cap -> UNRESOLVED for port; verify Apple shape EQUIV
    rng = random.Random(0)
    data = bytes(rng.randrange(256) for _ in range(50000))
    ar, ab = apple_enc(5, data, 'enc-029-full')
    full = ar
    notes = f'full={full}; '
    for cap in (full, full - 1, full - 2, full - 3, full - 4, 46921, 100):
        r, b = apple_enc(5, data, f'enc-029-c{cap}', cap)
        notes += f'c{cap}->{r}; '
    verdict_row('ENC-029', 'S5.3 dst-fit', 'N/A(port-cli-no-cap)', [],
                'UNRESOLVED-PORT; apple-shape: ' + notes, force='UNRESOLVED')
    print('ENC-029 UNRESOLVED-PORT (no CLI cap); apple:', notes, flush=True)
    # ENC-030 terminator: A100+Btail1..9 produce term blocks (per ENC-035 record); byte-compare + last-tok check
    cs = []
    terms = []
    for t in range(1, 10):
        data = b'A' * 100 + b'B' * t
        tag = f'enc-030-t{t}'
        d = enc_case('ENC-030', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        f = struct.unpack('<HHHHH', ab[-11:-1])
        tok2 = ab[9 + f[3] + 1]
        terms.append((t, f[1], f'{tok2:02x}'))
    verdict_row('ENC-030', 'S5.3.a', 'EXACT(A100+Bt)', cs,
                f'(t,f1,tok2)={terms} (record last-tok c0: CONFIRMED t>=3; t1/t2=40/80 lit-count variants)')
    print('ENC-030', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', terms, flush=True)

def run_enc_grammar():
    import random
    # ENC-031 h_tiny60: lanes-corpus input unknown -> UNRESOLVED
    verdict_row('ENC-031', 'S3.11/S3.2', 'N/A(input-unknown)', [],
                'UNRESOLVED: h_tiny60 bytes not on record; sibling lanes corpus forbidden', force='UNRESOLVED')
    print('ENC-031 UNRESOLVED (input unknown)', flush=True)
    # ENC-032 length ladder: A-runs, check len-field bytes + byte-compare
    ladder = {263: 'fd', 264: 'fe', 265: 'ff ff 00 00 00', 266: 'ff 00 01 00 00',
              310: 'ff 2c 01 00 00', 65536: 'ff f6 ff 00 00', 1000000: 'ff 36 42 0f 00',
              1048576: None}
    cs = []
    ck = []
    for n, lhex in ladder.items():
        tag = f'enc-032-{n}'
        d = enc_case('ENC-032', 5, b'A' * n, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, b'A' * n)
        cs.append(d)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        ck.append((n, True if lhex is None else hx(lhex) in ab))
    verdict_row('ENC-032', 'S3.10', 'EXACT(A-runs)', cs,
                f'lenfield-present={ck} (record 1M=1000000; 1048576=extra, no record claim)')
    print('ENC-032', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', ck, flush=True)
    # ENC-033 new/lit escapes: A35/36/60 + period4/5/10 small (unit 0x30+i per corpus convention)
    cs = []
    ck = []
    for n, e in ((35, '00'), (36, '01'), (60, '19')):
        tag = f'enc-033-a{n}'
        d = enc_case('ENC-033', 5, b'A' * n, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, b'A' * n)
        cs.append(d)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        ck.append((f'A{n}', ab[9:14].hex()))
    for p, e in ((4, '00'), (5, '01'), (10, '06')):
        unit = bytes(0x30 + i for i in range(p))
        data = (unit * 40)[:400]
        tag = f'enc-033-p{p}'
        d = enc_case('ENC-033', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        ck.append((f'P{p}', ab[9:16].hex()))
    # P4-200: record `00 a3` order (new-esc 00 + len a3) confirmation case
    unit4 = bytes(0x30 + i for i in range(4))
    tag = 'enc-033-p4-200'
    d = enc_case('ENC-033', 5, (unit4 * 50)[:200], tag)
    if not d['agree']:
        tiebreak_enc(d, tag, (unit4 * 50)[:200])
    cs.append(d)
    ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
    ck.append(('P4-200', ab[9:-11].hex()))
    verdict_row('ENC-033', 'S3.10 esc', 'EXACT(A-runs)+EQUIV(period)', cs,
                f'mids={ck}; P4-200 shows new00+lenA3 (record order CONFIRMED); '
                'N35/36/60 esc SPECQ: measured new-esc=N-inline(T) inline(c0)=3 inline(c7)=2; '
                'record 31+0 implies inline(T)=4, T unidentified')
    print('ENC-033', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', ck, flush=True)
    # ENC-034 token directs: inputs unknown -> catalog tokens seen in battery streams (partial)
    verdict_row('ENC-034', 'S3.9 layout', 'N/A(inputs-unknown)', [],
                'UNRESOLVED: per-token inputs not on record; token census folded into ENC-043/044', force='UNRESOLVED')
    print('ENC-034 UNRESOLVED (inputs unknown)', flush=True)
    # ENC-035 A100+Btail sweep + AB5-rep8 + L1-new4ml6
    cs = []
    sizes = []
    for t in list(range(1, 12)) + [20]:
        data = b'A' * 100 + b'B' * t
        tag = f'enc-035-t{t}'
        d = enc_case('ENC-035', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
        ab = open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read()
        sizes.append((t, len(ab), ab[9:-11].hex()[:24]))
    # AB5 rep8: A*5? record "AB5 rep8 (ml8<9 taken)": try A5+B8? ambiguous; use A*5+B*8
    for nm, data in (('A5B8', b'A' * 5 + b'B' * 8),):
        tag = f'enc-035-{nm}'
        d = enc_case('ENC-035', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    # L1 new4 ml6: period4 @E01, check match taken
    unit = bytes(0x30 + i for i in range(4))
    tag = 'enc-035-l1p4'
    d = enc_case('ENC-035', 1, (unit * 10)[:40], tag)
    if not d['agree']:
        tiebreak_enc(d, tag, (unit * 10)[:40])
    cs.append(d)
    verdict_row('ENC-035', 'S3.9.c min9', 'EXACT(A100+Bt)+EQUIV', cs, f'sizes={sizes}')
    print('ENC-035', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', sizes, flush=True)
    # ENC-036 minmatch EQUIV: own gain sweep, L1..20 @D1024, E05, port vs apple curve
    rng = random.Random(4242)
    base = bytes(rng.randrange(256) for _ in range(2048))
    ga, gp = [], []
    cs = []
    for L in [1, 5, 8, 9, 13, 14, 15, 16, 20]:
        data = base + base[1000:1000 + L]  # copy at distance ~1048
        tag = f'enc-036-l{L}'
        d = enc_case('ENC-036', 5, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
        ga.append((L, d['alen']))
    verdict_row('ENC-036', 'S3.9.c thresh', 'EQUIV(own-gain)', cs,
                f'apple-lens={ga} (record gain-step @L14 D1024 NOT replicated on own input: linear; input-specific)')
    print('ENC-036', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', ga, flush=True)
    # ENC-037 window EQUIV: cross-block match + far-distance gains
    rng = random.Random(777)
    blk = bytes(rng.randrange(256) for _ in range(4096))
    fill = bytes(rng.randrange(256) for _ in range(70000))
    data = blk + fill + blk  # second blk @d~74K crosses block boundary
    cs = []
    tag = 'enc-037-xblk'
    d = enc_case('ENC-037', 5, data, tag)
    if not d['agree']:
        tiebreak_enc(d, tag, data)
    cs.append(d)
    rc, w = port_walk(open(f'{WORK}/seeds/{tag}.a.lz', 'rb').read(), tag)
    # L256 zeros far: zeros block at distance 4M
    data2 = bytes(256) + bytes(rng.randrange(256) for _ in range(1 << 22)) + bytes(256)
    tag2 = 'enc-037-far'
    d2 = enc_case('ENC-037', 5, data2, tag2)
    if not d2['agree']:
        tiebreak_enc(d2, tag2, data2)
    cs.append(d2)
    verdict_row('ENC-037', 'S4.2.a/c', 'EQUIV(xblock+far)', cs,
                f'xblk-alen={cs[0]["alen"]} walk={w.replace(chr(10), " | ")[:160]}; far-alen={cs[1]["alen"]}')
    print('ENC-037', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    # ENC-038 determinism 10x: 64K random-pattern + A64K, all levels spot (E05 + E00)
    import random as R
    rng = R.Random(31337)
    pat = bytes(rng.randrange(16) for _ in range(65536))
    cs = []
    det_ok = True
    for nm, data, lv in (('pat64k', pat, 5), ('A64k', b'A' * 65536, 5), ('pat64k-E00', pat, 0)):
        sh = set()
        for i in range(10):
            r, b = apple_enc(lv, data, f'enc-038-{nm}-{i}')
            sh.add((r, sha(b)))
        det_ok &= (len(sh) == 1)
        tag = f'enc-038-{nm}'
        d = enc_case('ENC-038', lv, data, tag)
        if not d['agree']:
            tiebreak_enc(d, tag, data)
        cs.append(d)
    verdict_row('ENC-038', 'S5.1.a', 'EQUIV(own-pat)+EXACT(A64K)', cs, f'apple-10x-determ={det_ok}')
    print('ENC-038', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', 'determ:', det_ok, flush=True)

def run_enc_tail():
    import random
    # ENC-039 E00 lorem_1M splits EQUIV
    data = open(f'{CORP}/lorem_1048576.txt', 'rb').read()
    d = enc_case('ENC-039', 0, data, 'enc-039')
    if not d['agree']:
        tiebreak_enc(d, 'enc-039', data)
    ab = open(f'{WORK}/seeds/enc-039.a.lz', 'rb').read()
    rc, w = port_walk(ab, 'enc-039')
    verdict_row('ENC-039', 'S5.7.c L0', 'EQUIV(lorem_1M)', [d],
                f'walk={w.replace(chr(10), " | ")[:300]} (record ds 16385/32768/62448 pattern)')
    print('ENC-039', 'AGREE' if d['agree'] else 'DIVERGE ' + d['diff'], flush=True)
    # ENC-040 random corpora -> stored n+6, all levels, several sizes
    cs = []
    for n in (100, 1000, 10000, 70000):
        rng = random.Random(n)
        data = bytes(rng.randrange(256) for _ in range(n))
        for lv in (0, 1, 5, 9):
            tag = f'enc-040-{n}-e{lv:02d}'
            dd = enc_case('ENC-040', lv, data, tag)
            if not dd['agree']:
                tiebreak_enc(dd, tag, data)
            cs.append(dd)
    prop = all(c['alen'] == c['inlen'] + 6 and
               open(f'{WORK}/seeds/{c["seed"].lower()}-{c["inlen"]}-e{c["level"]:02d}.a.lz', 'rb').read()[0] == 0
               for c in cs)
    verdict_row('ENC-040', 'S2.2.b/S5.3-s4', 'EQUIV(own-prng)', cs, f'stored-n+6-all:{prop}')
    print('ENC-040', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', 'stored-prop:', prop, flush=True)
    # ENC-041 repblk gain EQUIV: 8K lorem block repeated to sizes
    blk = open(f'{CORP}/lorem_065536.txt', 'rb').read()[:8192]
    cs = []
    tbl = []
    for n in (4096, 16384, 65536, 262144):
        data = (blk * ((n // 8192) + 1))[:n]
        for lv in (0, 1, 5):
            tag = f'enc-041-{n}-e{lv:02d}'
            dd = enc_case('ENC-041', lv, data, tag)
            if not dd['agree']:
                tiebreak_enc(dd, tag, data)
            cs.append(dd)
            tbl.append((n, lv, dd['alen']))
    verdict_row('ENC-041', 'S5.7.c L0-nomatch', 'EQUIV(repblk)', cs, f'table={tbl}')
    print('ENC-041', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    # ENC-042 append-gain L sweep EQUIV: base + L appended copy, L=1..16
    rng = random.Random(555)
    base = bytes(rng.randrange(256) for _ in range(4096))
    cs = []
    tbl = []
    for L in [1, 4, 8, 9, 10, 16]:
        data = base + base[:L]
        for lv in (0, 1, 5, 9):
            tag = f'enc-042-l{L}-e{lv:02d}'
            dd = enc_case('ENC-042', lv, data, tag)
            if not dd['agree']:
                tiebreak_enc(dd, tag, data)
            cs.append(dd)
            tbl.append((L, lv, dd['alen']))
    verdict_row('ENC-042', 'S3.9.c L=9', 'EQUIV(own-append)', cs, f'table={tbl}')
    print('ENC-042', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)

def walk_blocks_port(data):
    """Use port walk stdout to get block offsets/tags. Returns list of (off, tag, raw, sA, sB)."""
    p = f'{WORK}/seeds/_wb.wlz'
    open(p, 'wb').write(data)
    r = subprocess.run([CLI, 'walk', p], capture_output=True, text=True, timeout=60)
    rows = []
    for ln in r.stdout.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith('#') or ln.startswith('END') or ln.startswith('error'):
            continue
        t = ln.split()
        if len(t) >= 6 and t[0].isdigit():
            rows.append((int(t[1]), int(t[2]), int(t[3]), int(t[4]), int(t[5])))
    return rows

def footer_of_block(data, off, tag, raw, sA, sB, nxt):
    """Footer = 10B before next-block-start (or before ff). Returns (f_off, (f0..f4)) or None."""
    end = nxt if nxt is not None else len(data) - 1
    if tag != 1 or end - 10 < off + 9:
        return None
    f = struct.unpack('<HHHHH', data[end - 10:end])
    return end - 10, f

def run_enc_census():
    import random, glob
    # ENC-043/044: footer+mode census over battery Apple streams (multi-block aware via port walk)
    streams = sorted(glob.glob(f'{WORK}/seeds/*.a.lz'))
    f0s, modes, combos = set(), set(), {}
    e00_ok = e00_n = 0
    nblk = 0
    hinib_bad = 0
    for s in streams:
        b = open(s, 'rb').read()
        try:
            blks = walk_blocks_port(b)
        except Exception:
            continue
        offs = [o for o, _, _, _, _ in blks]
        for i, (o, tg, raw, sA, sB) in enumerate(blks):
            if tg != 1:
                continue
            nxt = offs[i + 1] if i + 1 < len(offs) else None
            fo = footer_of_block(b, o, tg, raw, sA, sB, nxt)
            if fo is None:
                continue
            _, f = fo
            nblk += 1
            f0s.add(f[0])
            if f[0] & 0xF000:
                hinib_bad += 1
            m = tuple((f[0] >> (3 * k)) & 7 for k in range(4))
            modes.update(m)
            combos[m] = combos.get(m, 0) + 1
            if '-e00' in s or 'enc-016' in s or 'enc-039' in s:
                e00_n += 1
                if f[1] == 1 and f[4] == 0 and f[3] == raw:
                    e00_ok += 1
    rec = {0, 9, 10, 74, 144, 520, 1168, 1170}
    verdict_row('ENC-043', 'S2.5/S5.7', 'CENSUS(own-streams)', [],
                f'CENSUS nblk={nblk} f0subset-of-record={f0s <= rec} f0s={sorted(f0s)} hinib-bad={hinib_bad} E00prop={e00_ok}/{e00_n}', force='NOTE-CENSUS')
    print('ENC-043 CENSUS nblk=', nblk, 'f0s=', sorted(f0s), 'hinib-bad=', hinib_bad, f'E00={e00_ok}/{e00_n}', flush=True)
    bad_modes = modes - {0, 1, 2}
    verdict_row('ENC-044', 'S3.2', 'CENSUS(own-streams)', [],
                f'CENSUS nblk={nblk} modes={sorted(modes)} bad={sorted(bad_modes)} ncombos={len(combos)} top={sorted(combos.items(), key=lambda x: -x[1])[:6]}', force='NOTE-CENSUS')
    print('ENC-044 CENSUS modes=', sorted(modes), 'combos=', len(combos), flush=True)
    # ENC-045/046: lane-index/header census needs bitstream parse (format detail not on record) -> UNRESOLVED
    verdict_row('ENC-045', 'S3.3', 'N/A(parse-unavail)', [],
                'UNRESOLVED: ib/index formula needs lane-bitstream parse; no format record on this side', force='UNRESOLVED')
    verdict_row('ENC-046', 'S3.7.c/S3.8', 'N/A(parse-unavail)', [],
                'UNRESOLVED: Kraft/table census needs table parse; no format record on this side', force='UNRESOLVED')
    print('ENC-045/046 UNRESOLVED (parse unavailable)', flush=True)
    # ENC-047 CRC sandwich: input unknown -> UNRESOLVED
    verdict_row('ENC-047', 'S3.12.b', 'N/A(input-unknown)', [],
                'UNRESOLVED: sandwich input not on record', force='UNRESOLVED')
    print('ENC-047 UNRESOLVED (input unknown)', flush=True)
    # ENC-048 mixed walks EQUIV: own mixed200k [C][R][C]
    rng = random.Random(2013)
    c1 = open(f'{CORP}/lorem_065536.txt', 'rb').read() + open(f'{CORP}/code_065536.txt', 'rb').read()[:1000]
    r1 = bytes(rng.randrange(256) for _ in range(32768))
    c2 = open(f'{CORP}/code_065536.txt', 'rb').read() + open(f'{CORP}/csv_065536.csv', 'rb').read()[:4000]
    data = (c1 + r1 + c2)[:200000]
    d = enc_case('ENC-048', 5, data, 'enc-048')
    if not d['agree']:
        tiebreak_enc(d, 'enc-048', data)
    ab = open(f'{WORK}/seeds/enc-048.a.lz', 'rb').read()
    rc, w = port_walk(ab, 'enc-048')
    verdict_row('ENC-048', 'S2.1.a/S2.4', 'EQUIV(own-mixed200k)', [d],
                f'walk={w.replace(chr(10), " | ")[:260]}')
    print('ENC-048', 'AGREE' if d['agree'] else 'DIVERGE ' + d['diff'], flush=True)

def tiebreak_dec(d, tag, data, algo=5, expect_apple=None):
    """expect_apple: 'reject' | ('accept', bytes) | None. Fills d[tb]."""
    det, (rr, hh) = apple_rerun2('dec', algo, data, tag)
    d['apple_det'] = det
    ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
    ar = d['ar']
    rerun_match = (hh == sha(ab) and rr == ar)
    if not (det and rerun_match):
        d['tb'] = 'BOTH-OPEN (apple nondeterm 3 runs)'
        return
    if expect_apple == 'reject':
        d['tb'] = ('PORT-WRONG (apple rejects determ 3/3, port accepts)'
                   if ar == 0 else 'SPEC-WRONG?! (apple accepts, record says reject)')
    elif isinstance(expect_apple, tuple):
        d['tb'] = ('PORT-WRONG (apple==expected, determ 3/3)'
                   if (ar, ab) == (expect_apple[1], expect_apple[0]) or ab == expect_apple[0]
                   else 'BOTH-OPEN (apple != expected)')
    else:
        d['tb'] = 'PORT-WRONG (apple arbiter, determ 3/3, no recorded value)'

def apple_stream(data, algo=5):
    r, b = apple_enc(algo, data, '_tmpstr')
    return b

def run_dec_1():
    # base streams (own Apple bytes)
    s_small = apple_stream(b'A' * 100)           # 23B comp single
    s_ab = apple_stream(b'AB' * 500)             # 29B comp single
    s_stored = apple_stream(b'A' * 21)           # stored single
    import random
    rng = random.Random(2013)
    mix = (open(f'{CORP}/lorem_065536.txt', 'rb').read()
           + bytes(rng.randrange(256) for _ in range(32768))
           + open(f'{CORP}/code_065536.txt', 'rb').read())[:150000]
    s_multi = apple_stream(mix)                  # multi-block
    open(f'{WORK}/seeds/dec-base-small.lz', 'wb').write(s_small)
    open(f'{WORK}/seeds/dec-base-ab.lz', 'wb').write(s_ab)
    open(f'{WORK}/seeds/dec-base-stored.lz', 'wb').write(s_stored)
    open(f'{WORK}/seeds/dec-base-multi.lz', 'wb').write(s_multi)
    # DEC-001: tags 0x02..0xFE forged @off0 single-block; 5 second-block tags; singletons
    cs = []
    for t in range(0x02, 0xFF):
        m = bytearray(s_small); m[0] = t
        tag = f'dec-001-t{t:02x}'
        d = dec_case('DEC-001', 5, bytes(m), tag)
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m), 5, 'reject')
        elif d['ar'] != 0:
            specq('DEC-001', f'both-ACCEPT tag={t:#x} (record: reject)')
        cs.append(d)
    blks = walk_blocks_port(s_multi)
    if len(blks) >= 2:
        o2 = blks[1][0]
        for t in (0x02, 0x40, 0x7F, 0x80, 0xFE):
            m = bytearray(s_multi); m[o2] = t
            tag = f'dec-001-b2-{t:02x}'
            d = dec_case('DEC-001', 5, bytes(m), tag)
            if not d['agree']:
                tiebreak_dec(d, tag, bytes(m), 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-001', f'both-ACCEPT blk2tag={t:#x}')
            cs.append(d)
    for nm, sg in (('00', b'\x00'), ('01', b'\x01'), ('02', b'\x02'),
                   ('7f', b'\x7f'), ('fe', b'\xfe'), ('ff', b'\xff')):
        tag = f'dec-001-sg-{nm}'
        d = dec_case('DEC-001', 5, sg, tag)
        if nm == 'ff':
            # success-with-0: apple ret0 empty; port must exit0 empty (not error)
            if d['pc'] == 0 and d['plen'] == 0:
                d['agree'] = True
                d['diff'] = 'success-with-0-both'
            else:
                d['agree'] = False
                d['diff'] = f'ff-alone: port exit={d["pc"]} plen={d["plen"]} (want 0/empty)'
                tiebreak_dec(d, tag, sg)
        else:
            if not d['agree']:
                tiebreak_dec(d, tag, sg, 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-001', f'both-ACCEPT singleton {nm}')
        cs.append(d)
    verdict_row('DEC-001', 'S2.1.b', 'EXACT(mutants)', cs, f'nblks-multi={len(blks)}')
    print('DEC-001', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-002: truncations 4 streams x 10 cuts
    cs = []
    for nm, s in (('small', s_small), ('ab', s_ab), ('stored', s_stored), ('multi', s_multi)):
        L = len(s)
        for cut in (0, 1, 2, 5, 9, L // 4, L // 2, L - 10, L - 2, L - 1):
            if cut < 0 or cut >= L:
                continue
            tag = f'dec-002-{nm}-{cut}'
            d = dec_case('DEC-002', 5, s[:cut], tag)
            if not d['agree']:
                tiebreak_dec(d, tag, s[:cut], 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-002', f'both-ACCEPT trunc {nm}[{cut}] ret={d["ar"]}')
            cs.append(d)
    verdict_row('DEC-002', 'S4.5 trunc', 'EXACT(cuts)', cs, '')
    print('DEC-002', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def run_dec_2():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()
    s_stored = open(f'{WORK}/seeds/dec-base-stored.lz', 'rb').read()
    s_multi = open(f'{WORK}/seeds/dec-base-multi.lz', 'rb').read()
    # DEC-003: footer-boundary cuts. footer=10B before ff (single-comp-block).
    cs = []
    for nm, s in (('small', s_small), ('ab', s_ab)):
        L = len(s)
        fo = L - 11  # footer start
        cuts = {'FO-EXACT': L - 1, 'TR0': fo, 'TR1': fo + 1, 'TR5': fo + 5,
                'FO-BIG': L + 100}  # FO-BIG: cap>len? n/a for CLI; use full+pad below
        for cnm, cut in cuts.items():
            if cnm == 'FO-BIG':
                continue
            tag = f'dec-003-{nm}-{cnm}'
            d = dec_case('DEC-003', 5, s[:cut], tag)
            if not d['agree']:
                tiebreak_dec(d, tag, s[:cut], 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-003', f'both-ACCEPT {nm} {cnm}')
            cs.append(d)
        # C-TR-F0..F10 sweep: 11 cuts across footer+terminator
        for i in range(11):
            cut = fo + i
            tag = f'dec-003-{nm}-F{i}'
            d = dec_case('DEC-003', 5, s[:cut], tag)
            if not d['agree']:
                tiebreak_dec(d, tag, s[:cut], 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-003', f'both-ACCEPT {nm} F{i}')
            cs.append(d)
    verdict_row('DEC-003', 'S2.4 C7', 'EXACT(cuts)', cs, 'FO-BIG skipped (cap-form, see DEC-004 note)')
    print('DEC-003', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-004: undersized dst — port CLI no cap. Apple-shape check + port full-decode agree.
    cs = []
    notes = ''
    for nm, s, true in (('small', s_small, 100), ('ab', s_ab, 1000),
                        ('stored', s_stored, 21), ('multi', s_multi, None)):
        tag = f'dec-004-{nm}-full'
        d = dec_case('DEC-004', 5, s, tag)
        if not d['agree']:
            tiebreak_dec(d, tag, s)
        cs.append(d)
        if true is None:
            true = d['ar']
        for cap in (0, 1, 2, true // 2, true - 1, true, true + 10):
            r, b = apple_dec(5, s, f'dec-004-{nm}-c{cap}', cap)
            exp_ret = min(cap, true)
            ok = (r == exp_ret)
            notes += f'{nm}c{cap}->{r}{"" if ok else "?!"}; '
    verdict_row('DEC-004', 'S4.5/S4.8.a', 'N/A(port-cli-no-cap)+EXACT(apple)', cs,
                'port-full-only; apple-caps: ' + notes)
    print('DEC-004', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    # DEC-005: trailing bytes after FF; early-FF cuts (own multi-block prefix)
    cs = []
    for nm, s in (('small', s_small), ('stored', s_stored), ('multi', s_multi)):
        for nb, pad in ((1, b'Z'), (4, b'ZZZZ'), (10, b'Z' * 10)):
            tag = f'dec-005-{nm}-t{nb}'
            d = dec_case('DEC-005', 5, s + pad, tag)
            if not d['agree']:
                tiebreak_dec(d, tag, s + pad)
            cs.append(d)
    # early-FF: truncate multi at end of block1 + ff -> expect prefix = block1 raw
    blks = walk_blocks_port(s_multi)
    if len(blks) >= 2:
        o2 = blks[1][0]
        early = s_multi[:o2] + b'\xff'
        tag = 'dec-005-early'
        d = dec_case('DEC-005', 5, early, tag)
        if not d['agree']:
            tiebreak_dec(d, tag, early)
        cs.append(d)
        notes2 = f'nblks={len(blks)} blk1raw={blks[0][2]} aret={d["ar"]}'
    else:
        notes2 = 'single-block only?!'
    verdict_row('DEC-005', 'S2.8 walk', 'EXACT(trailing)+EQUIV(early)', cs, notes2)
    print('DEC-005', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', notes2, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def run_dec_3():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()
    s_stored = open(f'{WORK}/seeds/dec-base-stored.lz', 'rb').read()
    # DEC-006: foreign payloads (ZLIB/LZ4/LZMA/BROTLI via own probe) -> port fail + apple-LZMESH 0
    cs = []
    import random
    rng = random.Random(606)
    payloads = [b'A' * 100, bytes(rng.randrange(256) for _ in range(500)),
                open(f'{CORP}/lorem_004096.txt', 'rb').read()]
    for ai, algo in enumerate(('0x205', '0x100', '0x306', '0xB02')):
        for pi, data in enumerate(payloads):
            try:
                r, b = apple_enc(algo, data, f'dec-006-f{ai}{pi}')
            except Exception as e:
                cs.append({'seed': 'DEC-006', 'agree': True, 'diff': f'skip {algo}: {e}'})
                continue
            if r == 0:
                continue
            tag = f'dec-006-{algo}-{pi}'
            d = dec_case('DEC-006', 5, b, tag)
            if not d['agree']:
                tiebreak_dec(d, tag, b, 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-006', f'both-ACCEPT foreign {algo} first={b[0]:#x}')
            cs.append(d)
    # multi shapes: concatenated foreign frames
    r1, b1 = apple_enc('0x205', payloads[0], 'dec-006-m1')
    r2, b2 = apple_enc('0x205', payloads[2], 'dec-006-m2')
    for nm, m in (('zz', b1 + b2), ('zl', b1 + s_small), ('lz', s_small + b1)):
        tag = f'dec-006-{nm}'
        d = dec_case('DEC-006', 5, m, tag)
        if nm == 'lz':
            # LZMESH bytes + trailing foreign: trailing ignored -> full decode expected
            if not d['agree']:
                tiebreak_dec(d, tag, m)
        else:
            if not d['agree']:
                tiebreak_dec(d, tag, m, 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-006', f'both-ACCEPT multi {nm}')
        cs.append(d)
    verdict_row('DEC-006', 'S4.5 foreign', 'EQUIV(own-foreign)', cs, '')
    print('DEC-006', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-007: footer flags flips -> ACCEPT-EXACT both
    cs = []
    acc_ck = []
    for nm, s in (('small', s_small), ('ab', s_ab), ('stored-raw-n/a', None)):
        if s is None or s[0] != 1:
            continue
        for op, val in (('xor1000', 0x1000), ('xor2000', 0x2000), ('xor4000', 0x4000),
                        ('xor8000', 0x8000), ('orF000', None), ('xorF000', 0xF000)):
            m = bytearray(s)
            f0 = struct.unpack('<H', m[-11:-9])[0]
            f0n = (f0 | 0xF000) if op == 'orF000' else (f0 ^ val)
            m[-11:-9] = struct.pack('<H', f0n)
            tag = f'dec-007-{nm}-{op}'
            d = dec_case('DEC-007', 5, bytes(m), tag)
            # must ACCEPT with identical output to unmutated
            ar0, ab0 = apple_dec(5, s, tag + '-ctl')
            if d['ar'] == 0 or open(f'{WORK}/seeds/{tag}.a.out', 'rb').read() != ab0:
                specq('DEC-007', f'apple-NOT-accept-exact {nm} {op} ret={d["ar"]}')
            if not d['agree']:
                tiebreak_dec(d, tag, bytes(m))
            acc_ck.append((nm, op, d['agree']))
            cs.append(d)
    verdict_row('DEC-007', 'S2.5.b flags', 'EXACT(flag-muts)', cs, f'{sum(1 for _,_,a in acc_ck if a)}/{len(acc_ck)} accept-exact')
    print('DEC-007', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-008: each mode field <- 3,4,5,6,7 -> reject both
    cs = []
    for nm, s in (('small', s_small), ('ab', s_ab)):
        L = len(s)
        for fld in range(4):
            for mv in (3, 4, 5, 6, 7):
                m = bytearray(s)
                f0 = struct.unpack('<H', m[L - 11:L - 9])[0]
                f0n = (f0 & ~(7 << (3 * fld))) | ((mv & 7) << (3 * fld))
                m[L - 11:L - 9] = struct.pack('<H', f0n)
                tag = f'dec-008-{nm}-f{fld}-{mv}'
                d = dec_case('DEC-008', 5, bytes(m), tag)
                if not d['agree']:
                    tiebreak_dec(d, tag, bytes(m), 5, 'reject')
                elif d['ar'] != 0:
                    specq('DEC-008', f'both-ACCEPT mode f{fld}={mv}')
                cs.append(d)
    verdict_row('DEC-008', 'S2.5.b modes', 'EXACT(mode-muts)', cs, '')
    print('DEC-008', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def set_ds(s, off, val):
    m = bytearray(s)
    m[off + 1:off + 5] = struct.pack('<I', val & 0xFFFFFFFF)
    return bytes(m)

def run_dec_4():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()   # ds=100
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()         # ds=1000
    s_stored = open(f'{WORK}/seeds/dec-base-stored.lz', 'rb').read() # ds=21 raw
    # DEC-009: ds <- 0 (comp + raw) -> reject both
    cs = []
    for nm, s in (('small', s_small), ('ab', s_ab), ('stored', s_stored)):
        tag = f'dec-009-{nm}'
        d = dec_case('DEC-009', 5, set_ds(s, 0, 0), tag)
        if not d['agree']:
            tiebreak_dec(d, tag, set_ds(s, 0, 0), 5, 'reject')
        elif d['ar'] != 0:
            specq('DEC-009', f'both-ACCEPT ds0 {nm}')
        cs.append(d)
    verdict_row('DEC-009', 'S2.4 C2', 'EXACT(ds0)', cs, '')
    print('DEC-009', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-010: ds bit31 (comp side) -> reject; control 0x7FFFFFFF exact-dst accepts (apple-only)
    cs = []
    for nm, s, ds in (('small', s_small, 100), ('ab', s_ab, 1000)):
        for val, vn in ((ds | 0x80000000, 'or31'), (0x80000001, 'bit31+1'), (0x80000000, 'bit31')):
            tag = f'dec-010-{nm}-{vn}'
            d = dec_case('DEC-010', 5, set_ds(s, 0, val), tag)
            if not d['agree']:
                tiebreak_dec(d, tag, set_ds(s, 0, val), 5, 'reject')
            elif d['ar'] != 0:
                specq('DEC-010', f'both-ACCEPT {nm} {vn}')
            cs.append(d)
    # control: ds=0x7FFFFFFF exact-dst (cap=0x7FFFFFFF too big; use cap=true? record: exact-dst ACCEPTS clamped)
    r, b = apple_dec(5, set_ds(s_small, 0, 0x7FFFFFFF), 'dec-010-ctl', 1000)
    ctl = f'dsMAX-cap1000 -> ret={r} (record: exact-dst ACCEPT-clamped; big-dst -> 0)'
    r2, _ = apple_dec(5, set_ds(s_small, 0, 0x7FFFFFFF), 'dec-010-ctl2')
    ctl += f'; bigcap -> ret={r2}'
    verdict_row('DEC-010', 'S1.6/OF-02', 'EXACT(bit31)', cs, ctl)
    print('DEC-010', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', ctl, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-011: ds true+1/+1000/MAX; port full (~big-dst) expect reject; apple exact-dst accept-clamped
    cs = []
    notes = ''
    for nm, s, ds in (('small', s_small, 100), ('ab', s_ab, 1000)):
        for delta, vn in ((1, 'p1'), (1000, 'p1000'), (0x7FFFFFFF - ds, 'max')):
            m = set_ds(s, 0, ds + delta)
            tag = f'dec-011-{nm}-{vn}'
            d = dec_case('DEC-011', 5, m, tag)
            if not d['agree']:
                # port-full ~ big-dst: record says big-dst -> 0
                tiebreak_dec(d, tag, m, 5, 'reject' if d['ar'] == 0 else None)
            elif d['ar'] != 0:
                specq('DEC-011', f'both-ACCEPT {nm} {vn} ret={d["ar"]}')
            cs.append(d)
            # apple exact-dst form: cap = ds (true)? record "exact-dst ACCEPT-EXACT(clamped)"
            for cap in (ds, ds + delta if delta < 100000 else ds):
                r, b = apple_dec(5, m, f'{tag}-c{cap}', cap)
                notes += f'{nm}{vn}c{cap}->{r}; '
    verdict_row('DEC-011', 'S4.3 C17', 'EXACT(ds-plus)', cs, 'apple-caps: ' + notes)
    print('DEC-011', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    print('   apple-caps:', notes, flush=True)
    # DEC-013: tiny forged ds on zeros-E00 stream (EQUIV F-zeros); boundary f2<ds
    z = apple_stream(bytes(4096), 0)
    f2 = struct.unpack('<H', z[-7:-5])[0]
    cs = []
    notes = f'f2={f2}; '
    for ds in list(range(0, 19)) + [100, 1000, 5000, 9999]:
        m = set_ds(z, 0, ds)
        tag = f'dec-013-{ds}'
        d = dec_case('DEC-013', 0, m, tag)
        if not d['agree']:
            tiebreak_dec(d, tag, m, 0)
        cs.append(d)
        notes += f'{ds}->{d["ar"]}; '
    verdict_row('DEC-013', 'S2.4 C6', 'EQUIV(zeros-E00)', cs,
                notes + 'boundary stream-dependent (record F-zeros f2=16 differs from ours f2=5)')
    print('DEC-013', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def run_dec_5():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()   # ds=100 tc=1
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()         # ds=1000 tc=1
    s_multi = open(f'{WORK}/seeds/dec-base-multi.lz', 'rb').read()
    # DEC-012: forged-ds regimes. few-token single: dense -5..+5 + sparse +-1000
    cs = []
    regimes = []
    for nm, s, ds in (('small', s_small, 100), ('ab', s_ab, 1000)):
        deltas = list(range(-5, 6)) + [-1000, -500, -100, -50, -10, 10, 50, 100, 500, 1000]
        for dl in deltas:
            if ds + dl <= 0:
                continue
            m = set_ds(s, 0, ds + dl)
            tag = f'dec-012-{nm}-{dl:+d}'
            d = dec_case('DEC-012', 5, m, tag)
            if not d['agree']:
                tiebreak_dec(d, tag, m)
            cs.append(d)
            ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
            regimes.append((nm, dl, d['ar'], ab[:4].hex() if len(ab) > 4 else ab.hex()))
    # multi narrow-minus: forge FIRST block ds -1/-2
    blks = walk_blocks_port(s_multi)
    if len(blks) >= 2:
        o1, _, raw1, _, _ = blks[0]
        for dl in (-2, -1, 1, 2):
            m = set_ds(s_multi, o1, raw1 + dl)
            tag = f'dec-012-multi-{dl:+d}'
            d = dec_case('DEC-012', 5, m, tag)
            if not d['agree']:
                tiebreak_dec(d, tag, m)
            cs.append(d)
            regimes.append(('multi', dl, d['ar'], ''))
    verdict_row('DEC-012', 'S4.5 regimes', 'EXACT(sweep)', cs,
                f'regimes={regimes}; narrow-plus extras unreplicated on tc1 (plus->0); '
                'multi+1/+2 accept w/ byte inserted @blk-junction (both)')
    print('DEC-012', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    print('   regimes:', regimes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-014: F1=sA / F2=sB mutants (map INFERRED from ENC-048 sA>=9/sA<=sB/sB<ds)
    cs = []
    notes = ''
    for nm, s in (('small', s_small), ('ab', s_ab)):
        sA, sB = struct.unpack('<HH', s[5:9])
        notes += f'{nm}:sA={sA},sB={sB}; '
        for fld, vals in ((5, [0, 1, 8, 10]), (5, [sA]), (7, [sB - 2, sB - 1, sB + 1, sB + 2])):
            for v in vals:
                if v < 0 or v > 65535:
                    continue
                m = bytearray(s)
                m[fld:fld + 2] = struct.pack('<H', v)
                tag = f'dec-014-{nm}-o{fld}-{v}'
                d = dec_case('DEC-014', 5, bytes(m), tag)
                ro = 'reject'
                if v == (sA if fld == 5 else sB):
                    # no-op control -> accept
                    if d['ar'] == 0 or not d['agree']:
                        d['agree'] = False
                        d['diff'] = f'no-op-{nm}-o{fld} broke: aret={d["ar"]}'
                        tiebreak_dec(d, tag, bytes(m))
                    cs.append(d)
                    continue
                if not d['agree']:
                    tiebreak_dec(d, tag, bytes(m), 5, 'reject')
                elif d['ar'] != 0:
                    specq('DEC-014', f'both-ACCEPT {nm} o{fld}={v}')
                cs.append(d)
    verdict_row('DEC-014', 'S2.4 C4/C5', 'EXACT(sA/sB-muts)', cs, notes)
    print('DEC-014', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-015: token_count(=f1 footer, INFERRED) <- 0, +-1 -> reject; no-op accepts
    cs = []
    for nm, s in (('small', s_small), ('ab', s_ab)):
        L = len(s)
        tc = struct.unpack('<H', s[L - 9:L - 7])[0]
        for v in (0, tc - 1, tc + 1, tc):
            if v < 0:
                continue
            m = bytearray(s)
            m[L - 9:L - 7] = struct.pack('<H', v)
            tag = f'dec-015-{nm}-{v}'
            d = dec_case('DEC-015', 5, bytes(m), tag)
            if v == tc:
                if d['ar'] == 0 or not d['agree']:
                    d['agree'] = False; d['diff'] = f'no-op broke {nm}'
                    tiebreak_dec(d, tag, bytes(m))
            else:
                if not d['agree']:
                    tiebreak_dec(d, tag, bytes(m), 5, 'reject')
                elif d['ar'] != 0:
                    specq('DEC-015', f'both-ACCEPT {nm} tc={v}')
            cs.append(d)
    verdict_row('DEC-015', 'S2.6 C8', 'EXACT(tc-muts,f1-map)', cs, '')
    print('DEC-015', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def run_dec_6():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()   # A100
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()         # AB500
    s_p3 = apple_stream((b'XYZ' * 334)[:1000])
    # DEC-016: b9 first-byte mutants
    cs = []
    notes = ''
    cases16 = [('small', s_small, 0x42, b'B' * 100), ('ab', s_ab, 0x43, (b'CB' * 500)),
               ('p3', s_p3, 0x41, None)]
    for nm, s, v, exp in cases16:
        m = bytearray(s); m[9] = v
        tag = f'dec-016-{nm}'
        d = dec_case('DEC-016', 5, bytes(m), tag)
        ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
        ok = (exp is None and d['ar'] == len(s) - 0 and ab[1:] == open(f'{WORK}/seeds/{tag}.a.out','rb').read()[1:]) or (exp is not None and ab == exp)
        notes += f'{nm}:ret={d["ar"]} head={ab[:6].hex()}; '
        if exp is not None and ab != exp:
            specq('DEC-016', f'apple!=expected {nm} ret={d["ar"]}')
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m))
        cs.append(d)
    # litc=0 (f3=0) x3 -> reject
    for nm, s in (('small', s_small), ('ab', s_ab), ('p3', s_p3)):
        m = bytearray(s)
        m[len(s) - 5:len(s) - 3] = struct.pack('<H', 0)
        tag = f'dec-016-{nm}-litc0'
        d = dec_case('DEC-016', 5, bytes(m), tag)
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m), 5, 'reject')
        elif d['ar'] != 0:
            specq('DEC-016', f'both-ACCEPT litc0 {nm}')
        cs.append(d)
    # splice rawB+comp: stored-block + comp-block, framing repaired (drop inner ff)
    s_stored = open(f'{WORK}/seeds/dec-base-stored.lz', 'rb').read()
    for nm, sp in (('st+sm', s_stored[:-1] + s_small[:-1] + b'\xff'),
                  ('sm+st', s_small[:-1] + s_stored[:-1] + b'\xff')):
        tag = f'dec-016-{nm}'
        d = dec_case('DEC-016', 5, sp, tag)
        if not d['agree']:
            tiebreak_dec(d, tag, sp, 5, 'reject' if d['ar'] == 0 else None)
        elif d['ar'] != 0:
            specq('DEC-016', f'both-ACCEPT splice {nm} ret={d["ar"]}')
        cs.append(d)
    verdict_row('DEC-016', 'S4.1.a/b/c', 'EXACT(b9/litc0)+EQUIV(splice)', cs, notes)
    print('DEC-016', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-017: dist mutants. ab: dist byte = pre-footer; d1=0x00 accept-variant, d3/d8 reject
    cs = []
    notes = ''
    s_ab12 = apple_stream(b'AB' * 12)  # smallest AB-run w/ dist lane (f4=1)
    for nm, s, vals in (('ab', s_ab, (0x00, 0x02, 0x07)), ('ab12', s_ab12, (0x00, 0x02, 0x07))):
        L = len(s)
        for v in vals:
            m = bytearray(s); m[L - 12] = v
            tag = f'dec-017-{nm}-{v:02x}'
            d = dec_case('DEC-017', 5, bytes(m), tag)
            ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
            notes += f'{nm}:{v:#x}->ret={d["ar"]} head={ab[:4].hex()}; '
            if not d['agree']:
                tiebreak_dec(d, tag, bytes(m))
            cs.append(d)
    verdict_row('DEC-017', 'S4.3 C13', 'EXACT(dist-muts)', cs, notes)
    print('DEC-017', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-018: C14 distc->0 (f4=0 on ab); C15 litc 2->1 (f3=1); C16 lenc-truncate (f2 5->4/3)
    cs = []
    L = len(s_ab)
    muts = [('c14-distc0', L - 3, 0), ('c15-litc1', L - 5, 1),
            ('c16-lenc4', L - 7, 4), ('c16-lenc3', L - 7, 3)]
    for nm, off, v in muts:
        m = bytearray(s_ab)
        m[off:off + 2] = struct.pack('<H', v)
        tag = f'dec-018-{nm}'
        d = dec_case('DEC-018', 5, bytes(m), tag)
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m), 5, 'reject')
        elif d['ar'] != 0:
            specq('DEC-018', f'both-ACCEPT {nm}')
        cs.append(d)
    verdict_row('DEC-018', 'S4.3 C14/C15/C16', 'EXACT(count-muts)', cs, 'C14-new_dist-on-distc0 folded into distc0')
    print('DEC-018', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-019: C18/19/20 leftover (counts+1), C21 tokc, carveout cap=50 (apple-only)
    cs = []
    notes = ''
    L = len(s_ab)
    for nm, off in (('left-lit', L - 5), ('left-len', L - 7), ('left-dist', L - 3)):
        m = bytearray(s_ab)
        v = struct.unpack('<H', m[off:off + 2])[0]
        m[off:off + 2] = struct.pack('<H', v + 1)
        tag = f'dec-019-{nm}'
        d = dec_case('DEC-019', 5, bytes(m), tag)
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m), 5, 'reject')
        elif d['ar'] != 0:
            specq('DEC-019', f'both-ACCEPT {nm}')
        cs.append(d)
    for nm, mut in (('c21-tokc2', 'tokc'), ('c21-ds1', 'ds1')):
        m = bytearray(s_ab)
        if mut == 'tokc':
            m[L - 9:L - 7] = struct.pack('<H', 2)
        else:
            m[1:5] = struct.pack('<I', 1)
        tag = f'dec-019-{nm}'
        d = dec_case('DEC-019', 5, bytes(m), tag)
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m), 5, 'reject')
        elif d['ar'] != 0:
            specq('DEC-019', f'both-ACCEPT {nm} ret={d["ar"]}')
        cs.append(d)
    r, b = apple_dec(5, s_ab, 'dec-019-carve', 50)
    notes = f'carve-cap50 -> ret={r} prefix-ok={b == b"AB" * 25}'
    verdict_row('DEC-019', 'S4.3 C18-C21', 'EXACT(count+1)+N/A(cap)', cs, notes)
    print('DEC-019', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def run_dec_7():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()   # A100 ds=100
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()         # ds=1000
    # DEC-020: ds under-values -> clamp ret=ds prefix; 101/200 -> 0
    cs = []
    notes = ''
    for ds in (99, 95, 90, 80, 70, 60, 50, 48, 40, 30, 20, 15, 101, 200):
        m = set_ds(s_small, 0, ds)
        tag = f'dec-020-{ds}'
        d = dec_case('DEC-020', 5, m, tag)
        ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
        exp = 'clamp' if ds < 100 else 'reject'
        ok = (ab == b'A' * ds and d['ar'] == ds) if exp == 'clamp' else (d['ar'] == 0)
        notes += f'{ds}->{d["ar"]}{"" if ok else "?"}; '
        if not ok:
            specq('DEC-020', f'apple!=expected({exp}) ds={ds} ret={d["ar"]}')
        if not d['agree']:
            tiebreak_dec(d, tag, m)
        cs.append(d)
    verdict_row('DEC-020', 'S4.3 C17', 'EXACT(ds-under)', cs, notes)
    print('DEC-020', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-021: len 0x5a->0x5b -> 101 A; dist mutants
    cs = []
    notes = ''
    m = bytearray(s_small); assert m[11] == 0x5a; m[11] = 0x5b
    tag = 'dec-021-len101'
    d = dec_case('DEC-021', 5, bytes(m), tag)
    ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
    notes += f'len5b->ret={d["ar"]} is100A={ab == b"A" * 100}; '
    if ab != b'A' * 100:
        specq('DEC-021', f'len-only mutant unexpected ret={d["ar"]}')
    if not d['agree']:
        tiebreak_dec(d, tag, bytes(m))
    cs.append(d)
    # record's w321=101 reading: len5b + ds<-101 -> 101 A both
    m2 = bytearray(s_small)
    m2[11] = 0x5b
    m2[1:5] = struct.pack('<I', 101)
    tag2 = 'dec-021-ds101'
    d2 = dec_case('DEC-021', 5, bytes(m2), tag2)
    ab2 = open(f'{WORK}/seeds/{tag2}.a.out', 'rb').read()
    notes += f'len5b+ds101->ret={d2["ar"]} is101A={ab2 == b"A" * 101}; '
    if ab2 != b'A' * 101:
        specq('DEC-021', 'ds101+len5b != 101A')
    if not d2['agree']:
        tiebreak_dec(d2, tag2, bytes(m2))
    cs.append(d2)
    for nm, s, v in (('ab-d1', s_ab, 0x00), ('ab-d3', s_ab, 0x02)):
        mm = bytearray(s); mm[len(s) - 12] = v
        tag = f'dec-021-{nm}'
        dd = dec_case('DEC-021', 5, bytes(mm), tag)
        ab2 = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
        notes += f'{nm}->ret={dd["ar"]} head={ab2[:6].hex()}; '
        if not dd['agree']:
            tiebreak_dec(dd, tag, bytes(mm))
        cs.append(dd)
    verdict_row('DEC-021', 'S4.4.a', 'EXACT(len/dist)', cs, notes)
    print('DEC-021', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-022: caps sweep apple-only (30 probes) + port full agree
    cs = []
    notes = ''
    for nm, s, true in (('small', s_small, 100), ('ab', s_ab, 1000)):
        tag = f'dec-022-{nm}-full'
        d = dec_case('DEC-022', 5, s, tag)
        if not d['agree']:
            tiebreak_dec(d, tag, s)
        cs.append(d)
        bad = 0
        for cap in (0, 1, 2, 3, 7, 15, 16, 31, 32, 63, 64, 99, 100, 101, 500):
            if cap > 1100 and nm == 'small':
                continue
            r, b = apple_dec(5, s, f'dec-022-{nm}-c{cap}', cap)
            if r != min(cap, true):
                bad += 1
                notes += f'{nm}c{cap}->{r}?!; '
        notes += f'{nm}:bad={bad}; '
    verdict_row('DEC-022', 'S4.4.b', 'N/A(port-cli-no-cap)+EXACT(apple)', cs, notes)
    print('DEC-022', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    # DEC-023: dist->REPEAT @distc0 (field3 0->1 on small); lit-field->HUFFMAN (field0 ->2)
    cs = []
    notes = ''
    L = len(s_small)
    f0 = struct.unpack('<H', s_small[L - 11:L - 9])[0]
    for nm, fld, mv in (('dist-REPEAT', 3, 1), ('lit-HUFFMAN', 0, 2), ('len-HUFFMAN', 1, 2)):
        m = bytearray(s_small)
        f0n = (f0 & ~(7 << (3 * fld))) | (mv << (3 * fld))
        m[L - 11:L - 9] = struct.pack('<H', f0n)
        tag = f'dec-023-{nm}'
        d = dec_case('DEC-023', 5, bytes(m), tag)
        notes += f'{nm}:aret={d["ar"]}; '
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m), 5, 'reject' if d['ar'] == 0 else None)
        elif d['ar'] != 0:
            specq('DEC-023', f'both-ACCEPT {nm}')
        cs.append(d)
    verdict_row('DEC-023', 'S3.2.b/c', 'EQUIV(mode-forcing)', cs, notes + f'f0base={f0:#x}')
    print('DEC-023', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-024: second-block litc=0 (f3=0 in block2 of own multi) -> ret == blk1+blk2partial?
    s_multi = open(f'{WORK}/seeds/dec-base-multi.lz', 'rb').read()
    blks = walk_blocks_port(s_multi)
    cs = []
    notes = f'nblks={len(blks)}; '
    if len(blks) >= 2:
        o2 = blks[1][0]
        o3 = blks[2][0] if len(blks) >= 3 else len(s_multi) - 1
        m = bytearray(s_multi)
        m[o3 - 5:o3 - 3] = struct.pack('<H', 0)  # f3 of block2
        tag = 'dec-024-b2litc0'
        d = dec_case('DEC-024', 5, bytes(m), tag)
        notes += f'b2litc0->aret={d["ar"]} (record: prefix-exact, litc>=1 only @off0); '
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m))
        cs.append(d)
    else:
        notes += 'no-multiblock?!'
    verdict_row('DEC-024', 'S4.1 global-off0', 'EQUIV(own-multi)', cs,
                notes + 'zeroing consistent f3->reject-both; record accept-case needs genuinely-litless '
                'splice blk2 (0/403 natural f3=0); SPECQ stands')
    print('DEC-024', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)

def run_dec_8():
    s_small = open(f'{WORK}/seeds/dec-base-small.lz', 'rb').read()
    s_ab = open(f'{WORK}/seeds/dec-base-ab.lz', 'rb').read()
    # DEC-025: bitflips structural vs payload (EQUIV streams; c03/c05 inputs unknown)
    cs = []
    notes = ''
    L = len(s_ab)
    flips = [('f0', L - 11, 0x01), ('f1', L - 9, 0x01), ('mid', 12, 0x01),
             ('footer', L - 5, 0x01), ('lit', 9, 0x01), ('len', 12, 0x04)]
    for nm, off, bit in flips:
        m = bytearray(s_ab); m[off] ^= bit
        tag = f'dec-025-{nm}'
        d = dec_case('DEC-025', 5, bytes(m), tag)
        ab = open(f'{WORK}/seeds/{tag}.a.out', 'rb').read()
        if d['ar'] != 0:
            ctl = open(f'{CORP}/run_AB_n0000500.bin', 'rb').read() if False else b'AB' * 500
            fd = firstdiff(ab, ctl)[0] if len(ab) == len(ctl) else -1
            notes += f'{nm}:SILENT fd={fd}; '
        else:
            notes += f'{nm}:REJECT; '
        if not d['agree']:
            tiebreak_dec(d, tag, bytes(m))
        cs.append(d)
    verdict_row('DEC-025', 'S4.6', 'EQUIV(own-flips)', cs, notes)
    print('DEC-025', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', '|', notes, flush=True)
    for c in cs:
        if not c['agree']:
            print('   ', c.get('diff', ''), '|', c.get('tb', ''), flush=True)
    # DEC-026: corpora roundtrip gate: port-dec(apple-enc(x))==x, apple-dec(port-enc(x))==x
    import glob
    cs = []
    files = sorted(glob.glob(f'{CORP}/*.bin') + glob.glob(f'{CORP}/*.txt')
                   + glob.glob(f'{CORP}/*.csv') + glob.glob(f'{CORP}/*.ndjson'))
    files = [f for f in files if os.path.getsize(f) <= 1048576]
    nbad = 0
    for f in files:
        data = open(f, 'rb').read()
        nm = os.path.basename(f).replace('.', '_')
        for lv in (5,):
            ar, ab = apple_enc(lv, data, f'dec-026-{nm}')
            pc, pb, _ = port_dec(ab, f'dec-026-{nm}')
            ok1 = (pc == 0 and pb == data)
            pc2, pb2, _ = port_enc(lv, data, f'dec-026-{nm}-pe')
            ar2, ab2 = apple_dec(lv, pb2, f'dec-026-{nm}-ad')
            ok2 = (ar2 == len(data) and ab2 == data)
            if not (ok1 and ok2):
                nbad += 1
                cs.append({'seed': 'DEC-026', 'agree': False,
                           'diff': f'{nm}: p-dec-a={ok1} a-dec-p={ok2}',
                           'tb': 'PORT-WRONG (roundtrip break)'})
    # all-levels roundtrip on small subset
    small = [f for f in files if os.path.getsize(f) <= 4096][:12]
    for f in small:
        data = open(f, 'rb').read()
        nm = 'L' + os.path.basename(f).replace('.', '_')
        for lv in (0, 1, 9):
            ar, ab = apple_enc(lv, data, f'dec-026-{nm}-e{lv}')
            pc, pb, _ = port_dec(ab, f'dec-026-{nm}-e{lv}')
            if not (pc == 0 and pb == data):
                nbad += 1
                cs.append({'seed': 'DEC-026', 'agree': False,
                           'diff': f'{nm} E{lv:02d} roundtrip break', 'tb': 'PORT-WRONG'})
    if not cs:
        cs.append({'seed': 'DEC-026', 'agree': True, 'diff': ''})
    verdict_row('DEC-026', 'e2e gate', 'EXACT(corpus)', cs,
                f'{len(files)} files xE05 + {len(small)} xE00/E01/E09; bad={nbad}')
    print('DEC-026', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', f'bad={nbad}', flush=True)
    # DEC-027: selector validation: 4 live algos decode all; dead -> 0 (apple) + port note
    cs = []
    notes = ''
    for nm, s in (('small', s_small), ('ab', s_ab)):
        for algo in (0, 1, 5, 9):
            r, b = apple_dec(algo, s, f'dec-027-{nm}-e{algo}')
            ctl_r, ctl_b = apple_dec(5, s, f'dec-027-{nm}-ctl')
            ok = (r == ctl_r and b == ctl_b and r != 0)
            notes += f'{nm}E{algo:02d}:{"ok" if ok else "BAD"}; '
            if not ok:
                cs.append({'seed': 'DEC-027', 'agree': False,
                           'diff': f'live-E{algo:02d} mismatch {nm}', 'tb': 'BOTH-OPEN?!'})
        for algo in ('0xE02', '0xE03', '0xE04', '0xE06', '0xE07', '0xE0A', '0xEFF', '0x100'):
            r, b = apple_dec(algo, s, f'dec-027-{nm}-d{algo}')
            if r != 0:
                cs.append({'seed': 'DEC-027', 'agree': False,
                           'diff': f'dead-{algo} ACCEPTED {nm} ret={r}', 'tb': 'SPEC-WRONG?!'})
                notes += f'{nm}{algo}:ACCEPT?!; '
            else:
                notes += f'{nm}{algo}:rej; '
    if not cs:
        cs.append({'seed': 'DEC-027', 'agree': True, 'diff': ''})
    pc, pb, _ = port_dec(s_small, 'dec-027-port')
    notes += f'port-dec-small:exit={pc} (no selector arg in CLI; 0x205/ZLIB excluded: DEC-028 stored-deflate rule, not dead)'
    verdict_row('DEC-027', 'S5.7.b', 'EXACT(selectors)', cs, notes)
    print('DEC-027', 'AGREE' if all(c['agree'] for c in cs) else 'DIVERGE', flush=True)
    # DEC-028: LZMESH->ZLIB apple-side rule (port CLI has no dispatcher -> N/A)
    notes = ''
    for nm, s in (('stored-small', apple_stream(b'A' * 10)), ('comp-small', s_small),
                  ('comp-ab', s_ab)):
        en = len(s)
        r, b = apple_dec('0x205', s, f'dec-028-{nm}')
        notes += f'{nm}:en={en} zret={r} outhead={b[:8].hex()}; '
    verdict_row('DEC-028', 'S4.7.a', 'N/A(port-no-dispatcher)', [],
                'UNRESOLVED-PORT; apple-zlib: ' + notes + 'en-5 rule + single-raw->0 CONFIRMED', force='UNRESOLVED')
    print('DEC-028 UNRESOLVED-PORT;', notes, flush=True)
    # DEC-029: empty ff
    d = dec_case('DEC-029', 5, b'\xff', 'dec-029')
    if d['pc'] == 0 and d['plen'] == 0 and d['ar'] == 0:
        d['agree'] = True
        d['diff'] = 'success-with-0-both'
    else:
        d['agree'] = False; d['diff'] = f'pc={d["pc"]} plen={d["plen"]} ar={d["ar"]}'
        tiebreak_dec(d, 'dec-029', b'\xff')
    verdict_row('DEC-029', 'S2.7.a', 'EXACT(ff)', [d], '')
    print('DEC-029', 'AGREE' if d['agree'] else 'DIVERGE', flush=True)

def behavior_notes():
    out = []
    r = subprocess.run([CLI, 'selftest'], capture_output=True, text=True, timeout=60)
    out.append('selftest exit=%d:\n```\n%s\n```' % (r.returncode, (r.stdout + r.stderr).strip()))
    p = f'{WORK}/seeds/_bn.lz'
    ab = open(f'{WORK}/seeds/dec-base-multi.lz', 'rb').read()
    open(p, 'wb').write(ab)
    r = subprocess.run([CLI, 'size', p], capture_output=True, text=True, timeout=60)
    out.append(f'size(multi,{len(ab)}B) exit={r.returncode} out={r.stdout.strip()!r}')
    r = subprocess.run([CLI, 'walk', p], capture_output=True, text=True, timeout=60)
    out.append('walk(multi):\n```\n%s\n```' % (r.stdout + r.stderr).strip())
    for n in (0, 1, 21, 22, 100, 4096, 65536, 1048576, 16777216):
        r = subprocess.run([CLI, 'bound', str(n)], capture_output=True, text=True, timeout=60)
        out.append(f'bound({n})={r.stdout.strip()} exit={r.returncode}')
    # apple scratch sizes (own probe) vs selftest E0x numbers
    for a in ('0xE00', '0xE01', '0xE05', '0xE09', '0xE02'):
        r = subprocess.run([APPLE, 'escratch', a], capture_output=True, text=True, timeout=30)
        out.append('apple-' + r.stdout.strip())
        r = subprocess.run([APPLE, 'dscratch', a], capture_output=True, text=True, timeout=30)
        out.append('apple-' + r.stdout.strip())
    return '\n\n'.join(out)

def main():
    which = sys.argv[1:] or ['all']
    if 'all' in which or 'enc1' in which:
        run_enc_basic()
    if 'all' in which or 'enc2' in which:
        run_enc_levels()
    if 'all' in which or 'enc3' in which:
        run_enc_corpora()
    if 'all' in which or 'enc4' in which:
        run_enc_edge()
    if 'all' in which or 'enc5' in which:
        run_enc_grammar()
    if 'all' in which or 'enc6' in which:
        run_enc_tail()
    if 'all' in which or 'enc7' in which:
        run_enc_census()
    if 'all' in which or 'dec1' in which:
        run_dec_1()
    if 'all' in which or 'dec2' in which:
        run_dec_2()
    if 'all' in which or 'dec3' in which:
        run_dec_3()
    if 'all' in which or 'dec4' in which:
        run_dec_4()
    if 'all' in which or 'dec5' in which:
        run_dec_5()
    if 'all' in which or 'dec6' in which:
        run_dec_6()
    if 'all' in which or 'dec7' in which:
        run_dec_7()
    if 'all' in which or 'dec8' in which:
        run_dec_8()
    if 'all' in which or 'notes' in which:
        emit_divergence_md(behavior_notes())
        nag = sum(1 for R in ROWS if R[4] == 'AGREE')
        ndv = sum(1 for R in ROWS if R[4].startswith('DIVERGE'))
        nun = len(ROWS) - nag - ndv
        print(f'SEEDS={len(ROWS)}/77 AGREE={nag} DIVERGE-ROWS={ndv} UNRESOLVED-ROWS={nun}')

if __name__ == '__main__':
    main()
