#!/usr/bin/env python3
"""R8: lens-level classification of ALL residual blocks vs PM optimum.
Classes per HUF block: IDENT / SYMIDENT / TIE / O-SUBOPT (port beats oracle)
 / P-SUBOPT@OPT (port worse, oracle PM-optimal => true rule miss) /
 P-SUBOPT@SUB (both suboptimal) / O-SUBOPT@PM (port PM-optimal, oracle not).
Also validates parsed oracle tables vs cached olens on overlapping cells.
"""
import glob
import json
import os
import sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r8walk import split_blocks, huf_table, FORE
from r8pm import pm_solve

def main():
    e00 = json.load(open(os.path.join(FORE, 'e00.json')))
    multis = set(json.load(open(os.path.join(FORE, 'multis.json'))))
    vmap = {}
    for v in glob.glob('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r7/shard*/vectors/*-0xe00.bin'):
        vmap[os.path.basename(v)[:-len('-0xe00.bin')]] = v
    # cache overlap validation map: tag -> olens
    cache_ol = {}
    for jf in glob.glob('qxcache/*.json') + glob.glob('qxcache2/*.json'):
        r = json.load(open(jf))
        t = r['tag']
        # tags: b-s00-n4096-alphabet -> s00-n4096-alphabet ; f-/r- similar; c-* skip
        if t[:2] in ('b-', 'f-', 'r-'):
            cache_ol[t[2:]] = {int(k): v for k, v in r['olens'].items()}
    cls = Counter()
    cache_hit = cache_ok = 0
    psubopt = []  # true rule misses (oracle PM-optimal, port worse)
    osub = Counter()  # oracle-subopt by kind
    tie_new = []
    for tag in sorted(e00):
        kind = tag.split('-')[-1]
        multi = tag in multis
        data = open(vmap[tag], 'rb').read()
        ob = open(os.path.join(FORE, tag + '.o'), 'rb').read()
        pb = open(os.path.join(FORE, tag + '.p'), 'rb').read()
        oblks, _ = split_blocks(ob)
        pblks, _ = split_blocks(pb)
        assert [b['ds'] for b in oblks] == [b['ds'] for b in pblks], tag
        off = 0
        for i, (oB, pB) in enumerate(zip(oblks, pblks)):
            bs = oB['ds']
            blk = data[off:off + bs]
            off += bs
            ot = oB['tag'] + (('/' + oB['kind']) if oB['tag'] == 'COMP' else '')
            pt = pB['tag'] + (('/' + pB['kind']) if pB['tag'] == 'COMP' else '')
            if ot != pt:
                cls[(f'KIND {ot}>{pt}', kind, 'multi' if multi else 'small')] += 1
                continue
            if oB['tag'] == 'RAW':
                same = ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']]
                cls[(('RAW-ident' if same else 'RAW-BYTESDIFF'), kind, 'multi' if multi else 'small')] += 1
                continue
            if oB.get('kind') == 'RUN':
                same = ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']]
                cls[(('RUN-ident' if same else 'RUN-BYTESDIFF'), kind, 'multi' if multi else 'small')] += 1
                continue
            oT = huf_table(ob, oB)
            pT = huf_table(pb, pB)
            ol = oT['symlens']
            pl = pT['symlens']
            f = Counter(blk)
            freq = [f.get(s, 0) for s in range(256)]
            odata = sum(f[s] * ol[s] for s in f)
            pdata = sum(f[s] * pl[s] for s in f)
            omax = max(ol)
            pmax = max(pl)
            oPM = pm_solve(freq, 256, omax)
            pPM = pm_solve(freq, 256, pmax)
            ocost = sum(freq[s] * oPM[s] for s in range(256)) if oPM else None
            pcost = sum(freq[s] * pPM[s] for s in range(256)) if pPM else None
            o_opt = (ocost is not None and odata == ocost)
            p_opt = (pcost is not None and pdata == pcost)
            if ol == pl:
                c = 'IDENT' if ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']] else 'SYMIDENT'
            elif odata == pdata:
                c = 'TIE'
                if tag not in ('s00-n4096-alphabet',):
                    tie_new.append((tag, i, bs))
            elif odata < pdata:
                c = 'P-SUBOPT@OPT' if o_opt else 'P-SUBOPT@SUB'
                if c == 'P-SUBOPT@OPT':
                    psubopt.append((tag, i, bs, odata, pdata, omax, pmax))
            else:
                c = 'O-SUBOPT@PM' if p_opt else 'O-SUBOPT@SUB'
                osub[kind] += 1
            cls[(c, kind, 'multi' if multi else 'small')] += 1
            # cache validation (single-block cells only)
            if len(oblks) == 1 and tag in cache_ol:
                cache_hit += 1
                if {s: ol[s] for s in range(256) if ol[s]} == cache_ol[tag]:
                    cache_ok += 1
                else:
                    print('CACHE-MISMATCH', tag)
    print('cache validation:', cache_ok, '/', cache_hit)
    print('--- block classes (class, kind, size) ---')
    for k in sorted(cls):
        print(f'  {k}: {cls[k]}')
    print(f'--- true rule misses (P-SUBOPT@OPT): {len(psubopt)} ---')
    for t in psubopt[:30]:
        print('  ', t)
    print(f'--- new tie blocks: {len(tie_new)} ---')
    for t in tie_new[:30]:
        print('  ', t)
    print('oracle-subopt by kind:', dict(osub))

if __name__ == '__main__':
    main()
