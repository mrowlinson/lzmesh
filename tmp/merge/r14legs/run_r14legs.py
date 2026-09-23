#!/usr/bin/env python3
"""M39 R14-legs runner (B3 gap close): IDENT-13 + WATCH-2 + GOLDEN-7 + ENC-18.

DUT: merged port_cli (tmp/portrepo/port_cli, M39 merged enc sha256 0a4122e0...).
Reference binaries/bytes (read-only):
  - oracle goldens: tmp/queryprobe q10 (d06,f1-f4) + q11 (h6) + q15 (e5,h1,r43,d8,d9,t5a,t5b)
  - M38 pre-merge CLI: tmp/merge/m39work/port_cli_pre (ENC-18 cross-binary leg)
Writes (this dir only): results.json + r14legs.log. Stdout mirrors the log.
Exit 0 iff IDENT-13/13 + WATCH-2/2 + GOLDEN-7/7 + ENC-18/18 all green.
"""
import hashlib
import json
import os
import subprocess
import sys

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom'
QP = ROOT + '/tmp/queryprobe'
CLI_MERGED = ROOT + '/tmp/portrepo/port_cli'
CLI_PRE = ROOT + '/tmp/merge/m39work/port_cli_pre'
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = []

def emit(s=''):
    LOG.append(s)
    print(s, flush=True)

def sha256(b):
    return hashlib.sha256(b).hexdigest()

def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for ch in iter(lambda: f.read(65536), b''):
            h.update(ch)
    return h.hexdigest()

def load_json(rel):
    with open(os.path.join(QP, rel)) as f:
        return json.load(f)

# --- input recipes (verified in-wall vs run_q11.py / run_q15.py / Q10-REQUEST) ---
MASK = 0xFFFFFFFF

def xs32(state):
    x = state & MASK
    while True:
        x ^= ((x << 13) & MASK); x &= MASK
        x ^= (x >> 17)
        x ^= ((x << 5) & MASK); x &= MASK
        yield x

def shuf(a, seed):
    a = list(a)
    g = xs32(seed)
    for i in range(len(a) - 1, 0, -1):
        j = next(g) % (i + 1)
        a[i], a[j] = a[j], a[i]
    return bytes(a)

def deal10(C):
    runs = sorted(C)
    piles = [runs[t] for t in range(len(runs))]
    P = [[piles[t] for t in range(len(piles)) if t % 10 == p] for p in range(10)]
    out = []
    for p in P:
        out += p
    return bytes(out)

C = bytes(list(range(1, 8)) * 10 + list(range(1, 0x2D)) * 10)
assert (len(C), len(set(C))) == (510, 44)
BLOCK51 = bytes([b for s in range(1, 8) for b in (s, s)] + list(range(8, 0x2D)))
assert (len(BLOCK51), len(set(BLOCK51))) == (51, 44)

RECIPE = {
    'e5': C,
    'h1': shuf(C, 7),
    'r43': C[:43],
    'd8': bytes(list(range(1, 9)) * 63),
    'd9': bytes(list(range(1, 10)) * 56),
    't5a': BLOCK51,
    't5b': bytes(list(range(1, 52)) * 10),
    'd06': b'\x41' * 22,
    'f1': b'AB' * 256,
    'f2': b'ABCD' * 128,
    'f3': bytes(list(range(0, 16)) * 32),
    'f4': b'A' * 256 + b'B' * 256,
    'h6': deal10(C),
}
EXPECT_NU = {'e5': (510, 44), 'h1': (510, 44), 'r43': (43, 7), 'd8': (504, 8),
             'd9': (504, 9), 't5a': (51, 44), 't5b': (510, 51), 'd06': (22, 1),
             'f1': (512, 2), 'f2': (512, 4), 'f3': (512, 16), 'f4': (512, 2),
             'h6': (510, 44)}

def run_cli(cli, lv, data, timeout=60):
    p = subprocess.run([cli, 'enc', lv], input=data,
                       capture_output=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr

def main():
    results = {'legs': {}, 'cells': {}}
    all_green = True

    # ---- preconditions: DUT identity (B0 re-confirm, read-only) ----
    enc = ROOT + '/tmp/portrepo/src/lzmesh_enc.c'
    enc_sha = sha_file(enc)
    enc_size = os.path.getsize(enc)
    results['dut'] = {'enc_sha256': enc_sha, 'enc_bytes': enc_size,
                      'cli_merged_sha256': sha_file(CLI_MERGED),
                      'cli_pre_sha256': sha_file(CLI_PRE)}
    emit('DUT enc sha256=%s bytes=%d' % (enc_sha, enc_size))
    emit('DUT expect  sha256=0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59 bytes=262577')
    ok = (enc_sha == '0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59'
          and enc_size == 262577)
    emit('B0 re-confirm: %s' % ('GREEN' if ok else 'RED'))
    if not ok:
        all_green = False
    emit('cli_merged sha256=%s' % results['dut']['cli_merged_sha256'])
    emit('cli_pre    sha256=%s' % results['dut']['cli_pre_sha256'])
    emit('')

    # ---- load oracle goldens (read-only) + verify input recipes ----
    gold = {}  # name -> (in_bytes, oracle_out_bytes, oracle_sha_or_computed, sha_source)
    q15 = {}
    for leg in 'pqrst':
        q15.update(load_json('q15/res_q15_%s.json' % leg))
    for name in ['e5', 'h1', 'r43', 'd8', 'd9', 't5a', 't5b']:
        rec = q15[name]
        in_b = bytes.fromhex(rec['in_hex'])
        out_b = bytes.fromhex(rec['hex'])
        assert in_b == RECIPE[name], (name, 'recipe-vs-JSON-input MISMATCH')
        assert (len(in_b), len(set(in_b))) == EXPECT_NU[name], name
        assert len(out_b) == rec['outlen'], name
        assert sha256(out_b) == rec['sha256'], (name, 'JSON sha mismatch')
        gold[name] = (in_b, out_b, rec['sha256'], 'Q15-JSON')
    q10f = {r['name']: r for r in load_json('q10/res_q10f.json')}
    for name in ['f1', 'f2', 'f3', 'f4']:
        rec = q10f[name]
        in_b = RECIPE[name]
        assert (len(in_b), len(set(in_b))) == EXPECT_NU[name], name
        assert sha256(in_b)[:12] == rec['sha_in12'], (name, 'recipe-input sha_in12 MISMATCH')
        out_b = bytes.fromhex(rec['hex'])
        assert len(out_b) == rec['outlen'], name
        gold[name] = (in_b, out_b, sha256(out_b), 'Q10-JSON-hex-derived')
    q10d = {r['name']: r for r in load_json('q10/res_q10d.json')}
    rec = q10d['d06']
    in_b = RECIPE['d06']
    assert sha256(in_b)[:12] == rec['sha_in12'], 'd06 recipe-input sha_in12 MISMATCH'
    out_b = bytes.fromhex(rec['hex'])
    assert len(out_b) == rec['outlen'] == 23, 'd06'
    gold['d06'] = (in_b, out_b, sha256(out_b), 'Q10-JSON-hex-derived')
    q11h = load_json('q11/res_q11_h.json')
    in_b = RECIPE['h6']
    assert (len(in_b), len(set(in_b))) == EXPECT_NU['h6'], 'h6 recipe n/u'
    out_b = bytes.fromhex(q11h['h6']['hex'])
    assert len(out_b) == q11h['h6']['outlen'] == 84, 'h6'
    gold['h6'] = (in_b, out_b, sha256(out_b), 'Q11-JSON-hex-derived')
    emit('goldens loaded: %d vectors; all recipe/JSON integrity asserts passed' % len(gold))
    emit('t5b pinned sha256=%s (ex res_q15_t.json; == corrected md per L106 erratum)' % gold['t5b'][2])
    results['t5b_pinned_sha256'] = gold['t5b'][2]
    emit('')

    # ---- Block-1 IDENT-13 @e01 (merged emit == oracle bytes; 2x determinism) ----
    IDENT13 = ['d06', 'f1', 'f2', 'f3', 'f4', 'r43', 'd8', 'd9', 't5a', 't5b',
               'h6', 'e5', 'h1']
    ident_hits = 0
    emit('== IDENT-13 @e01 (merged vs oracle bytes) ==')
    for name in IDENT13:
        in_b, want, wsha, _src = gold[name]
        rc1, o1, e1 = run_cli(CLI_MERGED, 'e01', in_b)
        rc2, o2, e2 = run_cli(CLI_MERGED, 'e01', in_b)
        ident = (rc1 == 0 and rc2 == 0 and not e1 and not e2 and o1 == o2 == want)
        if ident:
            ident_hits += 1
        else:
            all_green = False
        results['cells']['ident@e01:' + name] = {
            'rc': [rc1, rc2], 'stderr': [len(e1), len(e2)],
            'outlen': [len(o1), len(o2)], 'wantlen': len(want),
            'sha': sha256(o1), 'wantsha': wsha, 'ident': ident}
        emit('%-4s out=%d/%d sha=%s want=%s rc=%d/%d se=%d/%d %s' % (
            name, len(o1), len(want), sha256(o1)[:12], wsha[:12],
            rc1, rc2, len(e1), len(e2), 'IDENT' if ident else 'MISS'))
    results['legs']['IDENT-13'] = {'hits': ident_hits, 'total': 13}
    emit('IDENT-13: %d/13' % ident_hits)
    emit('')

    # ---- Block-2 WATCH-2 (e5/h1 sizes + shas; from IDENT runs, restated) ----
    emit('== WATCH-2 (sizes + shas vs pins) ==')
    WATCH = {'e5': (80, '7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d'),
             'h1': (402, '71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221')}
    watch_hits = 0
    for name, (wlen, wsha) in WATCH.items():
        cell = results['cells']['ident@e01:' + name]
        okw = cell['ident'] and cell['outlen'][0] == wlen and cell['sha'] == wsha
        if okw:
            watch_hits += 1
        else:
            all_green = False
        emit('%-4s out=%d==%d sha=%s %s' % (name, cell['outlen'][0], wlen,
                                            cell['sha'][:12], 'CLOSED' if okw else 'MISS'))
    results['legs']['WATCH-2'] = {'hits': watch_hits, 'total': 2}
    emit('WATCH-2: %d/2' % watch_hits)
    emit('')

    # ---- Block-3 GOLDEN-7 (Q15 seven bytes-match-filed; from IDENT runs) ----
    emit('== GOLDEN-7 (merged bytes match filed goldens) ==')
    GOLDEN7 = ['e5', 'h1', 'r43', 'd8', 'd9', 't5a', 't5b']
    golden_hits = 0
    for name in GOLDEN7:
        cell = results['cells']['ident@e01:' + name]
        src = gold[name][3]
        if cell['ident']:
            golden_hits += 1
        else:
            all_green = False
        emit('%-4s in=%d out=%d sha=%s src=%s %s' % (
            name, len(gold[name][0]), cell['outlen'][0], cell['sha'][:16], src,
            'MATCH' if cell['ident'] else 'MISS'))
    results['legs']['GOLDEN-7'] = {'hits': golden_hits, 'total': 7}
    emit('GOLDEN-7: %d/7 (6/7 md-sha + t5b JSON-sha %s)' % (golden_hits, results['t5b_pinned_sha256'][:16]))
    emit('')

    # ---- Block-4 ENC-18 (6 inputs x e01/e05/e09; merged == M38-CLI; rc0+silent) ----
    emit('== ENC-18 (merged vs M38-CLI, 6 inputs x e01/e05/e09) ==')
    ENC6 = ['d06', 'f1', 'f2', 'f3', 'f4', 'h6']
    SELS = ['e01', 'e05', 'e09']
    enc_hits = 0
    for name in ENC6:
        in_b = gold[name][0]
        for lv in SELS:
            rc1, o1, e1 = run_cli(CLI_MERGED, lv, in_b)
            rc2, o2, e2 = run_cli(CLI_MERGED, lv, in_b)
            rcp, op, ep = run_cli(CLI_PRE, lv, in_b)
            ident = (rc1 == 0 and rc2 == 0 and rcp == 0 and not e1 and not e2
                     and not ep and o1 == o2 == op)
            key = 'enc:%s@%s' % (name, lv)
            if ident:
                enc_hits += 1
            else:
                all_green = False
            results['cells'][key] = {'rc_merged': [rc1, rc2], 'rc_pre': rcp,
                                     'stderr': [len(e1), len(e2), len(ep)],
                                     'len_merged': len(o1), 'len_pre': len(op),
                                     'sha_merged': sha256(o1), 'sha_pre': sha256(op),
                                     'ident': ident}
            emit('%-4s@%-3s mlen=%d plen=%d msha=%s psha=%s rc=%d/%d/%d se=%d/%d/%d %s' % (
                name, lv, len(o1), len(op), sha256(o1)[:12], sha256(op)[:12],
                rc1, rc2, rcp, len(e1), len(e2), len(ep),
                'IDENT' if ident else 'MISS'))
    results['legs']['ENC-18'] = {'hits': enc_hits, 'total': 18}
    emit('ENC-18: %d/18' % enc_hits)
    emit('')

    # ---- INFO (non-gating): merged-vs-pre on the other 7 vectors x 3 sels ----
    emit('== INFO (non-gating): merged-vs-pre on other vectors ==')
    for name in ['r43', 'd8', 'd9', 't5a', 't5b', 'e5', 'h1']:
        in_b = gold[name][0]
        for lv in SELS:
            rc1, o1, e1 = run_cli(CLI_MERGED, lv, in_b)
            rcp, op, ep = run_cli(CLI_PRE, lv, in_b)
            same = (rc1 == 0 and rcp == 0 and o1 == op)
            results['cells']['info:%s@%s' % (name, lv)] = {
                'rc': [rc1, rcp], 'len': [len(o1), len(op)],
                'sha_merged': sha256(o1), 'sha_pre': sha256(op), 'same': same}
            emit('%-4s@%-3s mlen=%d plen=%d %s' % (name, lv, len(o1), len(op),
                                                  'same' if same else 'DIFF'))
    emit('')

    results['verdict'] = 'GREEN' if all_green else 'RED'
    emit('VERDICT: %s (IDENT %d/13, WATCH %d/2, GOLDEN %d/7, ENC %d/18)' % (
        results['verdict'], ident_hits, watch_hits, golden_hits, enc_hits))
    with open(os.path.join(HERE, 'results.json'), 'w') as f:
        json.dump(results, f, indent=1, sort_keys=True)
    with open(os.path.join(HERE, 'r14legs.log'), 'w') as f:
        f.write('\n'.join(LOG) + '\n')
    emit('wrote results.json + r14legs.log')
    return 0 if all_green else 1

if __name__ == '__main__':
    sys.exit(main())
