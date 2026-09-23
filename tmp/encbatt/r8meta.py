#!/usr/bin/env python3
"""R8: symident-block meta census + R9 fit datasets (ties, tree-miss)."""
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
    meta_cls = Counter()
    meta_ex = []
    ties = []
    treemiss = []
    for tag in sorted(e00):
        kind = tag.split('-')[-1]
        multi = tag in multis
        data = open(vmap[tag], 'rb').read()
        ob = open(os.path.join(FORE, tag + '.o'), 'rb').read()
        pb = open(os.path.join(FORE, tag + '.p'), 'rb').read()
        oblks, _ = split_blocks(ob)
        pblks, _ = split_blocks(pb)
        off = 0
        for i, (oB, pB) in enumerate(zip(oblks, pblks)):
            bs = oB['ds']
            blk = data[off:off + bs]
            off += bs
            ot = oB['tag'] + (('/' + oB['kind']) if oB['tag'] == 'COMP' else '')
            pt = pB['tag'] + (('/' + pB['kind']) if pB['tag'] == 'COMP' else '')
            if ot != pt or ot != 'COMP/HUF':
                continue
            if ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']]:
                continue
            oT = huf_table(ob, oB)
            pT = huf_table(pb, pB)
            ol = oT['symlens']
            pl = pT['symlens']
            f = Counter(blk)
            odata = sum(f[s] * ol[s] for s in f)
            pdata = sum(f[s] * pl[s] for s in f)
            if ol == pl:
                # symident: what differs? mlens / used / vals / qm / packing
                oml = oT['mlens']
                pml = pT['mlens']
                if oml != pml:
                    # infer qm: PM(mfreq,qm) match
                    from r8fit import mfreq_of
                    mf = mfreq_of(ol)
                    oq = [q for q in (2, 3, 4, 5)
                          if pm_solve(mf, 11, q) == oml]
                    pq = [q for q in (2, 3, 4, 5)
                          if pm_solve(mf, 11, q) == pml]
                    meta_cls[('META-DIFF', kind, tuple(oq), tuple(pq))] += 1
                    if len(meta_ex) < 12:
                        meta_ex.append((tag, i, bs, oml, pml, oq, pq,
                                        oB['len'], pB['len']))
                elif oT['vals'] != pT['vals']:
                    meta_cls[('VALS-DIFF', kind)] += 1
                else:
                    meta_cls[('PACKING-ONLY', kind, oB['len'] - pB['len'])] += 1
            elif odata == pdata:
                ties.append({'tag': tag, 'blk': i, 'bs': bs, 'kind': kind,
                             'freq': [f.get(s, 0) for s in range(256)],
                             'olens': ol, 'plens': pl,
                             'omlens': oT['mlens'], 'pmlens': pT['mlens']})
            elif odata < pdata:
                oPM = pm_solve([f.get(s, 0) for s in range(256)], 256, max(ol))
                oc = sum(f.get(s, 0) * oPM[s] for s in range(256)) if oPM else -1
                if oc == odata:
                    treemiss.append({'tag': tag, 'blk': i, 'bs': bs,
                                     'freq': [f.get(s, 0) for s in range(256)],
                                     'olens': ol, 'plens': pl,
                                     'odata': odata, 'pdata': pdata,
                                     'omax': max(ol), 'pmax': max(pl)})
    print('--- symident meta census ---')
    for k in sorted(meta_cls):
        print(f'  {k}: {meta_cls[k]}')
    print('--- meta-diff examples ---')
    for t in meta_ex:
        print('  ', t)
    json.dump(ties, open(os.path.join(FORE, 'r9ties.json'), 'w'))
    json.dump(treemiss, open(os.path.join(FORE, 'r9treemiss.json'), 'w'))
    print(f'saved ties={len(ties)} treemiss={len(treemiss)}')

if __name__ == '__main__':
    main()
