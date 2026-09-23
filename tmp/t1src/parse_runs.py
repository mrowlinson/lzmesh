import re
for name in ['L5last', 'L5split', 'L1last', 'L1split']:
    lines = open('run_%s.log' % name).read().splitlines()
    # collect register-read blocks: each starts with '(lldb)  register read' then N reg lines
    blocks = []
    i = 0
    while i < len(lines):
        m = re.match(r'\(lldb\)\s+register read (.*)', lines[i])
        if m:
            regs = {}
            j = i + 1
            for r in m.group(1).split():
                regs[r] = lines[j].split('=')[1].strip().split()[0]
                j += 1
            # absorb following p/x lines
            mem = []
            while j < len(lines) and lines[j].startswith('(lldb)  p/x'):
                j += 1
                mem.append(lines[j].strip().strip('()').replace('(unsigned int) ', ''))
                j += 1
            blocks.append((m.group(1), regs, mem))
            i = j
        else:
            i += 1
    print('===== %s: %d reg-blocks' % (name, len(blocks)))
    for k, (which, regs, mem) in enumerate(blocks):
        if which.startswith('w28 w10 w9 w3'):
            v = [int(regs[r], 16) for r in ['w28', 'w10', 'w9', 'w3']]
            print('  [%d] CHECK pos=%d stop=%d p9=%d size=%d taken=%s' % (k, *v, (v[0] < v[1] and v[2] <= v[3])))
        elif which.startswith('w28 w27'):
            v = [int(regs[r], 16) for r in ['w28', 'w27', 'w26', 'w9', 'w8', 'w10']]
            print('  [%d] GATE w28=%d w27=%d w26=%d rem=%d lit=%d stop=%d tok/len/dist=%s' % (k, *v, '/'.join(mem)))
        elif which.startswith('w9 w3 w28'):
            v = [int(regs[r], 16) for r in ['w9', 'w3', 'w28', 'w8', 'w10']]
            print('  [%d] CUT p9=%d size=%d pos=%d lit=%d stop=%d -> %s' % (k, *v, 'FINAL(absorb)' if v[0] > v[1] else 'SPLIT'))
        elif which.startswith('w1 w8'):
            v = [int(regs[r], 16) for r in ['w1', 'w8', 'w10', 'w9']]
            print('  [%d] SPLITEND C=%d lit=%d rem=%d gateout=%d' % (k, *v))
        elif which.startswith('x1'):
            v = [int(regs[r], 16) for r in ['x1', 'x3']]
            print('  [%d] FINALEND end=%d size=%d' % (k, *v))
