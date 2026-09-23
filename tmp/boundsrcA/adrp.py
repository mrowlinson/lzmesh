import re, sys
BASE = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/boundsrcA/'
funcs = []
for line in open(BASE + 'nm-all.txt'):
    p = line.split()
    if len(p) >= 3 and p[1] in ('t', 'T'):
        try: funcs.append((int(p[0], 16), p[2]))
        except ValueError: pass
funcs.sort()
def enclosing(a):
    name = '?'
    for f, n in funcs:
        if f <= a: name = n
        else: break
    return name

lines = open(BASE + 'text-disasm.txt').read().splitlines()
ins = []  # (addr, text)
for ln in lines:
    m = re.match(r'^([0-9a-fA-F]+)\s+(\S+)\s*(.*)$', ln)
    if m: ins.append((int(m.group(1), 16), m.group(2), m.group(3), ln.rstrip()))
idx = {a: i for i, (a, _, _, _) in enumerate(ins)}

TARGETS = {0x25d30033c: 'rep_distance', 0x25d30034c: 'rep_distance4',
           0x25d30035c: 'rep_distance8', 0x25d3003a4: 'maxDistance'}
print('=== adrp->0x25d300000 resolutions hitting Msh tables ===')
for i, (a, op, rest, ln) in enumerate(ins):
    if op != 'adrp' or '0x25d300000' not in ln:
        continue
    m = re.match(r'(x\d+),\s*(-?\d+)', rest)
    if not m: continue
    reg, pageoff = m.group(1), int(m.group(2))
    page = (a & ~0xfff) + pageoff * 0x1000
    assert page == 0x25d300000, hex(page)
    for j in range(i + 1, min(i + 12, len(ins))):
        a2, op2, rest2, ln2 = ins[j]
        # add reg, reg, #imm  OR ldr dst, [reg, #imm] etc
        m2 = re.match(rf'{reg},\s*{reg},\s*#(0x[0-9a-fA-F]+|\d+)', rest2)
        if op2 == 'add' and m2:
            tgt = page + int(m2.group(1), 0)
            tag = TARGETS.get(tgt, '')
            flag = ' <== ' + tag if tag else ''
            print(f'{a:#x}->{a2:#x} [{enclosing(a)}] add {reg} tgt={tgt:#x}{flag}')
            print(f'    {ln.strip()}')
            print(f'    {ln2.strip()}')
            break
        m3 = re.match(rf'\S+\s+\S+,\s*\[{reg}(,\s*#(0x[0-9a-fA-F]+|\d+))?\]', rest2)
        if op2.startswith('ldr') and m3 and f'[{reg}' in rest2:
            off = int(m3.group(2), 0) if m3.group(2) else 0
            tgt = page + off
            tag = TARGETS.get(tgt, '')
            flag = ' <== ' + tag if tag else ''
            print(f'{a:#x}->{a2:#x} [{enclosing(a)}] {op2} {reg} tgt={tgt:#x}{flag}')
            print(f'    {ln.strip()}')
            print(f'    {ln2.strip()}')
            break
