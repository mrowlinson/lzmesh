# findbps.py — e01gate lldb TEXT-only site finder + bp driver (own code).
# usage inside lldb batch: command script import ./findbps.py ; script findbps.setup("<CELLID>")
# TEXT-ONLY: reads __text section bytes of libcompression + own inferior regs. No symbol lookup,
# no const/data reads, no static tools. Patterns from E01SRC.md (allowed sibling evidence).
import lldb
import re

# host TEXT patterns (little-endian bytes of insn words from E01SRC.md)
P_S0 = bytes.fromhex('bf100071cc00005465010034bf040071')  # Enc+580 cmpw5#4,b.gt,cbz,cmpx5#1
P_L0 = bytes.fromhex('e81341b9e90741b9')                  # Enc+632 ldr,ldr (head)
P_L1 = bytes.fromhex('e8cb40b98903084be8031c2a8a4a7c78')  # Enc+6652 rep0 check head
P_T1 = bytes.fromhex('6c1340b89f212a6b0dc8ff54')          # Flush+2172 ldur,cmp,b.le
P_T2 = bytes.fromhex('1f01036b4903005468140011')          # Enc+7824 cmp,b.ls,+7832 head

OFF = {'S0': 580, 'L0': 632, 'L1': 6652, 'T1': 2172, 'T1cmp': 2176,
       'T1COMP': 2184, 'T1RAW': 388, 'Fneg1': 448, 'Fpre': 380,
       'T2cmp': 7824, 'T2RAW': 7832, 'T2keep': 7932}

HITS = {}   # bpid -> [name, count]
CELL = '?'

def _cmd(interp, s):
    res = lldb.SBCommandReturnObject()
    interp.HandleCommand(s, res)
    return (res.Succeeded(), res.GetOutput() + res.GetError())

def on_hit(frame, bp_loc, internal_dict):
    bpid = bp_loc.GetBreakpoint().GetID()
    name = HITS.get(bpid, ['?', 0])[0]
    HITS[bpid][1] += 1
    k = HITS[bpid][1]
    th = frame.GetThread()
    regs = ''
    try:
        if name == 'DISP':
            regs = 'w5=%s' % frame.FindRegister('w5').GetValue()
        elif name == 'Fpre':
            regs = 'w10=%s' % frame.FindRegister('w10').GetValue()
        elif name == 'T1cmp':
            regs = 'w12(D)=%s w10(fo)=%s' % (frame.FindRegister('w12').GetValue(),
                                             frame.FindRegister('w10').GetValue())
        elif name == 'T2cmp':
            regs = 'w8(outpos)=%s w3(n)=%s' % (frame.FindRegister('w8').GetValue(),
                                               frame.FindRegister('w3').GetValue())
    except Exception as e:
        regs = 'regerr=%r' % e
    print('HIT %s #%d %s' % (name, k, regs), flush=True)
    return False

def _findall(buf, pat):
    out = []
    i = 0
    while True:
        i = buf.find(pat, i)
        if i < 0:
            return out
        out.append(i)
        i += 1

def setup(cell):
    global CELL
    CELL = cell
    dbg = lldb.debugger
    target = dbg.GetSelectedTarget()
    proc = target.GetProcess()
    interp = dbg.GetCommandInterpreter()
    # locate libcompression module (path only, no symbol queries)
    mod = None
    for m in target.modules:
        fp = m.file.fullpath
        if fp and 'libcompression' in fp:
            mod = m
            print('MOD %s' % fp, flush=True)
            break
    if mod is None:
        print('SETUP-FAIL no libcompression module', flush=True)
        return
    ok, out = _cmd(interp, 'image dump sections libcompression.dylib')
    start = size = None
    for line in out.splitlines():
        if '__text' in line:
            m = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*-\s*(0x[0-9a-fA-F]+)', line)
            if m:
                start = int(m.group(1), 16)
                size = int(m.group(2), 16) - start
                break
    if start is None:
        print('SETUP-FAIL no __text range. dump was:\n%s' % out, flush=True)
        return
    print('TEXT start=0x%x size=%d' % (start, size), flush=True)
    err = lldb.SBError()
    buf = proc.ReadMemory(start, size, err)
    if not err.Success() or buf is None or len(buf) != size:
        print('SETUP-FAIL ReadMemory %s len=%s' % (err, None if buf is None else len(buf)), flush=True)
        return
    fS0 = _findall(buf, P_S0); fL0 = _findall(buf, P_L0); fL1 = _findall(buf, P_L1)
    fT1 = _findall(buf, P_T1); fT2 = _findall(buf, P_T2)
    print('FIND S0=%s L0=%s L1=%s T1=%s T2=%s' % (
        [hex(start+o) for o in fS0], [hex(start+o) for o in fL0],
        [hex(start+o) for o in fL1], [hex(start+o) for o in fT1],
        [hex(start+o) for o in fT2]), flush=True)
    if len(fS0) != 1 or len(fT1) != 1 or len(fT2) != 1:
        print('SETUP-FAIL pattern counts not unique; abort bp set', flush=True)
        return
    S0 = start + fS0[0]
    T1 = start + fT1[0]
    T2 = start + fT2[0]
    Enc = S0 - OFF['S0']
    Flu = T1 - OFF['T1']
    # cross-checks: computed addrs must match independent pattern finds
    checks = {
        'L0': (Enc + OFF['L0'], [start+o for o in fL0]),
        'L1': (Enc + OFF['L1'], [start+o for o in fL1]),
        'T2': (Enc + OFF['T2cmp'], [T2]),
    }
    for nm, (comp, found) in checks.items():
        print('CHECK %s computed=0x%x found=%s %s' % (
            nm, comp, [hex(a) for a in found],
            'OK' if comp in found else 'MISMATCH'), flush=True)
    addrs = {
        'DISP': S0, 'L0': Enc+OFF['L0'], 'L1': Enc+OFF['L1'],
        'Fpre': Flu+OFF['Fpre'], 'T1cmp': Flu+OFF['T1cmp'],
        'T1COMP': Flu+OFF['T1COMP'], 'T1RAW': Flu+OFF['T1RAW'],
        'Fneg1': Flu+OFF['Fneg1'], 'T2cmp': T2,
        'T2RAW': Enc+OFF['T2RAW'], 'T2keep': Enc+OFF['T2keep'],
    }
    print('BASE Enc=0x%x Flu=0x%x' % (Enc, Flu), flush=True)
    for nm, ad in addrs.items():
        bp = target.BreakpointCreateByAddress(ad)
        bp.SetAutoContinue(True)
        bp.SetScriptCallbackFunction('findbps.on_hit')
        HITS[bp.GetID()] = [nm, 0]
        print('BP %s id=%d addr=0x%x' % (nm, bp.GetID(), ad), flush=True)
    # verify disasm at 3 key sites (TEXT-only, 3 insns each)
    for nm in ('DISP', 'T1cmp', 'T2cmp'):
        ok, out = _cmd(interp, 'dis -s 0x%x -c 4' % addrs[nm])
        print('DIS %s:\n%s' % (nm, out), flush=True)

def report():
    print('REPORT cell=%s' % CELL, flush=True)
    for bpid in sorted(HITS):
        print('COUNT %s = %d' % (HITS[bpid][0], HITS[bpid][1]), flush=True)
