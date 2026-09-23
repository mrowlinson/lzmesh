"""Q25b analysis: lastL-10 hunt on sweep25b L00 + fresh row-(b) non-L00 points."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode25 import decode_cell, BTAB, HERE

def issingle(r):
    return (r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
            and r.get('m4') != 2 and r.get('rt_ok') and 'out_hex' in r)

def main():
    rows = json.load(open(os.path.join(HERE, 'sweep25.json')))
    rows += json.load(open(os.path.join(HERE, 'sweep25b.json')))
    l00 = [r for r in rows if r.get('tc') == 1 and r.get('dc') == 0 and issingle(r)]
    non = [r for r in rows if r.get('tc', 0) > 1 and r.get('dc') == 0 and issingle(r)]
    print('L00 total:', len(l00), 'nonL00 total:', len(non))
    # ignore sweep25.json L00 already censused; decode only sweep25b L00 here
    new = [r for r in l00 if r['name'] not in
           set(json.load(open(os.path.join(HERE, 'census25.json'))) and [])]
    names25 = set()
    try:
        c25 = json.load(open(os.path.join(HERE, 'census25.json')))
    except Exception:
        c25 = {}
    # decode sweep25b L00: names f60-99/f100-119 not in first sweep
    b = json.load(open(os.path.join(HERE, 'sweep25b.json')))
    bl00 = [r for r in b if r.get('tc') == 1 and r.get('dc') == 0 and issingle(r)]
    lastL10 = []
    lexact = lunl = lmiss = 0
    maxlhist = {}
    for r in bl00:
        try:
            d = decode_cell(r)
        except AssertionError as e:
            print('DECODE-FAIL', r['name'], str(e)[:100])
            continue
        maxlhist[d['maxl']] = maxlhist.get(d['maxl'], 0) + 1
        for ln in d['lanes']:
            key = (ln['lastL'], ln['k'])
            if key in BTAB:
                lexact += (ln['P'] == BTAB[key])
                lmiss += (ln['P'] != BTAB[key])
            else:
                lunl += (ln['P'] == 0)
                lmiss += (ln['P'] != 0)
            if ln['lastL'] == 10:
                lastL10.append((r['name'], ln['lane'], ln['k'], ln['P']))
    print('b-L00: listed-exact=%d unlisted-zero=%d miss=%d maxl=%s' % (
        lexact, lunl, lmiss, sorted(maxlhist.items())))
    print('lastL10 lanes:', len(lastL10))
    for x in lastL10:
        print('  10', x)
    # row-(b): listed non-L00 lanes
    bpts = []
    for r in non:
        try:
            d = decode_cell(r)
        except AssertionError as e:
            print('NON-DECODE-FAIL', r['name'], str(e)[:100])
            continue
        for ln in d['lanes']:
            key = (ln['lastL'], ln['k'])
            if key in BTAB:
                emit = (ln['P'] == BTAB[key])
                cls = 'EMIT' if emit else ('ZERO' if ln['P'] == 0 else 'small')
                bpts.append((r['name'], r['tc'], ln['lane'], ln['lastL'],
                             ln['k'], ln['P'], BTAB[key], cls))
    print('nonL00 listed lanes:', len(bpts))
    for x in bpts:
        print('  B', x)
    json.dump({'blastL10': lastL10, 'bpts': bpts,
               'btallies': [lexact, lunl, lmiss], 'bmaxl': maxlhist},
              open(os.path.join(HERE, 'census25b.json'), 'w'))

if __name__ == '__main__':
    main()
