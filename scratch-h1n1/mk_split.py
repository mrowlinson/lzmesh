import sys
sys.path.insert(0, '.')
import importlib.util
spec = importlib.util.spec_from_file_location('vh', 'mk_h1n1.py')
vh = importlib.util.module_from_spec(spec); spec.loader.exec_module(vh)
src = open('enc-stock.c').read()
for n, anchors in [('h1', [(vh.ANCHOR_H1, vh.PATCH_H1)]),
                   ('n1', [(vh.ANCHOR_N1A, vh.PATCH_N1A), (vh.ANCHOR_N1B, vh.PATCH_N1B)])]:
    out = src
    for a, p in anchors:
        assert out.count(a) == 1, (n, out.count(a))
        out = out.replace(a, p)
    open('enc-%s.c' % n, 'w').write(out)
    print('WROTE enc-%s.c' % n)
