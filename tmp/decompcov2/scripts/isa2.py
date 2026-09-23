#!/usr/bin/env python3
"""isa2.py — own word-level ARM64 ISA census (decompcov2, U-DC1/U-DC2).
usage: isa2.py <machofile> <text_off> <text_size> <text_vmaddr> <outprefix> [slice:start-end,...]
slices as hex vmaddrs. emits <out>.json + <out>.txt. capstone only; no repo reads.
"""
import struct, sys, json, collections
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN); md.detail = True

def groups(mnem, opstr):
    m = mnem.lower(); g = set()
    if m.startswith('ld1') or m.startswith('st1') or m.startswith(('ld2','ld3','ld4','st2','st3','st4')): g.add('NEON_LDST')
    if m in ('tbl','tbx'): g.add('TBL')
    if m in ('bti',): g.add('BTI')
    if m in ('brk','brk#','hvc','smc','svc'): g.add('TRAP')
    if m.startswith('pac') or m.startswith('aut') or m in ('braa','braaz','brab','blraa','blraaz','blrab','retab','xpace','xpaci','xpaclri'): g.add('PAC')
    if m in ('mrs','msr','sys','sysl'): g.add('SYSREG')
    if m in ('dmb','dsb','isb','sb','ssbb','pssbb'): g.add('BARRIER')
    if m.startswith('dc ') or m.startswith('dc\t') or m.startswith('ic ') or m in ('dc','ic') or m.startswith('at '): g.add('CACHE')
    if m in ('wfi','wfe','sev','sevl','yield','nop','hint'): g.add('EVENTHINT')
    if m in ('cpyfp','cpyfm','cpyf','cpyp','cpym','cpye','sete','setm','setp'): g.add('MOPS')
    if m.startswith(('aes','sha','sm3','sm4','eor3','rax1','bcax','sm3','sm4e')): g.add('CRYPTO')
    # SVE/SME: operand-gated (z/p regs, tile regs, ptrue etc.)
    import re
    o = opstr.lower()
    toks = re.findall(r'[zxvp]\d+', o)
    has_z = any(t[0] == 'z' for t in toks)
    has_p = any(t[0] == 'p' for t in toks)
    sve_mn = {'ptrue','ptrues','pfalse','punpklo','punpkhi','rdffr','rdffrs','wrffr','setffr',
              'cntp','cntd','cntw','cnth','cntb','whilelo','whilels','whilelt','whilehs',
              'brkpa','brkpb','brkpas','brkpbs','brkn','brkall','sel','movprfx','compact',
              'splice','clasta','clastb','lastb','lasta','index','ptest','pnext'}
    sme_mn = {'smstart','smstop','zero','fmopa','fmops','smopa','smops','umopa','umops',
              'bmopa','bmops','mova','addha','addva','bfmopa','bfmops'}
    if m in sme_mn or m.startswith(('fmop','smop','umop','bmop')):
        g.add('SME')
    elif has_z or has_p or m in sve_mn:
        g.add('SVE')
    if m == 'bl': g.add('BL')
    if m == 'blr': g.add('BLR')
    if m == 'b': g.add('B')
    if m in ('adrp',): g.add('ADRP')
    if m in ('ldr',) and '#0x' in o and '[' not in o: g.add('LDRlit')
    return g

def sysreg_fields(word):
    # MRS/MSR(SI): decode per ARM ARM. returns dict or None
    # mrs: 1101010100 L(1) 1 op0(2) op1(3) CRn(4) CRm(4) op2(3) Rt(5)
    top = (word >> 24) & 0xFF
    if (word >> 21) & 0x7FF in (0b11010101000 >> 1,): pass
    if ((word >> 20) & 0xFFF) == 0xD53:  # mrs Rt, S
        op0 = (word >> 19) & 0x1; op1 = (word >> 16) & 0x7
        crn = (word >> 12) & 0xF; crm = (word >> 8) & 0xF; op2 = (word >> 5) & 0x7
        return {'dir': 'mrs', 'op0': 2 + op0, 'op1': op1, 'crn': crn, 'crm': crm, 'op2': op2}
    if ((word >> 20) & 0xFFF) == 0xD51:  # msr S, Rt
        op0 = (word >> 19) & 0x1; op1 = (word >> 16) & 0x7
        crn = (word >> 12) & 0xF; crm = (word >> 8) & 0xF; op2 = (word >> 5) & 0x7
        return {'dir': 'msr', 'op0': 2 + op0, 'op1': op1, 'crn': crn, 'crm': crm, 'op2': op2}
    return None

def main():
    f, off, size, base, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4], 0), sys.argv[5]
    slices = {}
    if len(sys.argv) > 6 and sys.argv[6]:
        for s in sys.argv[6].split(','):
            name, rng = s.split(':'); a, b = rng.split('-'); slices[name] = (int(a, 0), int(b, 0))
    b = open(f, 'rb').read()
    n = size // 4
    words = struct.unpack_from('<%dI' % n, b, off)
    res = {'file': f, 'nwords': n, 'groups': collections.Counter(), 'fails': [], 'failhist': collections.Counter(),
           'sysregs': [], 'sve_hits': [], 'sme_hits': [], 'slices': {}}
    for name in slices: res['slices'][name] = {'groups': collections.Counter(), 'fails': []}
    for i, w in enumerate(words):
        va = base + i * 4
        ins = list(md.disasm(struct.pack('<I', w), va, 1))
        in_slice = [name for name, (a, e) in slices.items() if a <= va < e]
        if not ins:
            res['fails'].append(va); res['failhist'][f'{w:#010x}'] += 1
            for name in in_slice: res['slices'][name]['fails'].append((hex(va), f'{w:#010x}'))
            continue
        mn, op = ins[0].mnemonic, ins[0].op_str
        gs = groups(mn, op)
        # drop EVENTHINT nop noise? keep.
        for g in gs:
            res['groups'][g] += 1
            for name in in_slice: res['slices'][name]['groups'][g] += 1
        if 'SVE' in gs or 'SME' in gs:
            rec = (hex(va), f'{w:#010x}', mn, op)
            (res['sme_hits'] if 'SME' in gs else res['sve_hits']).append(rec)
        if 'SYSREG' in gs:
            sf = sysreg_fields(w)
            for name in in_slice:
                res['sysregs'].append({'slice': name, 'va': hex(va), 'word': f'{w:#010x}', 'asm': f'{mn} {op}', 'fields': sf})
            if not in_slice and sf and (sf['op0'], sf['op1'], sf['crn'], sf['crm'], sf['op2']) not in [
                    (3,3,0,0,2),(3,3,13,0,4),(3,3,0,0,1)]:  # tpidr_el0, dczid_el0, ctr_el0 common
                pass
    # full-text sysreg list too (cap at 400)
    res['sysregs_full_n'] = res['groups'].get('SYSREG', 0)
    res['failhist'] = dict(res['failhist'])
    res['groups'] = dict(res['groups'])
    for name in res['slices']: res['slices'][name]['groups'] = dict(res['slices'][name]['groups'])
    json.dump(res, open(out + '.json', 'w'), indent=1)
    with open(out + '.txt', 'w') as t:
        t.write(f"file={f} nwords={n}\nGROUPS={json.dumps(res['groups'], sort_keys=True)}\n")
        t.write(f"nfail={len(res['fails'])} failhist_top={collections.Counter(res['failhist']).most_common(12)}\n")
        t.write(f"SVE_hits={len(res['sve_hits'])}\n")
        for r in res['sve_hits'][:40]: t.write(f"  SVE {r}\n")
        t.write(f"SME_hits={len(res['sme_hits'])}\n")
        for r in res['sme_hits'][:40]: t.write(f"  SME {r}\n")
        t.write(f"codec_SYSREG={len(res['sysregs'])}\n")
        for r in res['sysregs'][:120]: t.write(f"  SYS {r}\n")
        for name, s in res['slices'].items():
            t.write(f"SLICE {name} groups={json.dumps(s['groups'], sort_keys=True)} fails={s['fails'][:20]}\n")
    print(f"nwords={n} fails={len(res['fails'])} sve={len(res['sve_hits'])} sme={len(res['sme_hits'])} sys_codec={len(res['sysregs'])}")

if __name__ == '__main__':
    main()
