#!/usr/bin/env python3
"""per-func coverage from disasm logs. own file.
usage: cov-parse.py <bounds.txt> <otool|llvm> <log> [out-prefix]
bounds lines: 0xADDR SIZE t NAME
otool func header: ^NAME:  insn lines: ^HEX(16) <tab> mnemonic
llvm func header: ^ADDR <NAME>:  insn lines: ^ +ADDR: BYTES... mnemonic
reports per-func insns, bytesAttributed=4*insns, size, unattributed
"""
import re, sys
bounds_p, kind, log_p = sys.argv[1], sys.argv[2], sys.argv[3]
funcs = []
for line in open(bounds_p):
    if line.startswith('#') or not line.strip():
        continue
    p = line.split()
    funcs.append((int(p[0], 16), int(p[1]), p[3]))
fr = {n: (a, s) for (a, s, n) in funcs}
cur, counts = None, {n: 0 for (_, _, n) in funcs}
first_addr, last_addr = {}, {}
for line in open(log_p, errors='replace'):
    if kind == 'otool':
        m = re.match(r'^(\S+):$', line.rstrip())
        if m:
            cur = m.group(1)
            continue
        m2 = re.match(r'^([0-9a-f]{9,16})\s+\S', line)
        if m2 and cur in counts:
            a = int(m2.group(1), 16)
            counts[cur] += 1
            fa, _ = fr[cur]
            first_addr.setdefault(cur, a)
            last_addr[cur] = a
    else:  # llvm
        m = re.match(r'^([0-9a-f]+)\s+<(\S+)>:$', line.rstrip())
        if m:
            cur = m.group(2)
            continue
        m2 = re.match(r'^\s*([0-9a-f]+):\s+[0-9a-f]{8}\s', line)
        if m2 and cur in counts:
            a = int(m2.group(1), 16)
            counts[cur] += 1
            first_addr.setdefault(cur, a)
            last_addr[cur] = a
print(f"# coverage kind={kind} log={log_p}")
tot_s = tot_a = 0
for (a, s, n) in funcs:
    c = counts[n]
    attr = 4 * c
    un = s - attr
    tot_s += s
    tot_a += attr
    fa = first_addr.get(n, 0)
    la = last_addr.get(n, 0)
    print(f"{n} addr={a:#x} size={s} insns={c} attr={attr} unattrib={un} first={fa:#x} last={la:#x}")
print(f"# FUNCS_RECOVERED={sum(1 for n in counts if counts[n] > 0)}/{len(funcs)} BYTES_ATTR={tot_a}/{tot_s} UNATTR={tot_s - tot_a}")
