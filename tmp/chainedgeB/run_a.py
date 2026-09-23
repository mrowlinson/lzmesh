#!/usr/bin/env python3
"""Runner A: mid-chain C13, 8 cells. Craft RAW blocks, naive H-after, Apple decode."""
import sys, os, subprocess, hashlib, struct, json
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB')
from craft_raw import make_token, build_block, dist_symbol, naive_replay

WORK = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB'
DECODE = os.path.join(WORK, 'decode')

def sha_of(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(65536)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def run_apple(stream_bytes, capacity, tag):
    in_p = os.path.join(WORK, f'a_{tag}.bin')
    out_p = os.path.join(WORK, f'a_{tag}.out')
    open(in_p, 'wb').write(stream_bytes)
    # remove old out
    try:
        os.remove(out_p)
    except FileNotFoundError:
        pass
    r = subprocess.run([DECODE, in_p, out_p, str(capacity)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"decode harness failed: {r.stderr}")
    # parse ret=
    ret = None
    for tok in r.stdout.strip().split():
        if tok.startswith('ret='):
            ret = int(tok.split('=')[1])
    assert ret is not None, f"no ret in {r.stdout}"
    if ret == 0:
        # out file empty (harness creates empty)
        out_len = 0
        sha = sha_of(out_p) if os.path.exists(out_p) else 'nofile'
    else:
        out_len = os.path.getsize(out_p)
        sha = sha_of(out_p)
    return ret, out_len, sha, r.stdout.strip()

def craft_cell(prefix_tokens, test_tok, tail_tokens, lit_byte=0x41):
    """prefix/test/tail are lists of token dicts {lit_run, match_len, new_dist, rep_index, dist}.
    dist only if new_dist. Returns (stream, spec_list, decoded_size, lit_count, len_bytes, dist_symbols, tokens_bytes).
    Single block, REPEAT literals.
    """
    all_toks = prefix_tokens + [test_tok] + tail_tokens
    token_bytes = []
    len_bytes = b''
    dist_syms = b''
    dist_list = []
    for t in all_toks:
        tb, ex = make_token(t['lit_run'], t['match_len'], t['new_dist'], t.get('rep_index', 0))
        token_bytes.append(tb)
        len_bytes += ex
        if t['new_dist']:
            d = t['dist']
            dist_syms += dist_symbol(d)
            dist_list.append(d)
    lit_count = 1 + sum(t['lit_run'] for t in all_toks)
    lit_payload = bytes([lit_byte])
    # decoded_size via naive spec first (need lit_list)
    lit_list = [lit_byte] * lit_count
    spec_tokens = [{'lit_run': t['lit_run'], 'match_len': t['match_len'], 'new_dist': t['new_dist'], 'rep_index': t.get('rep_index', 0)} for t in all_toks]
    # compute decoded_size = 1 + sum(lit+match)
    decoded_size = 1 + sum(t['lit_run'] + t['match_len'] for t in all_toks)
    block, meta = build_block(lit_count, 1, lit_payload, token_bytes, len_bytes, dist_syms, decoded_size)
    stream = block + bytes([0xFF])
    spec = {'lit_list': lit_list, 'tokens': spec_tokens, 'len_bytes': len_bytes, 'dist_list': dist_list, 'decoded_size': decoded_size}
    return stream, spec, decoded_size, meta

CELLS = [
    # id, prefix, test, tail, expect_accept, note
    ('A1', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':100,'match_len':2,'new_dist':True,'dist':8},
           [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           True, 'large100 d8 before3 invalid after103 valid mid'),
    ('A2', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':0,'match_len':2,'new_dist':True,'dist':8},
           [{'lit_run':0,'match_len':20,'new_dist':False,'rep_index':0}],
           False, 'lit0 d8 before3 after3 invalid control REJECT'),
    ('A3', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':5,'match_len':2,'new_dist':True,'dist':8},
           [{'lit_run':0,'match_len':20,'new_dist':False,'rep_index':0}],
           True, 'lit5 d8 after8 exact boundary'),
    ('A4', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':2,'match_len':2,'new_dist':True,'dist':8},
           [{'lit_run':0,'match_len':20,'new_dist':False,'rep_index':0}],
           False, 'lit2 d8 after5 still invalid REJECT'),
    ('A5', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':300,'match_len':2,'new_dist':True,'dist':8},
           [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           True, 'large300 5byte escape d8 after valid'),
    ('A6', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':100,'match_len':2,'new_dist':True,'dist':5},
           [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           True, 'large100 d5 before invalid after valid'),
    ('A7', [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           {'lit_run':0,'match_len':2,'new_dist':True,'dist':3},
           [{'lit_run':0,'match_len':20,'new_dist':False,'rep_index':0}],
           True, 'lit0 d3 before3 valid control ACCEPT'),
    ('A8', [{'lit_run':2,'match_len':7,'new_dist':False,'rep_index':0}],
           {'lit_run':100,'match_len':2,'new_dist':True,'dist':8},
           [{'lit_run':0,'match_len':2,'new_dist':False,'rep_index':0}],
           True, 'prefix10 large100 d8 before valid after valid'),
]

def main():
    log_path = os.path.join(WORK, 'log_A.txt')
    results = []
    with open(log_path, 'w') as log:
        log.write("# chainedgeB A: mid-chain C13 — 8 cells\n")
        for cid, pre, test, tail, exp_acc, note in CELLS:
            stream, spec, dec_size, meta = craft_cell(pre, test, tail)
            # naive H-after
            try:
                naive_out, nlog = naive_replay([spec])
                naive_ok = True
                naive_sha = hashlib.sha256(naive_out).hexdigest()
                naive_err = ''
            except Exception as e:
                naive_ok = False
                naive_sha = 'n/a'
                naive_err = str(e)
                naive_out = b''
            ret, out_len, apple_sha, raw = run_apple(stream, dec_size, cid)
            apple_accept = (ret != 0)
            # verdict
            if exp_acc:
                if apple_accept and ret == dec_size and apple_sha == naive_sha:
                    verdict = 'PASS-ACCEPT'
                elif apple_accept and ret == dec_size:
                    verdict = f'UNEXPECTED-SHA naive={naive_sha[:8]} apple={apple_sha[:8]}'
                elif apple_accept:
                    verdict = f'UNEXPECTED-RET ret={ret} exp={dec_size}'
                else:
                    verdict = 'FAIL-REJECT-unexpected'
            else:
                if not apple_accept:
                    verdict = 'PASS-REJECT'
                else:
                    verdict = f'FAIL-ACCEPT-unexpected ret={ret} sha={apple_sha[:8]}'
            line = f"{cid} expect={'ACCEPT' if exp_acc else 'REJECT'} verdict={verdict} ret={ret} bytes={out_len} sha={apple_sha[:16]} naive_ok={naive_ok} naive_sha={naive_sha[:16] if naive_ok else 'n/a'} dec={dec_size} note={note}"
            print(line, flush=True)
            log.write(line + "\n")
            log.write(f"  meta={meta} raw={raw} naive_err={naive_err}\n")
            log.write(f"  stream_len={len(stream)} stream_sha={hashlib.sha256(stream).hexdigest()[:16]}\n")
            results.append({'id': cid, 'expect': exp_acc, 'verdict': verdict, 'ret': ret, 'bytes': out_len, 'sha': apple_sha, 'naive_ok': naive_ok, 'naive_sha': naive_sha, 'dec_size': dec_size, 'note': note})
    # also json
    open(os.path.join(WORK, 'results_A.json'), 'w').write(json.dumps(results, indent=2))
    print(f"wrote {log_path} + results_A.json")

if __name__ == '__main__':
    main()
