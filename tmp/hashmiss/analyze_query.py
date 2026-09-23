#!/usr/bin/env python3
"""analyze_query.py — own decision reader. Maps replay intervals to query span.
Usage: analyze_query.py <enc.bin> <orig_len> <qoff> <qlen>
Prints FOUND/MISS + covering events. Tokens must be RAW/REPEAT readable.
"""
import sys
sys.path.insert(0, '.')
from walk_parse import walk, parse_comp, expand_payload, decode_tokens, MODE

def replay_all(src):
    blocks, ok, msg = walk(src)
    if not ok:
        return None, f"walk fail {msg}", None
    events = []  # (start, end, kind, detail) kind LIT/MATCH/RAWLIT/OPAQUE
    gpos = 0
    first_done = False
    opaque_spans = []
    for b in blocks:
        if b['type'] == 'END':
            break
        if b['type'] == 'RAW':
            events.append((gpos, gpos+b['ds'], 'RAWLIT', 'rawblock'))
            gpos += b['ds']
            first_done = True
            continue
        p = parse_comp(src, b)
        if 'error' in p:
            return None, f"parse err {p['error']}", None
        tb = expand_payload(p['tok_payload'], p['modes'][1], p['tc'])
        lb = expand_payload(p['len_payload'], p['modes'][2], p['lc'])
        if tb is None or lb is None:
            # tolerate HUFFMAN non-query blocks: opaque span, advance
            events.append((gpos, gpos+b['ds'], 'OPAQUE',
                           f"HUFFMAN tok={MODE.get(p['modes'][1])} len={MODE.get(p['modes'][2])} tc={p['tc']}"))
            opaque_spans.append((gpos, gpos+b['ds']))
            gpos += b['ds']
            first_done = True
            continue
        toks, lcur, err = decode_tokens(tb, lb)
        if err:
            return None, f"tokdec {err}", None
        cur = gpos
        exp = gpos + b['ds']
        if not first_done:
            cur += 1
            events.append((gpos, gpos+1, 'LIT', 'firstbyte'))
            first_done = True
        for ti, t in enumerate(toks):
            if t['lit'] > 0:
                le = min(cur+t['lit'], exp)
                events.append((cur, le, 'LIT', f"b_ds={b['ds']} t{ti}"))
                cur = min(cur + t['lit'], exp)
            me = min(cur+t['mlen'], exp)
            ph = t['mlen'] - (me - cur) if me < cur+t['mlen'] else 0
            events.append((cur, me, 'MATCH', f"t{ti} new={t['new']} rep={t['rep']} mlen={t['mlen']}" + (f" phantom={ph}" if ph else "")))
            cur = me
        if cur != exp:
            return None, f"replay mismatch {cur} vs {exp}", None
        gpos += b['ds']
    return events, "ok", opaque_spans

def verdict(events, qoff, qlen):
    qend = qoff + qlen
    # find event covering qoff
    cover = None
    for s, e, k, d in events:
        if s <= qoff < e:
            cover = (s, e, k, d)
            break
    # overlap stats: bytes of query covered by MATCH vs LIT
    mbytes = 0
    lbytes = 0
    max_mlen = 0
    for s, e, k, d in events:
        ov = max(0, min(e, qend) - max(s, qoff))
        if ov > 0:
            if k == 'MATCH':
                mbytes += ov
                # parse mlen from detail
                try:
                    ml = int(d.split('mlen=')[1].split()[0])
                    max_mlen = max(max_mlen, ml)
                except Exception:
                    pass
            else:
                lbytes += ov
    if cover is None:
        return "NOCOVER", mbytes, lbytes, max_mlen, None
    # FOUND if query fully matched (any split); PARTIAL if mixed; MISS if all lit
    if mbytes == qlen and lbytes == 0:
        # count matches overlapping
        nm = sum(1 for s, e, k, d in events if k == 'MATCH' and e > qoff and s < qend)
        v = "FOUND" if nm == 1 else f"FOUND-SPLIT({nm})"
    elif mbytes >= 9:
        v = f"PARTIAL(m={mbytes},l={lbytes})"
    elif mbytes > 0:
        v = f"MISS-SHORT(m={mbytes},l={lbytes})"
    else:
        v = "MISS"
    return v, mbytes, lbytes, max_mlen, cover

def main():
    enc, orig, qoff, qlen = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    src = open(enc, 'rb').read()
    events, msg, opaque = replay_all(src)
    if events is None:
        print(f"UNREADABLE {msg}")
        return 3
    # if query overlaps opaque, unreadable for query
    qend = qoff + qlen
    for s, e in (opaque or []):
        if e > qoff and s < qend:
            print(f"UNREADABLE query overlaps HUFFMAN block [{s},{e})")
            return 3
    v, mb, lb, mm, cov = verdict(events, qoff, qlen)
    print(f"verdict={v} qoff={qoff} qlen={qlen} match_bytes={mb} lit_bytes={lb} max_mlen={mm} cover={cov}")
    # print events overlapping query
    qend = qoff + qlen
    for s, e, k, d in events:
        if e > qoff and s < qend:
            print(f"  ev [{s},{e}) {k} {d}")
    return 0

if __name__ == '__main__':
    sys.exit(main())
