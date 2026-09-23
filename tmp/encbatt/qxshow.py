import json, sys
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
for tag in sys.argv[1:]:
    info = json.load(open('%s/%s.json' % (C, tag)))
    print('=== %s n=%d oblen=%d' % (tag, info['n'], info['oblen']))
    for line in open('%s/%s.qx' % (C, tag)):
        if line.startswith('Q q='):
            print(' ', line.strip())
