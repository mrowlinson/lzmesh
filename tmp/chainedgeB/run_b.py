#!/usr/bin/env python3
"""Runner B: HUFFMAN-mode back-to-back-match chains, 12 cells vs naive."""
import sys, os, subprocess, hashlib, struct, json
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB')
from craft_raw import dist_symbol, naive_replay
from huff_craft import build_block_huff_tokens, parse_bitstream, decode_huffman_substream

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
    in_p = os.path.join(WORK, f'b_{tag}.bin')
    out_p = os.path.join(WORK, f'b_{tag}.out')
    open(in_p, 'wb').write(stream_bytes)
    try:
        os.remove(out_p)
    except FileNotFoundError:
        pass
    r = subprocess.run([DECODE, in_p, out_p, str(capacity)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"decode fail: {r.stderr}")
    ret = None
    for tok in r.stdout.strip().split():
        if tok.startswith('ret='):
            ret = int(tok.split('=')[1])
    assert ret is not None
    if ret == 0:
        out_len = 0
        sha = sha_of(out_p) if os.path.exists(out_p) else 'nofile'
    else:
        out_len = os.path.getsize(out_p)
        sha = sha_of(out_p)
    return ret, out_len, sha, r.stdout.strip()

def tok_info(tb):
    """Decode token byte to (lit_run, match_len_base, new_dist, rep, len_short, is_escape). For escape cases, match_len needs extra; return base info."""
    lit = (tb>>6)&3
    nd = (tb>>5)&1
    if nd:
        ls = tb & 0x1F
        lim = 31
        rep = None
    else:
        rep = (tb>>3)&3
        ls = tb & 7
        lim = 7
    is_lit_esc = (lit == 3)
    is_len_esc = (ls == lim)
    return lit, nd, rep, ls, lim, is_lit_esc, is_len_esc

# Define B cells: each with tok_list (12 or 41), dist_list, len_bytes, lit, decoded_size, note
# Helper to compute decoded_size from token dicts + dists
def build_cell_spec(tok_list, dist_list, len_extra_map):
    """tok_list: list of token bytes. dist_list: list of distances for new tokens in order.
    len_extra_map: dict token_byte -> (match_len, extra_bytes) for escape tokens; for non-escape, match_len = len_short+2.
    Returns (spec_tokens, len_bytes, dist_symbols, decoded_size).
    Back-to-back: all lit_run 0, so lit_count=1.
    """
    spec_tokens = []
    len_bytes = b''
    dist_idx = 0
    for tb in tok_list:
        lit, nd, rep, ls, lim, lit_esc, len_esc = tok_info(tb)
        assert lit == 0 and not lit_esc, f"back-to-back requires lit0, got {tb:02x}"
        if len_esc:
            assert tb in len_extra_map, f"escape {tb:02x} needs map"
            match_len, extra = len_extra_map[tb]
            len_bytes += extra
        else:
            match_len = ls + 2
        if nd:
            d = dist_list[dist_idx]
            dist_idx += 1
            spec_tokens.append({'lit_run': 0, 'match_len': match_len, 'new_dist': True, 'rep_index': 0, 'dist_tmp': d})
        else:
            spec_tokens.append({'lit_run': 0, 'match_len': match_len, 'new_dist': False, 'rep_index': rep})
    assert dist_idx == len(dist_list), f"dist consumed {dist_idx}!={len(dist_list)}"
    decoded_size = 1 + sum(t['match_len'] for t in spec_tokens)
    dist_symbols = b''.join(dist_symbol(d) for d in dist_list)
    # strip dist_tmp for naive spec (naive uses dist_list separately)
    naive_toks = [{'lit_run': t['lit_run'], 'match_len': t['match_len'], 'new_dist': t['new_dist'], 'rep_index': t.get('rep_index', 0)} for t in spec_tokens]
    return naive_toks, len_bytes, dist_symbols, decoded_size, dist_list

CELLS = []
# B1: rep 02/03
CELLS.append(('B1', [0x02 if i%2==0 else 0x03 for i in range(12)], [], {}, 'rep02/03 m4/5 g0'))
# B2: rep 00/02 (m2/4)
CELLS.append(('B2', [0x00 if i%2==0 else 0x02 for i in range(12)], [], {}, 'rep00/02 m2/4 g0'))
# B3: rep 04/05 (m6/7)
CELLS.append(('B3', [0x04 if i%2==0 else 0x05 for i in range(12)], [], {}, 'rep04/05 m6/7 g0'))
# B4: rep 06 (m8) / 07 escape m10 (extra01)
CELLS.append(('B4', [0x06 if i%2==0 else 0x07 for i in range(12)], [], {0x07: (10, bytes([0x01]))}, 'rep06/m8 +07esc m10 len6B'))
# B5: rep 0A/0B (rep1 m4/5 g1)
CELLS.append(('B5', [0x0A if i%2==0 else 0x0B for i in range(12)], [], {}, 'rep1 0A/0B m4/5 g1'))
# B6: new 22/23 (m4/5) dist12x1
CELLS.append(('B6', [0x22 if i%2==0 else 0x23 for i in range(12)], [1]*12, {}, 'new22/23 m4/5 dist12x1 g4'))
# B7: new 24/25 (m6/7) dist varied 1..8,1..4
CELLS.append(('B7', [0x24 if i%2==0 else 0x25 for i in range(12)], [1,2,3,4,5,6,7,8,1,2,3,4], {}, 'new24/25 m6/7 dist1-8'))
# B8: new 26/27 (m8/9) dist first4x1 rest8
CELLS.append(('B8', [0x26 if i%2==0 else 0x27 for i in range(12)], [1,1,1,1,8,8,8,8,8,8,8,8], {}, 'new26/27 m8/9 dist1 then8'))
# B9: mixed 02(rep m4) +22(new m4) dist6x1
CELLS.append(('B9', [0x02 if i%2==0 else 0x22 for i in range(12)], [1]*6, {}, 'mix02+22 m4 g0+g4 dist6'))
# B10: mixed 00(rep m2)+25(new m7) dist6x1
CELLS.append(('B10', [0x00 if i%2==0 else 0x25 for i in range(12)], [1]*6, {}, 'mix00 m2 +25 m7 dist6'))
# B11: new 20(m2)+3F(esc m40 extra07) dist12x1, groups4+7
CELLS.append(('B11', [0x20 if i%2==0 else 0x3F for i in range(12)], [1]*12, {0x3F: (40, bytes([0x07]))}, 'new20 m2 +3Fesc m40 len6B dist12'))
# B12: 41tok rep02/03 multi-batch (40+1)
CELLS.append(('B12', [0x02 if i%2==0 else 0x03 for i in range(41)], [], {}, '41tok rep02/03 batch40+1'))

def main():
    log_path = os.path.join(WORK, 'log_B.txt')
    results = []
    with open(log_path, 'w') as log:
        log.write("# chainedgeB B: HUFFMAN back-to-back chains — 12 cells\n")
        for cid, tok_list, dist_list, extra_map, note in CELLS:
            naive_toks, len_bytes, dist_symbols, dec_size, dists = build_cell_spec(tok_list, dist_list, extra_map)
            lit_count = 1
            lit_payload = bytes([0x41])
            # build block
            try:
                block, meta = build_block_huff_tokens(tok_list, lit_count, 1, lit_payload, len_bytes, dist_symbols, 0, dec_size)
            except Exception as e:
                line = f"{cid} BUILD-FAIL {e} note={note}"
                print(line, flush=True)
                log.write(line+"\n")
                results.append({'id': cid, 'verdict': 'BUILD-FAIL', 'note': note})
                continue
            stream = block + bytes([0xFF])
            # naive Huffman round-trip: parse bitstream from block, decode tokens
            # extract bitstream region: block[bitstream_offset : footer_offset]
            bo = meta['bitstream_offset']
            fo = meta['footer_offset']
            region = block[bo:fo]
            try:
                readers, pinfo = parse_bitstream(region)
                dec_toks = decode_huffman_substream(readers, len(tok_list))
                huff_ok = (dec_toks == tok_list)
            except Exception as e:
                huff_ok = False
                dec_toks = []
                pinfo = {'err': str(e)}
            # naive replay
            try:
                spec = {'lit_list': [0x41]*lit_count, 'tokens': naive_toks, 'len_bytes': len_bytes, 'dist_list': dists, 'decoded_size': dec_size}
                naive_out, nlog = naive_replay([spec])
                naive_ok = True
                naive_sha = hashlib.sha256(naive_out).hexdigest()
                naive_err = ''
            except Exception as e:
                naive_ok = False
                naive_sha = 'n/a'
                naive_err = str(e)
            ret, out_len, apple_sha, raw = run_apple(stream, dec_size, cid)
            # verdict: expect ACCEPT + match naive + huff round-trip
            if ret == dec_size and naive_ok and apple_sha == naive_sha and huff_ok:
                verdict = 'PASS-MATCH'
            elif ret == 0:
                verdict = f'FAIL-REJECT naive_ok={naive_ok} huff_ok={huff_ok} naive_err={naive_err}'
            elif not huff_ok:
                verdict = f'FAIL-HUFF-ROUNDTRIP dec={dec_toks[:4] if dec_toks else []}'
            elif not naive_ok:
                verdict = f'FAIL-NAIVE {naive_err}'
            elif apple_sha != naive_sha:
                verdict = f'FAIL-MISMATCH naive={naive_sha[:8]} apple={apple_sha[:8]}'
            else:
                verdict = f'FAIL-RET ret={ret} exp={dec_size}'
            line = f"{cid} verdict={verdict} ret={ret} bytes={out_len} sha={apple_sha[:16]} naive_sha={naive_sha[:16] if naive_ok else 'n/a'} huff_ok={huff_ok} dec={dec_size} note={note}"
            print(line, flush=True)
            log.write(line+"\n")
            log.write(f"  meta={meta} pinfo={pinfo} raw={raw} naive_err={naive_err}\n")
            log.write(f"  stream_len={len(stream)} stream_sha={hashlib.sha256(stream).hexdigest()[:16]} tok0={tok_list[0]:02x} tok1={tok_list[1]:02x} ntok={len(tok_list)} dist_n={len(dists)} len_n={len(len_bytes)}\n")
            results.append({'id': cid, 'verdict': verdict, 'ret': ret, 'bytes': out_len, 'sha': apple_sha, 'naive_sha': naive_sha, 'huff_ok': huff_ok, 'dec_size': dec_size, 'note': note})
    open(os.path.join(WORK, 'results_B.json'), 'w').write(json.dumps(results, indent=2))
    print(f"wrote {log_path} + results_B.json")

if __name__ == '__main__':
    main()
