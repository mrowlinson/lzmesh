#!/usr/bin/env python3
"""replay.py — full token replay for RAW/REPEAT-mode compressed blocks.
Imports walk.py. For each COMP block with tokens+lengths readable (RAW/REPEAT),
decodes per-token (lit_run, match_len, dist_sel) using shared length cursor.
Distances: symbol bytes decoded; suffix from lanes NOT decoded — distance exact
only when suffix_bits==0 (d<=8); else reported as SYM(sb,low3)+UNRESOLVED.

First-byte rule (S4.1): at global output offset 0, emit literals[0] first.
"""
import struct, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2')
from walk import walk, parse_token, u16, u32

def expand_sub(sub, count):
    """Return full byte string of substream, or None if HUFFMAN/unknown."""
    if sub['mode'] == 'RAW':
        return bytes(sub['bytes'])
    if sub['mode'] == 'REPEAT':
        if count == 0: return b''
        return bytes([sub['bytes'][0]]) * count
    return None

def decode_len(short, escape, lbytes, cur):
    if short != escape: return short, cur
    if cur >= len(lbytes): return None, cur
    extra = lbytes[cur]; cur += 1
    if extra == 255:
        if cur + 4 > len(lbytes): return None, cur
        extra = struct.unpack_from('<I', lbytes, cur)[0]; cur += 4
    return escape + extra, cur

def replay_block(b):
    """Returns (events, info). events = list of dicts per token.
    info has 'ok', 'err', counts consumed, first_byte_applied."""
    info = {'ok': False}
    if b['type'] != 'comp':
        info['err'] = 'not comp'; return [], info
    toks = expand_sub(b['subs']['tok'], b['token_count'])
    lens = expand_sub(b['subs']['len'], b['length_count'])
    lits = expand_sub(b['subs']['lit'], b['literal_count'])
    dists = expand_sub(b['subs']['dist'], b['distance_count'])
    if toks is None or lens is None or lits is None or dists is None:
        info['err'] = 'HUFFMAN substream present'; return [], info
    if len(toks) != b['token_count'] or len(lits) != b['literal_count'] or len(dists) != b['distance_count']:
        info['err'] = 'substream length mismatch'; return [], info
    evs = []
    lcur = 0; lit_off = 0; dist_off = 0
    for i, t in enumerate(toks):
        p = parse_token(t)
        lit_run, lcur = decode_len(p['lit_short'], 3, lens, lcur)
        if lit_run is None:
            info['err'] = f'length cursor overrun at tok{i} lit'; return evs, info
        mc, lcur = decode_len(p['len_short'], p['len_limit'], lens, lcur)
        if mc is None:
            info['err'] = f'length cursor overrun at tok{i} len'; return evs, info
        ev = {'idx': i, 'tok': t, 'lit_short': p['lit_short'], 'new_dist': p['new_dist'],
              'rep_index': p['rep_index'], 'len_short': p['len_short'],
              'lit_run': lit_run, 'match_code': mc, 'match_len': mc + 2,
              'lit_off': lit_off}
        lit_off += lit_run
        if p['new_dist']:
            if dist_off >= len(dists):
                info['err'] = f'distance overrun at tok{i}'; return evs, info
            s = dists[dist_off]; dist_off += 1
            sb = (s >> 3) & 0x1F; low3 = s & 7
            ev['dist_sym'] = s; ev['suffix_bits'] = sb; ev['low3'] = low3
            if sb == 0:
                ev['distance'] = 1 + low3
            else:
                ev['distance'] = None  # needs lane suffix bits
        else:
            ev['dist_sym'] = None; ev['distance'] = f'rep{p["rep_index"]}'
        evs.append(ev)
    info.update({'ok': True, 'lcur_end': lcur, 'length_count': len(lens),
                 'lit_used': lit_off, 'literal_count': len(lits),
                 'dist_used': dist_off, 'distance_count': len(dists),
                 'len_exact': lcur == len(lens)})
    return evs, info

def replay_stream(enc, first_byte=True):
    """Replay all blocks; assign global input offsets to each event.
    Returns list of (block_idx, event with 'in_start','in_end','match_start')."""
    blocks, total, end = walk(enc)
    out = []
    gpos = 0  # global output/input offset
    for bi, b in enumerate(blocks):
        if b['type'] == 'raw':
            gpos += b['decoded_size']; continue
        evs, info = replay_block(b)
        b['replay_info'] = info
        if not info['ok']:
            out.append((bi, None)); continue
        for ev in evs:
            ev2 = dict(ev)
            if gpos == 0 and first_byte:
                # first byte rule: literals[0] emitted before any token
                ev2['first_byte'] = True
                gpos += 1
            else:
                ev2['first_byte'] = False
            ev2['in_start'] = gpos
            gpos += ev2['lit_run']
            ev2['match_start'] = gpos
            gpos += ev2['match_len']
            ev2['in_end'] = gpos
            out.append((bi, ev2))
    return blocks, total, end, out

def main():
    fn = sys.argv[1]
    enc = open(fn, 'rb').read()
    blocks, total, end, out = replay_stream(enc)
    print(f'file={fn} enclen={len(enc)} sum_raw={total} end={end}')
    for bi, b in enumerate(blocks):
        if b['type'] == 'raw':
            print(f'  b{bi}: RAW decoded={b["decoded_size"]}')
        else:
            ri = b.get('replay_info', {})
            print(f'  b{bi}: COMP decoded={b["decoded_size"]} tok={b["token_count"]}/{b["subs"]["tok"]["mode"]} '
                  f'replay_ok={ri.get("ok")} err={ri.get("err","")} len_exact={ri.get("len_exact")} '
                  f'lit_used={ri.get("lit_used")}/{ri.get("literal_count")} dist_used={ri.get("dist_used")}/{ri.get("distance_count")}')
    for bi, ev in out:
        if ev is None:
            print(f'  b{bi}: <unreplayable>'); continue
        d = ev['distance'] if ev['new_dist'] == 0 else (ev['distance'] if ev['distance'] is not None else f"SYM(sb={ev['suffix_bits']},low3={ev['low3']})?")
        print(f'  b{bi} t{ev["idx"]}: 0x{ev["tok"]:02x} in[{ev["in_start"]},{ev["in_end"]}) match@{ev["match_start"]} '
              f'lit={ev["lit_run"]} mlen={ev["match_len"]} dist={d} fb={ev["first_byte"]}')

if __name__ == '__main__':
    main()
