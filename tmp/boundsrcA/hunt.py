import re, sys

BASE = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/boundsrcA/'
funcs = []  # (addr, name)
for line in open(BASE + 'nm-all.txt'):
    p = line.split()
    if len(p) >= 3 and p[1] in ('t', 'T'):
        try:
            funcs.append((int(p[0], 16), p[2]))
        except ValueError:
            pass
funcs.sort()
print(f'code symbols: {len(funcs)}', file=sys.stderr)

def enclosing(a):
    name = '?'
    for f, n in funcs:
        if f <= a:
            name = n
        else:
            break
    return name

WANT = {4095, 4096, 65535, 65536, 1048575, 1048576}
imm = re.compile(r'#(0x[0-9a-fA-F]+|\d+)(,\s*lsl\s*#(\d+))?')
addr_re = re.compile(r'^([0-9a-fA-F]+)\s+(\S+)\s*(.*)$')

hits = []
table_refs = []
n_insn = 0
for line in open(BASE + 'text-disasm.txt'):
    m = addr_re.match(line)
    if not m:
        continue
    a = int(m.group(1), 16)
    n_insn += 1
    rest = m.group(2) + ' ' + m.group(3)
    if '3003a4' in line or '30033c' in line or '30034c' in line or '30035c' in line:
        table_refs.append((a, enclosing(a), line.rstrip()))
    for im in imm.finditer(rest):
        v = int(im.group(1), 0)
        sh = int(im.group(3)) if im.group(3) else 0
        v <<= sh
        if v in WANT:
            hits.append((a, enclosing(a), v, line.rstrip()))

print(f'instructions: {n_insn}', file=sys.stderr)
print(f'=== IMMEDIATE HITS value in {sorted(WANT)}: {len(hits)} ===')
for a, fn, v, ln in hits:
    print(f'{a:#x} [{fn}] val={v} :: {ln.strip()}')
print(f'=== TABLE ADDR REFS (Msh tables): {len(table_refs)} ===')
for a, fn, ln in table_refs:
    print(f'{a:#x} [{fn}] :: {ln.strip()}')
