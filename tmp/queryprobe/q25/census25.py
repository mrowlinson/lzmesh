"""Q25 analysis: row-(a) conformity vs spec B-TAB, locus census, lastL9 hunt."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode25 import decode_cell, BTAB, HERE

def main():
    rows = json.load(open(os.path.join(HERE, 'sweep25.json')))
    l00 = [r for r in rows if r.get('tc') == 1 and r.get('dc') == 0
           and r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
           and r.get('m4') != 2 and r.get('rt_ok') and 'out_hex' in r]
    ncell = nexact = nunl0 = nmiss = pad1bad = 0
    misses = []
    locus = {}   # lane -> count of listed lanes
    lastL9 = []  # (name, lane, lastL, k, P)
    lastL10 = []
    lane0listed = []
    lane1listed = []
    maxlhist = {}
    dec_ok = 0
    for r in l00:
        try:
            d = decode_cell(r)
        except AssertionError as e:
            print('DECODE-FAIL', r['name'], str(e)[:100])
            continue
        dec_ok += 1
        maxlhist[d['maxl']] = maxlhist.get(d['maxl'], 0) + 1
        for ln in d['lanes']:
            key = (ln['lastL'], ln['k'])
            if key in BTAB:
                ncell += 1
                locus[ln['lane']] = locus.get(ln['lane'], 0) + 1
                if ln['P'] == BTAB[key]:
                    nexact += 1
                else:
                    nmiss += 1
                    misses.append((r['name'], ln))
                if ln['lane'] == 0:
                    lane0listed.append((r['name'], ln))
                if ln['lane'] == 1:
                    lane1listed.append((r['name'], ln))
            else:
                if ln['P'] == 0:
                    nunl0 += 1
                else:
                    nmiss += 1
                    misses.append((r['name'], ln))
            if ln['pad1'] == 1:
                pad1bad += 1
            if ln['lastL'] == 9:
                lastL9.append((r['name'], ln['lane'], ln['lastL'], ln['k'], ln['P']))
            if ln['lastL'] == 10:
                lastL10.append((r['name'], ln['lane'], ln['lastL'], ln['k'], ln['P']))
    print('decoded %d/%d' % (dec_ok, len(l00)))
    print('listed: %d lanes, exact %d' % (ncell, nexact))
    print('unlisted-zero: %d' % nunl0)
    print('misses: %d pad1bad: %d' % (nmiss, pad1bad))
    for m in misses[:10]:
        print('MISS', m)
    print('maxl hist:', sorted(maxlhist.items()))
    print('locus (lane->listed count):', sorted(locus.items()))
    print('lane0-listed cases:', len(lane0listed))
    for x in lane0listed[:8]:
        print('  L0', x)
    print('lane1-listed cases:', len(lane1listed))
    for x in lane1listed[:8]:
        print('  L1', x)
    print('lastL9 lanes:', len(lastL9))
    for x in lastL9[:20]:
        print('  9', x)
    print('lastL10 lanes:', len(lastL10))
    for x in lastL10[:20]:
        print('  10', x)
    json.dump({'lane0listed': lane0listed, 'lane1listed': lane1listed,
               'lastL9': lastL9, 'lastL10': lastL10,
               'locus': locus, 'maxlhist': maxlhist,
               'tallies': [ncell, nexact, nunl0, nmiss, pad1bad, dec_ok]},
              open(os.path.join(HERE, 'census25.json'), 'w'))

if __name__ == '__main__':
    main()
