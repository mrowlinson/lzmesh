"""Q26b: lastL9 hunt (big-u, big-n) + tc3/4/5 band fill (small-u, sk1)."""
import sys, json, random
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from decode26 import trueparse
from sweep26 import gen_uniform, gen_sk1, run_cell

plan = []
for f in range(500, 540):
    plan.append(('U-u192n6000-f%d' % f, gen_uniform(192, 6000, f)))
for f in range(540, 570):
    plan.append(('U-u224n6000-f%d' % f, gen_uniform(224, 6000, f)))
for f in range(570, 590):
    plan.append(('U-u224n8000-f%d' % f, gen_uniform(224, 8000, f)))
for f in range(600, 640):
    plan.append(('U-u32n1770-f%d' % f, gen_uniform(32, 1770, f)))
for f in range(640, 670):
    plan.append(('U-u48n1770-f%d' % f, gen_uniform(48, 1770, f)))
for f in range(700, 740):
    plan.append(('S-sk1f%d' % f, gen_sk1(f)))
res = {}
for name, d in plan:
    try:
        res[name] = run_cell(d)
    except Exception as e:
        res[name] = {'exc': repr(e)}
    res[name]['n'] = len(d)
json.dump(res, open('sweep26b.json', 'w'))
from collections import Counter
print('cells=%d rtok=%d trueparsed=%d' %
      (len(res), sum(1 for v in res.values() if v.get('rtok')),
       sum(1 for v in res.values() if 'verdict' in v)))
print('errs:', Counter(v.get('err', v.get('exc', 'ok')) for v in res.values()))
print('tc-hist:', Counter(v['tc'] for v in res.values() if 'verdict' in v))
for tc in sorted(set(v['tc'] for v in res.values() if 'verdict' in v)):
    cl = sum(1 for v in res.values() if v.get('tc') == tc and v.get('verdict') == 'clean')
    sm = sum(1 for v in res.values() if v.get('tc') == tc and v.get('verdict') == 'smear')
    print('  tc=%d clean=%d smear=%d' % (tc, cl, sm))
c9 = Counter()
for name, v in res.items():
    if 'verdict' in v:
        for (l, lastL, k, P) in v['keys']:
            if lastL == 9:
                c9[(lastL, k, P)] += 1
print('lastL9:', dict(c9))
print('lastL10:', sum(1 for v in res.values() if 'verdict' in v
                      for x in v['keys'] if x[1] == 10))
print('== tc>=3 ==')
for name, v in res.items():
    if 'verdict' in v and v['tc'] >= 3:
        print(name, 'tc=%d m=%s nff=%d' % (v['tc'], v['m'], v['nff']), v['verdict'])
