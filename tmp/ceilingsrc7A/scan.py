import re, sys
dis = sys.argv[1]
out = sys.argv[2]
# precise imm match: #0xNNNN not followed by hex digit
pats = {
 'IMM4000': re.compile(r'#0x4000(?![0-9a-fA-F])', re.I),
 'IMM8000': re.compile(r'#0x8000(?![0-9a-fA-F])', re.I),
 'IMMF3F0': re.compile(r'#0xf3f0(?![0-9a-fA-F])', re.I),
 'DEC16384': re.compile(r'#16384(?![0-9])'),
 'DEC32768': re.compile(r'#32768(?![0-9])'),
 'DEC62448': re.compile(r'#62448(?![0-9])'),
 'SH4000': re.compile(r'#0x4,\s*lsl\s*#12', re.I),
 'SH8000': re.compile(r'#0x8,\s*lsl\s*#12', re.I),
}
lab = re.compile(r'^0*([0-9a-f]+)\s+<([^>]+)>:')
ins = re.compile(r'^([0-9a-f]+):\s+([0-9a-f]{8})\s+(.*)$')
func = '?'
n = 0
with open(dis) as f, open(out, 'w') as o:
    for line in f:
        m = lab.match(line)
        if m:
            func = m.group(2)
            continue
        m = ins.match(line)
        if not m:
            continue
        addr, code, asm = m.group(1), m.group(2), m.group(3).strip()
        # strip trailing ; comment for matching but keep for display
        asm_code = asm.split(';')[0]
        tags = [k for k, p in pats.items() if p.search(asm_code)]
        if tags:
            o.write(f"0x{addr} [{','.join(tags)}] {asm_code.strip()}  {{func: {func}}}\n")
            n += 1
print(f"sites: {n}")
