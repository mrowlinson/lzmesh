#!/usr/bin/env python3
# huffcall enumeration: parse otool -tvV, attribute bl sites to enclosing named symbol.
import re, sys

DIS = 'disasm270-hc.txt'
NM = 'nm270-hc-an.txt'

# --- load code symbols ---
code = {}
for line in open(NM):
    p = line.split()
    if len(p) >= 3 and p[1] in ('t', 'T'):
        code[int(p[0], 16)] = p[2]
addrs = sorted(code)

def enclosing(a):
    lo = None
    for x in addrs:
        if x <= a:
            lo = x
        else:
            break
    return (lo, code[lo]) if lo is not None else (None, '??')

TARGETS = {
    '_HuffmanBufferDecodeWithLengths', '_HuffmanBufferDecodeIO',
    '_HuffmanBufferEncodeIO', '_HuffmanBufferEncodeWithLenghts',
    '_HuffmanCreateTreeWithCounts',
    '_readHuffmanTable', '_ReadHuffmanCode',
    '_lzx_huffman_tree_compute_lookup_from_code_len',
    '_lzx_huffman_tree_read_code',
    '_lzx_huffman_tree_update_tree_using_pre_tree_encoding',
    '_lzx_huffman_create_pre_tree',
}
MSH = {'_msh_decode_buffer', '_MshDecoderFetchStream', '_msh_decode_scratch_size',
       '_msh_encode_buffer', '_MshEncoderFlush', '_MshEncoderAppendStream',
       '_msh_encode_scratch_size'}

insns = []  # (addr, mnemonic, operands, label)
label = None
lab_re = re.compile(r'^(\S+):$')
ins_re = re.compile(r'^([0-9a-f]{16})\t(\S+)\t?(.*)$')
for line in open(DIS):
    line = line.rstrip('\n')
    m = lab_re.match(line)
    if m:
        label = m.group(1)
        continue
    m = ins_re.match(line)
    if m:
        a = int(m.group(1), 16)
        insns.append((a, m.group(2), m.group(3), label))

print(f'total insns: {len(insns)}')
idx = {a: i for i, (a, _, _, _) in enumerate(insns)}

# --- all bl sites whose symbolic target is in TARGETS ---
print('\n=== HITS: bl to TARGET set (any caller) ===')
hits = []
for (a, mn, ops, lab) in insns:
    if mn != 'bl':
        continue
    t = ops.strip().split(';')[0].strip()
    if t in TARGETS:
        ea, en = enclosing(a)
        hits.append((a, t, lab, ea, en))
        flag = '  <-- MSH-CALLER' if (lab in MSH or en in MSH) else ''
        print(f'{a:#x} -> {t}  label={lab} encl={en}@{ea:#x}{flag}')

# --- bl with numeric target resolving into TARGET fn range ---
print('\n=== HITS: bl numeric-target resolving into TARGET range ===')
tranges = {}
for name in TARGETS:
    for a, n in code.items():
        if n == name:
            i = addrs.index(a)
            nxt = addrs[i+1] if i+1 < len(addrs) else a + 0x10000
            tranges[name] = (a, nxt)
for (a, mn, ops, lab) in insns:
    if mn != 'bl':
        continue
    t = ops.strip().split(';')[0].strip()
    if t.startswith('0x'):
        ta = int(t, 16)
        for name, (s, e) in tranges.items():
            if s <= ta < e:
                ea, en = enclosing(a)
                print(f'{a:#x} -> {t} (in {name}) label={lab} encl={en}')

# --- full bl inventory inside each MSH function range ---
print('\n=== ALL bl sites inside MSH ranges ===')
mranges = {}
for a, n in code.items():
    if n in MSH:
        i = addrs.index(a)
        nxt = addrs[i+1] if i+1 < len(addrs) else a + 0x10000
        mranges[n] = (a, nxt)
for name in sorted(mranges):
    s, e = mranges[name]
    print(f'--- {name} [{s:#x},{e:#x}) size={e-s} ---')
    n = 0
    for (a, mn, ops, lab) in insns:
        if s <= a < e and mn == 'bl':
            t = ops.strip().split(';')[0].strip()
            print(f'  {a:#x} bl {t}  (label={lab})')
            n += 1
    print(f'  count={n}')

# --- ret-not-at-end signals (anonymous fn splits) inside MSH ranges ---
print('\n=== ret positions inside MSH ranges (anon-fn check) ===')
for name in sorted(mranges):
    s, e = mranges[name]
    rets = [a for (a, mn, ops, lab) in insns if s <= a < e and mn == 'ret']
    print(f'{name}: {len(rets)} rets: ' + ' '.join(f'{a:#x}' for a in rets[:20]))

# --- dump windows around MSH->TARGET hits ---
for (a, t, lab, ea, en) in hits:
    if lab in MSH or en in MSH:
        i = idx[a]
        lo, hi = max(0, i-40), min(len(insns), i+6)
        fn = f"site-{a:09x}-{t.lstrip('_')}.txt"
        with open(fn, 'w') as f:
            f.write(f'# bl site {a:#x} -> {t}  label={lab} encl={en}@{ea:#x}\n')
            for j in range(lo, hi):
                ia, mn, ops, lb = insns[j]
                mark = '>>>' if ia == a else '   '
                f.write(f'{mark} {ia:#x}\t{mn}\t{ops}\n')
        print(f'wrote {fn}')
