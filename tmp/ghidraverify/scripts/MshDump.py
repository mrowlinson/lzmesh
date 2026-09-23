# MshDump.py — Ghidra headless postScript (Jython, py2 syntax only)
# Dumps Msh function inventory + in-span extras + mnemonic/SIMD census to fixed path.
from ghidra.program.model.symbol import SymbolType

OUT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ghidraverify/11-ghidra-mshdump.txt'
out = open(OUT, 'w')

def w(s):
    out.write(s + '\n')
    print(s)

prog = currentProgram
fm = prog.getFunctionManager()
listing = prog.getListing()
mem = prog.getMemory()
symtab = prog.getSymbolTable()

w('PROG name=%s lang=%s compiler=%s imagebase=%s min=%s max=%s' % (
    prog.getName(), prog.getLanguageID(),
    prog.getCompilerSpec().getCompilerSpecID(),
    prog.getImageBase(), prog.getMinAddress(), prog.getMaxAddress()))

allfuncs = list(fm.getFunctions(True))
w('FUNC-TOTAL %d' % len(allfuncs))

def is_msh(name):
    return ('Msh' in name) or ('msh_' in name)

msh = [f for f in allfuncs if is_msh(f.getName())]
msh = sorted(msh, key=lambda f: f.getEntryPoint().getOffset())
w('MSH-NAMED-COUNT %d' % len(msh))

def hexbytes(instr):
    try:
        b = instr.getBytes()
        return ''.join('%02x' % (x & 0xff) for x in b)
    except Exception:
        return '?'

def count_insns(body):
    n = 0
    it = listing.getInstructions(body, True)
    while it.hasNext():
        it.next()
        n += 1
    return n

span_lo = None
span_hi = None
tot_body = 0
tot_ins = 0
for f in msh:
    e = f.getEntryPoint()
    body = f.getBody()
    nins = count_insns(body)
    nb = body.getNumAddresses()
    tot_body += nb
    tot_ins += nins
    if span_lo is None or e.getOffset() < span_lo:
        span_lo = e.getOffset()
    be = body.getMaxAddress().getOffset()
    if span_hi is None or be > span_hi:
        span_hi = be
    w('MSH-FUNC name=%s entry=%s bodybytes=%d bodymin=%s bodymax=%s insns=%d thunk=%s external=%s' % (
        f.getName(), e, nb, body.getMinAddress(), body.getMaxAddress(), nins,
        f.isThunk(), f.isExternal()))
w('MSH-TOTALS bodybytes=%d insns=%d span=%s..%s' % (tot_body, tot_ins, hex(span_lo), hex(span_hi)))

# in-span functions that are NOT Msh-named (Ghidra-only finds / splits)
w('--- IN-SPAN NON-MSH FUNCS ---')
extras = 0
for f in allfuncs:
    eo = f.getEntryPoint().getOffset()
    if span_lo <= eo <= span_hi and not is_msh(f.getName()):
        body = f.getBody()
        w('EXTRA name=%s entry=%s bodybytes=%d bodymin=%s bodymax=%s insns=%d thunk=%s' % (
            f.getName(), f.getEntryPoint(), body.getNumAddresses(),
            body.getMinAddress(), body.getMaxAddress(), count_insns(body), f.isThunk()))
        extras += 1
w('EXTRA-COUNT %d' % extras)

# Msh data symbols (tables)
w('--- MSH SYMBOLS (all types) ---')
it = symtab.getAllSymbols(True)
nsym = 0
while it.hasNext():
    s = it.next()
    if is_msh(s.getName()):
        st = s.getSymbolType()
        w('MSH-SYM name=%s addr=%s type=%s src=%s' % (s.getName(), s.getAddress(), st, s.getSource()))
        nsym += 1
w('MSH-SYM-COUNT %d' % nsym)

# mnemonic census per Msh func + vector/FP detail
VEC = ['.8b', '.16b', '.4h', '.8h', '.2s', '.4s', '.1d', '.2d', '.1q', '.2s', '.4b']
w('--- MNEMONIC CENSUS PER MSH FUNC ---')
for f in msh:
    hist = {}
    vec = []
    it2 = listing.getInstructions(f.getBody(), True)
    while it2.hasNext():
        ins = it2.next()
        m = ins.getMnemonicString().lower()
        hist[m] = hist.get(m, 0) + 1
        txt = ins.toString()
        low = txt.lower()
        isvec = False
        for v in VEC:
            if v in low:
                isvec = True
                break
        if isvec or m.startswith('f') or m in ('ld1', 'st1', 'ld2', 'st2', 'ld3', 'st3', 'ld4', 'st4',
            'mov', 'dup', 'tbl', 'tbx', 'aesd', 'aese', 'aesimc', 'aesmc', 'sha1h', 'sha256h'):
            regop = ''
            try:
                for opi in range(ins.getNumOperands()):
                    regop += ' |' + str(ins.getOpObjects(opi))
            except Exception:
                pass
            vec.append((str(ins.getAddress()), hexbytes(ins), txt, regop))
    w('CENSUS %s distinct=%d total=%d' % (f.getName(), len(hist), sum(hist.values())))
    for m in sorted(hist):
        w('  MN %s %d' % (m, hist[m]))
    w('VECDETAIL %s count=%d' % (f.getName(), len(vec)))
    for a, b, t, r in vec:
        w('  V %s %s %s%s' % (a, b, t, r))

out.close()
print('WROTE ' + OUT)
