# Q24 decode driver: re-encode target cells (determinism), decode lanes, replay.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oq
from sweep24 import uni, sk1
from decode24 import decode_cell, replay, pad1

Q = os.path.dirname(os.path.abspath(__file__))

def gen(name):
    if name.startswith('U-u'):
        u = int(name.split('n')[0].split('-u')[1]); s = int(name.rsplit('-f', 1)[1])
        return uni(u, 1770, s)
    if name.startswith('S-sk1f'):
        return sk1(int(name[6:]))
    raise AssertionError(name)

def one(name, alg=0xE01):
    data = gen(name)
    out1 = oq.encode(data, alg)
    out2 = oq.encode(data, alg)
    det = (out1 == out2)
    f = oq.parse_comp(out1)
    st, ret, dec = oq.verdict(out1, alg, len(data))
    rt = (st == 'ok' and dec == data)
    res = {'name': name, 'm': len(out1), 'det': det, 'rt': rt, 'footer': f}
    if out1[0] != 0x01 or not isinstance(f, dict) or f.get('m1') != 2 or f.get('dc') != 0:
        res['skip'] = True
        return res
    try:
        d = decode_cell(out1, f)
    except AssertionError as e:
        res['decFAIL'] = str(e)
        return res
    res.update({k: d[k] for k in ('ib', 'mok', 'hok', 'maxl', 'pop', 'used', 'lensdist')})
    res['lanes'] = d['lanes']
    try:
        r = replay(d, f, dec)
        res['replay'] = r
    except AssertionError as e:
        res['replayFAIL'] = str(e)
    res['pad1'] = pad1(d, f)
    res['out_hex'] = out1.hex()
    return res

def show(r):
    f = r.get('footer', {})
    print('===', r['name'], 'm=%s tc=%s litc=%s det=%s rt=%s mok=%s hok=%s maxl=%s' % (
        r.get('m'), f.get('tc'), f.get('litc'), r.get('det'), r.get('rt'),
        r.get('mok'), r.get('hok'), r.get('maxl')))
    if r.get('skip') or r.get('decFAIL'):
        print('  ', r.get('decFAIL', 'skip')); return
    for i, L in enumerate(r['lanes']):
        mark = ''
        if L['B'] is not None:
            mark = 'LISTED B=%d %s' % (L['B'], 'EXACT' if L['P'] == L['B'] else ('ZERO' if L['P'] == 0 else 'SMALL'))
        print('  lane%d C=%d lastL=%d k=%d m=%d P=%d %s %s' % (
            i, L['C'], L['lastL'], L['k'], L['m'], L['P'], L['phase'], mark))
    print('  replay:', r.get('replay', r.get('replayFAIL')))
    print('  pad1:', [(i, x) for i, x in enumerate(r['pad1']) if x])

if __name__ == '__main__':
    names = sys.argv[1:]
    out = []
    for n in names:
        r = one(n)
        show(r)
        r.pop('out_hex', None)
        out.append(r)
    json.dump(out, open(os.path.join(Q, 'res_q24_probe.json'), 'w'), indent=1)
