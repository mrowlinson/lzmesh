"""Q26c: lastL9 top-up (big-u big-n) for (9,5)/(9,6)/(9,7) x3 vectors."""
import sys, json
sys.path.insert(0, '..')
sys.path.insert(0, '.')
from decode26 import trueparse
from sweep26 import gen_uniform, run_cell

plan = []
for f in range(900, 950):
    plan.append(('U-u160n6000-f%d' % f, gen_uniform(224, 1770, f)))
for f in range(950, 1000):
    plan.append(('U-u192n8000-f%d' % f, gen_uniform(192, 4000, f)))
for f in range(1000, 1025):
    plan.append(('U-u224n4000-f%d' % f, gen_uniform(224, 1770, f)))
for f in range(1025, 1050):
    plan.append(('U-u224n8000-f%d' % f, gen_uniform(160, 4000, f)))
res = {}
for name, d in plan:
    try:
        res[name] = run_cell(d)
    except Exception as e:
        res[name] = {'exc': repr(e)}
    res[name]['n'] = len(d)
json.dump(res, open('sweep26d.json', 'w'))
from collections import Counter
print('cells=%d rtok=%d trueparsed=%d' %
      (len(res), sum(1 for v in res.values() if v.get('rtok')),
       sum(1 for v in res.values() if 'verdict' in v)))
print('errs:', Counter(v.get('err', v.get('exc', 'ok')) for v in res.values()))
for name, v in res.items():
    if 'verdict' in v:
        for (l, lastL, k, P) in v['keys']:
            if lastL == 9 and k >= 4:
                print(name, 'tc=%d' % v['tc'], v['verdict'], (l, lastL, k, P))
print('lastL10:', sum(1 for v in res.values() if 'verdict' in v
                      for x in v['keys'] if x[1] == 10))
print('nonsingle:', Counter(v.get('err', 'ok') for v in res.values()))
