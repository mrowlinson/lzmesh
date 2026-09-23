import re
for s in [1,2,3,4,5,6,7,8,9,10,11,12]:
    lines = open('run_cut_%d.log' % s).read().splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        m = re.match(r'\(lldb\)\s+register read (.*)', lines[i])
        if m:
            regs = {}
            j = i + 1
            for r in m.group(1).split():
                regs[r] = int(lines[j].split('=')[1].strip().split()[0], 16)
                j += 1
            blocks.append((m.group(1), regs))
            i = j
        else:
            i += 1
    out = ['seed=%d:' % s]
    for which, r in blocks:
        if which.startswith('w9 w3'):
            out.append('CUT p9=%d n=%d pos=%d lit=%d stop=%d %s' % (r['w9'], r['w3'], r['w28'], r['w8'], r['w10'], 'FINAL' if r['w9'] > r['w3'] else 'SPLIT'))
        else:
            out.append('SPLITEND C=%d lit=%d rem=%d gate=%d rem39=%s' % (r['w1'], r['w8'], r['w10'], r['w9'], 'PASS' if r['w10'] > 39 else 'FAIL->C==lit?%s' % (r['w1'] == r['w8'])))
    print(' | '.join(out))
