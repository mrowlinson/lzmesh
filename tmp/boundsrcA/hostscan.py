import struct
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
BASE = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/boundsrcA/'
b = open(BASE + 'host-out/libcompression.dylib', 'rb').read()
VBASE, FOFF, SIZE = 0x1917477c0, 0x7c0, 0x653cc
TABLE = 0x191747000 + 0x65c24
print(f'table VM guess {TABLE:#x}')
code = b[FOFF:FOFF + SIZE]
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
md.detail = False
md.skipdata = True
ins = list(md.disasm(code, VBASE))
print(f'disassembled {len(ins)} insns')
idx = {i.address: n for n, i in enumerate(ins)}

def is_cmp6(i):
    return i.mnemonic == 'cmp' and i.op_str.endswith('#6') and i.op_str.startswith('w')
def is_mov6(i):
    return i.mnemonic == 'mov' and i.op_str.endswith('#6')
def is_csel_lo(i):
    return i.mnemonic == 'csel' and i.op_str.endswith('lo')

sites = []
for n in range(len(ins) - 9):
    w = ins[n:n + 10]
    if not (is_cmp6(w[0]) and is_mov6(w[1]) and is_csel_lo(w[2])):
        continue
    # w3 adrp xB, #page
    if w[3].mnemonic != 'adrp':
        continue
    try:
        tgt = int(w[3].op_str.split(",")[1].strip().replace("#", ""), 0)
    except Exception:
        continue
    # w4 add xB, xB, #off
    if w[4].mnemonic != 'add':
        continue
    parts = [p.strip() for p in w[4].op_str.split(',')]
    if len(parts) != 3 or parts[0] != parts[1]:
        continue
    try:
        off = int(parts[2].lstrip('#'), 0)
    except Exception:
        continue
    T = tgt + off
    if T != TABLE:
        continue
    # w5 ldr wZ, [xB, wY, uxtw #2]
    if w[5].mnemonic != 'ldr' or 'uxtw' not in w[5].op_str:
        continue
    # w6 sub wD, ...
    if w[6].mnemonic != 'sub':
        continue
    # w7 cmp wD, wZ
    if w[7].mnemonic != 'cmp':
        continue
    # w8 branch
    br = w[8]
    info = {'cmp': w[7].address, 'load': w[5].address, 'dreg': w[7].op_str.split(',')[0].strip(),
            'breg': w[7].op_str.split(',')[1].strip(), 'idxreg': w[2].op_str.split(',')[0].strip(),
            'br8': f'{br.mnemonic} {br.op_str}'}
    if br.mnemonic == 'b.hs':
        info['skip'] = br.op_str
        w9 = w[9]
        info['br9'] = f'{w9.mnemonic} {w9.op_str}'
        if w9.mnemonic == 'cbz':
            info['take'] = f'fallthrough {w[9].address + 4:#x}'
    elif br.mnemonic == 'b.lo':
        info['take'] = br.op_str
        w9 = w[9]
        info['br9'] = f'{w9.mnemonic} {w9.op_str}'
        if w9.mnemonic == 'b':
            info['skip'] = w9.op_str
    sites.append((w[0].address, info))
    print(f'--- site head {w[0].address:#x} ---')
    for i in w:
        print(f'  {i.address:#x}: {i.mnemonic} {i.op_str}')
    print('  INFO:', info)
print(f'total sites: {len(sites)}')
