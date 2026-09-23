#!/usr/bin/env python3
"""SIMD/crypto instruction census. Own parse of own objdump. No LZMESH-doc contact."""
import re, sys, json, bisect

S = sys.argv[1]          # scratch dir
MODE = sys.argv[2]       # msh | pal
NM = sys.argv[3]; OBJ = sys.argv[4]; SEC = sys.argv[5]  # inputs (own files)
OUT = sys.argv[6]        # output prefix

FUNCS = {
 'msh': ['_msh_decode_scratch_size','_msh_decode_buffer','_MshDecoderFetchStream',
         '_msh_encode_scratch_size','_msh_encode_buffer','_MshEncoderFlush',
         '_MshEncoderAppendStream'],
 'pal': ['_pal_decode_scratch_size','_pal_decode_buffer','_PalDecoderFetchStream',
         '_pal_encode_scratch_size','_pal_encode_buffer','_PalEncoderFlush',
         '_PalEncoderAppendStream'],
}[MODE]
SHORT = {n: n.replace('_msh_','').replace('_Msh','').replace('_pal_','').replace('_Pal','') for n in FUNCS}

# ---- nm ----
syms = []  # (addr, type, name)
for line in open(NM):
    p = line.split()
    if len(p) < 3: continue
    try: a = int(p[0], 16)
    except ValueError: continue
    syms.append((a, p[1], p[2]))
syms.sort()
byname = {n: (a, t) for a, t, n in syms}
code = sorted((a, n) for a, t, n in syms if t in 'tT')
code_addrs = [a for a, n in code]
def owner(addr):
    i = bisect.bisect_right(code_addrs, addr) - 1
    return code[i][1] if i >= 0 else '?'
ranges = {}
for n in FUNCS:
    a, t = byname[n]
    i = next(i for i, s in enumerate(syms) if s[2] == n)
    na = syms[i+1][0]
    ranges[n] = (a, na, t)

# ---- sections ----
secs = {}
cur = None
for line in open(SEC):
    m = re.match(r'\s*sectname (\S+)', line)
    if m: cur = m.group(1); continue
    m = re.match(r'\s*segname (\S+)', line)
    if m and cur and cur not in secs or (m and cur):
        pass
    if cur:
        m2 = re.match(r'\s*addr (0x[0-9a-fA-F]+)', line)
        if m2: secs.setdefault(cur, {})['addr'] = int(m2.group(1), 16)
        m3 = re.match(r'\s*size (0x[0-9a-fA-F]+)', line)
        if m3 and 'addr' in secs.get(cur, {}):
            if 'size' not in secs[cur]:
                secs[cur]['size'] = int(m3.group(1), 16)
                cur = None
# secs keyed by sectname; fix up: re-parse keyed by (seg,sect)
secs2 = []
_seg = None; _cur = None; _d = {}
for _line in open(SEC):
    _m = re.match(r'\s*segname (\S+)', _line)
    if _m and not _cur:
        _seg = _m.group(1); continue
    _m = re.match(r'\s*sectname (\S+)', _line)
    if _m:
        _cur = _m.group(1); _d = {'seg': _seg}; continue
    if _cur:
        _m2 = re.match(r'\s*addr (0x[0-9a-fA-F]+)', _line)
        if _m2:
            _d['addr'] = int(_m2.group(1), 16); continue
        _m3 = re.match(r'\s*size (0x[0-9a-fA-F]+)', _line)
        if _m3 and 'addr' in _d:
            _d['size'] = int(_m3.group(1), 16)
            secs2.append((_d['seg'], _cur, _d['addr'], _d['size']))
            _cur = None
def classify(addr):
    for _seg2, _name, _a, _s in secs2:
        if _a <= addr < _a + _s:
            return f"{_seg2}.{_name}"
    return 'OTHER'
datasyms = sorted((a, n) for a, t, n in syms if t in 'sSdDbB')
data_addrs = [a for a, n in datasyms]
def datanear(addr):
    i = bisect.bisect_right(data_addrs, addr) - 1
    if i >= 0:
        _a, _n = datasyms[i]
        return f"{_n}+{addr-_a:#x}"
    return '?'

# ---- objdump ----
recs = []  # (addr, full_mnem, ops_raw)
rx = re.compile(r'^\s*([0-9a-f]+):\s+(\S+)\s*(.*?)\s*$')
for line in open(OBJ):
    m = rx.match(line)
    if not m: continue
    if m.group(2).startswith('<'): continue
    try: a = int(m.group(1), 16)
    except ValueError: continue
    recs.append((a, m.group(2), m.group(3)))
recs.sort()
print(f"parsed_insns={len(recs)}")

def base_of(m):
    return m.split('.')[0]
def ops_nocom(ops):
    return re.sub(r'\s*<[^>]*>\s*$', '', ops)

GPR = re.compile(r'\b([xw]\d+|sp|wzr|xzr)\b')
VREG = re.compile(r'\b([vV]\d+|[qdhsb]\d+)\b')
ZREG = re.compile(r'\bz\d+\b')
PREG = re.compile(r'\bp\d+\b')
HREG = re.compile(r'\bh\d+\b')

CRC = {'crc32b','crc32h','crc32w','crc32x','crc32cb','crc32ch','crc32cw','crc32cx'}
AES = {'aese','aesd','aesmc','aesimc'}
SHL_REG = {'sshl','ushl','srshl','urshl','sqrshl','uqrshl','sqshl','uqshl','srshl','urshl','sqrshl','uqrshl'}
SHL_IMM = {'shl','sshr','ushr','sra','sri','sli','sqshl','uqshl','sqshlu','sshill','ushill'}
NARROW = {'sqshrn','sqrshrn','uqshrn','uqrshrn','sqshrun','sqrshrun','sqxtn','uqxtn','sqxtun',
          'shrn','rshrn','uqrshrn','sqrshrn','xtn','sqshrn2','uqrshrn2'}
SATARITH = {'sqadd','uqadd','sqsub','uqsub','sqneg','suqadd','usqadd','sqabs','sqrdmulh','sqrdmlah','sqrdmlsh'}
WIDE = {'sshll','ushll','sxtl','uxtl','saddl','uaddl','ssubl','usubl','saddw','uaddw','ssubw','usubw',
        'smull','umull','smlal','umlal','smlsl','umlsl'}
WIDE |= {w+'2' for w in list(WIDE)}
SVE_BASE = {'ptrue','ptrues','pfalse','whilelo','whilels','whilehs','whilelt','whilele','whilegt','whilege',
            'setffr','rdffr','wrffr','rdffrs','index','adr'}
SVE_LS = re.compile(r'^(ldff1|ldnf1|ld1b|ld1h|ld1w|ld1d|st1b|st1h|st1w|st1d|ld2b|ld3b|ld4b|st2b|st3b|st4b|'
                     r'ld2h|ld3h|ld4h|st2h|st3h|st4h|ld2w|ld3w|ld4w|st2w|st3w|st4w|ld2d|ld3d|ld4d|st2d|st3d|st4d|'
                     r'gld1|gst1|prfb|prfh|prfw|prfd|incb|inch|incw|incd|decb|dech|decw|decd|sqincb|sqinch|sqincw|'
                     r'sqincd|uqincb|uqinch|uqincw|uqincd|sqdecb|sqdech|sqdecw|sqdecd|uqdecb|uqdech|uqdecw|uqdecd)')

def feature(m, ops):
    b = base_of(m); oc = ops_nocom(ops)
    feats = []
    if b in CRC: feats.append('crc32')
    if b in AES: feats.append('aes')
    if b.startswith('sha'): feats.append('sha')
    if b.startswith('sm3'): feats.append('sm3')
    if b.startswith('sm4'): feats.append('sm4')
    if b in ('eor3','bcax','xar','rax1'): feats.append('sha3idiom:'+b)
    if b in ('fmla','fmls'): feats.append('fmla/fmls')
    if b in ('sdot','udot'): feats.append('sdot/udot')
    if b in ('bfdot','bfmmla','bfcvt'): feats.append('bf16:'+b)
    if '.4h' in m or '.8h' in m or '.16h' in m or HREG.search(oc): feats.append('fp16')
    if ZREG.search(oc) or PREG.search(oc) or b in SVE_BASE or SVE_LS.match(b): feats.append('sve')
    if b in ('clz','cls'): feats.append('clz/vec' if ('v' in oc or re.search(r'\.\d+[bhsd]', m)) else 'clz/gpr')
    if b == 'cnt': feats.append('cnt/vec' if re.search(r'\bv\d+\b', oc) else 'cnt/other')
    if b == 'rbit': feats.append('rbit/vec' if re.search(r'\bv\d+\b', oc) else 'rbit/gpr')
    if b in ('pmull','pmull2'): feats.append('pmull')
    if b in SHL_REG and '#' not in oc: feats.append('shift-by-reg:'+b)
    if b in ('sqshl','uqshl','sqshlu') and '#' in oc: feats.append('shift-imm-sat:'+b)
    if b in ('shl','sshr','ushr','sri','sli','sra') : feats.append('shift-imm:'+b)
    if b in NARROW: feats.append('narrow:'+b)
    if b in SATARITH: feats.append('sat-arith:'+b)
    if b in WIDE: feats.append('widen:'+b)
    if b in ('udiv','sdiv'): feats.append('div:'+b)
    if b == 'fdiv': feats.append('fdiv')
    if b in ('tbl','tbx'): feats.append('tbl/tbx')
    return feats

def shape(m, ops):
    oc = ops_nocom(ops)
    parts = []
    # split operands top-level by commas (ignore commas inside brackets)
    ops_list, depth, cur_s = [], 0, ''
    for ch in oc:
        if ch == '[': depth += 1
        if ch == ']': depth -= 1
        if ch == ',' and depth == 0:
            ops_list.append(cur_s.strip()); cur_s = ''
        else: cur_s += ch
    if cur_s.strip(): ops_list.append(cur_s.strip())
    for o in ops_list:
        if ZREG.search(o): parts.append('Z')
        elif PREG.search(o): parts.append('P')
        elif re.match(r'^[vV]\d+$', o) or re.match(r'^[qdhsb]\d+(\.\d*[bhsdf])?$', o) or re.match(r'^[vV]\d+\.\d*[bhsdf]$', o): parts.append('V')
        elif re.match(r'^x\d+$', o) or o in ('sp','xzr'): parts.append('G64')
        elif re.match(r'^w\d+$', o) or o == 'wzr': parts.append('G32')
        elif o.startswith('#') or o.startswith('0x'): parts.append('IMM')
        elif o.startswith('['):
            if 'sp' in o: parts.append('MEM[SP+#]' if '#' in o else 'MEM[SP]')
            elif re.search(r'[xw]\d+,\s*[xw]\d+', o): parts.append('MEM[G+G]')
            elif '#' in o: parts.append('MEM[G+#]')
            else: parts.append('MEM[G]')
        elif re.match(r'^[a-z]+\d+$', o): parts.append('V?'+o)
        else: parts.append('?')
    mm = m + (' ' + ','.join(parts) if parts else '')
    return mm

# ---- per-function slices ----
slices = {n: [] for n in FUNCS}
for r in recs:
    a = r[0]
    for n, (s, e, t) in ranges.items():
        if s <= a < e:
            slices[n].append(r); break

import os
perfunc = {}
for n in FUNCS:
    sl = slices[n]
    s, e, t = ranges[n]
    inv = {}
    feats = {}
    for (a, m, o) in sl:
        inv[m] = inv.get(m, 0) + 1
        for f in feature(m, o):
            feats.setdefault(f, []).append((a, m, shape(m, o)))
    # adrp census
    adrps = []
    for i, (a, m, o) in enumerate(sl):
        if base_of(m) == 'adrp':
            oc = ops_nocom(o)
            mm2 = re.match(r'(x\d+),\s*(0x[0-9a-fA-F]+)', oc)
            page = int(mm2.group(2), 16) if mm2 else None
            reg = mm2.group(1) if mm2 else '?'
            tgt, how = page, 'page'
            if i+1 < len(sl):
                a2, m2, o2 = sl[i+1]
                oc2 = ops_nocom(o2)
                madd = re.match(r'(x\d+),\s*(x\d+),\s*#(0x[0-9a-fA-F]+|\d+)', oc2)
                if base_of(m2) == 'add' and madd and madd.group(1) == reg and madd.group(2) == reg:
                    tgt = page + int(madd.group(3), 0); how = 'add'
                else:
                    mld = re.search(r'\[' + reg + r'(,\s*#(0x[0-9a-fA-F]+|\d+))?\]', oc2)
                    if mld:
                        tgt = page + (int(mld.group(2), 0) if mld.group(2) else 0); how = 'ldr-off' if mld.group(2) else 'ldr-page'
            adrps.append((a, reg, tgt, how))
    # vector-mem touch census with reaching const-def
    regdef = {}
    vtouches = []
    for (a, m, o) in sl:
        b = base_of(m); oc = ops_nocom(o)
        w = re.match(r'(x\d+|w\d+|[vV]\d+|[qdhsb]\d+|sp),?\s*=?', oc)
        is_vecmem = (b in ('ldr','str','ldp','stp') and re.search(r'\b[qv]\d+\b', oc) and '[' in oc) or \
                    b in ('ld1','st1','ld2','st2','ld3','st3','ld4','st4','ld1r','ld2r','ld3r','ld4r')
        if is_vecmem:
            mb = re.search(r'\[(x\d+|sp)', oc)
            base = mb.group(1) if mb else '?'
            tag = regdef.get(base, ('dyn', 'entry/unknown'))
            vtouches.append((a, m, shape(m, o), base, tag))
        # update defs
        if b == 'adrp':
            mm2 = re.match(r'(x\d+),\s*(0x[0-9a-fA-F]+)', oc)
            if mm2: regdef[mm2.group(1)] = ('page', int(mm2.group(2), 16))
        elif b == 'add':
            madd = re.match(r'(x\d+),\s*(x\d+),\s*#(0x[0-9a-fA-F]+|\d+)', oc)
            if madd and madd.group(1) == madd.group(2) and isinstance(regdef.get(madd.group(1)), tuple) and regdef[madd.group(1)][0] == 'page':
                regdef[madd.group(1)] = ('const', regdef[madd.group(1)][1] + int(madd.group(3), 0))
            elif madd and madd.group(1) == madd.group(2) and isinstance(regdef.get(madd.group(1)), tuple) and regdef[madd.group(1)][0] == 'const':
                pass
            elif w: regdef[w.group(1)] = ('dyn', b)
        elif w and b not in ('adrp',):
            # any other write kills const-ness (loads, mov, arithmetic)
            if b in ('ldr','ldrb','ldrh','ldp','mov','movz','movk','movn','add','sub','and','orr','eor','lsl','lsr','csel','cset','adr'):
                regdef[w.group(1)] = ('dyn', b)
    perfunc[n] = {'range': (s, e), 'nins': len(sl), 'inv': inv, 'feats': feats, 'adrps': adrps, 'vt': vtouches}
    with open(f"{OUT}.slice.{SHORT[n]}.txt", 'w') as f:
        for (a, m2, o2) in sl:
            f.write(f"{a:x}:\t{m2}\t{o2}\n")

json.dump({n: {'range': [hex(v['range'][0]), hex(v['range'][1])], 'nins': v['nins'],
                  'inv': v['inv'],
                  'feats': {k: [(hex(a), m, s) for a, m, s in vv] for k, vv in v['feats'].items()},
                  'adrps': [(hex(a), r, hex(t) if t else None, h) for a, r, t, h in v['adrps']],
                  'vt': [(hex(a), m, s, b, [t[0], hex(t[1]) if isinstance(t[1], int) else t[1]]) for a, m, s, b, t in v['vt']]}
           for n, v in perfunc.items()}, open(OUT + '.perfunc.json', 'w'), indent=1)

# ---- full-text control for hunted mnemonics (exact bases + reg classes) ----
HUNTBASES = set("""crc32b crc32h crc32w crc32x crc32cb crc32ch crc32cw crc32cx
aese aesd aesmc aesimc sha1c sha1h sha1m sha1p sha256h sha256h2 sha256su0 sha256su1
sm3partw1 sm3partw2 sm3ss1 sm3tt1a sm3tt1b sm3tt2a sm3tt2b sm4e sm4ekey
eor3 bcax xar rax1 fmla fmls sdot udot bfdot bfmmla bfcvt pmull pmull2 tbl tbx
udiv sdiv fdiv clz cls cnt rbit
sshl ushl srshl urshl sqrshl uqrshl sqshl uqshl sqshlu shl sshr ushr sri sli sra
sqshrn sqrshrn uqshrn uqrshrn sqshrun sqrshrun sqxtn uqxtn sqxtun shrn rshrn
sqadd uqadd sqsub uqsub sqneg suqadd usqadd
sshll ushll sxtl uxtl saddl uaddl ssubl usubl saddw uaddw ssubw usubw
smull umull smlal umlal smlsl umlsl sshll2 ushll2 sxtl2 uxtl2 smull2 umull2 smlal2 umlal2 smlsl2 umlsl2
saddl2 uaddl2 ssubl2 usubl2 saddw2 uaddw2 ssubw2 usubw2
addv saddlv uaddlv smaxv sminv umaxv uminv fmaxv fminv faddv""".split())
MISDECODE = {0x25d2b1fec, 0x25d2d2470, 0x25d2d24a8, 0x25d2d24fc, 0x25d2d252c, 0x25d2d25b0}
MSHR = [(s, e) for s, e, t in ranges.values()]
def in_msh(a):
    return any(s <= a < e for s, e in MSHR)
from collections import Counter
ctl = {}
for (a, m, o) in recs:
    b = base_of(m); oc = ops_nocom(o)
    keys = []
    if b in HUNTBASES:
        if b in ('clz', 'cls'):
            keys.append('clz-vec' if (re.search(r'\bv\d+\b', oc) or re.search(r'\.\d+[bhsd]', m)) else 'clz-gpr')
        elif b == 'cnt':
            keys.append('cnt-vec' if re.search(r'\bv\d+\b', oc) else 'cnt-other')
        elif b == 'rbit':
            keys.append('rbit-vec' if re.search(r'\bv\d+\b', oc) else 'rbit-gpr')
        else:
            keys.append(b)
    if (ZREG.search(oc) or PREG.search(oc)) and a not in MISDECODE:
        keys.append('sve-zp present')
    if HREG.search(oc):
        keys.append('fp16-hreg:' + b)
    for k in keys:
        ctl.setdefault(k, []).append((a, owner(a)))
allkeys = sorted(set(list(HUNTBASES) + [k for k in ctl] + ['crc32*', 'aes*', 'sha*', 'sm3/sm4*',
          'eor3/bcax/xar', 'fmla/fmls', 'sdot/udot', 'bf16*', 'pmull*', 'tbl/tbx', 'sve-zp present']))
with open(OUT + '.control.txt', 'w') as f:
    f.write(f"total_parsed={len(recs)} misdecode_excluded={len(MISDECODE)}\n")
    fam = {'crc32*': [k for k in ctl if k.startswith('crc32')],
           'aes*': [k for k in ctl if k in ('aese', 'aesd', 'aesmc', 'aesimc')],
           'sha*': [k for k in ctl if k.startswith('sha')],
           'sm3/sm4*': [k for k in ctl if k.startswith('sm3') or k.startswith('sm4')],
           'eor3/bcax/xar': [k for k in ctl if k in ('eor3', 'bcax', 'xar', 'rax1')],
           'fmla/fmls': [k for k in ctl if k in ('fmla', 'fmls')],
           'sdot/udot': [k for k in ctl if k in ('sdot', 'udot')],
           'bf16*': [k for k in ctl if k.startswith('bf')],
           'pmull*': [k for k in ctl if k.startswith('pmull')],
           'tbl/tbx': [k for k in ctl if k in ('tbl', 'tbx')]}
    f.write("FAMILY lib_total msh_total\n")
    for g, ks in fam.items():
        tot = sum(len(ctl[k]) for k in ks)
        mh = sum(1 for k in ks for a, o in ctl[k] if in_msh(a))
        f.write(f"  {g}: lib={tot} msh={mh}\n")
    for extra in ['sve-zp present', 'udiv', 'sdiv', 'fdiv', 'clz-gpr', 'clz-vec', 'cnt-vec',
                  'cnt-other', 'rbit-gpr', 'rbit-vec']:
        v = ctl.get(extra, [])
        mh = sum(1 for a, o in v if in_msh(a))
        f.write(f"  {extra}: lib={len(v)} msh={mh}\n")
    f.write("--- per-base detail ---\n")
    for k in sorted(ctl):
        v = ctl[k]
        mh = sum(1 for a, o in v if in_msh(a))
        f.write(f"{k}: n={len(v)} msh={mh}\n")
        for ow, c in Counter(o for _, o in v).most_common(14):
            f.write(f"    {c:5d} {ow}\n")
        if len(v) <= 44:
            for a, o in v: f.write(f"      {a:#x} {o}\n")

# ---- stdout summary ----
for n in FUNCS:
    v = perfunc[n]
    s, e = v['range']
    print(f"== {n} {s:#x}+{(e-s):#x} nins={v['nins']} nm_type={ranges[n][2]}")
    print(f"   inv({len(v['inv'])} distinct): " + ' '.join(f"{k}x{c}" for k, c in sorted(v['inv'].items(), key=lambda kv: -kv[1])[:70]))
    print(f"   feats: " + ('; '.join(f"{k}={len(vv)}" for k, vv in sorted(v['feats'].items())) or 'NONE-hunted'))
    for k, vv in sorted(v['feats'].items()):
        print(f"     {k}: " + ' '.join(f"{a:#x}/{m}/{sh}" for a, m, sh in vv))
    print(f"   adrp={len(v['adrps'])}:")
    for a, r, t, h in v['adrps']:
        print(f"     {a:#x} {r} -> {t:#x} [{classify(t)}] {datanear(t)} via={h}")
    print(f"   vt={len(v['vt'])}:")
    for a, m, sh, b, tag in v['vt']:
        print(f"     {a:#x} {m} {sh} base={b} tag={tag}")
print('sections:', [(sg, nm, hex(a), hex(sz)) for sg, nm, a, sz in secs2])
nt = [a for a, m, o in recs if not (0x25d29f640 <= a < 0x25d29f640 + 0x60cc4)] if MODE == 'msh' else []
print(f"outside_text={len(nt)}" + (f" e.g.{[hex(a) for a in nt[:5]]}" if nt else ""))
