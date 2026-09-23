import lldb
# params patched per-cell via sed: LEVEL SIZE CHECK_OFF GATE_OFF
LEVEL = 5
SIZE = 16201
CHECK_OFF = 2532
GATE_OFF = 1856
d = lldb.debugger
t = d.GetSelectedTarget()
p = t.GetProcess() if False else None
B0 = t.FindSymbols('msh_encode_buffer')[0].GetSymbol().GetStartAddress().GetLoadAddress(t)
rec = {'taken': 0, 'exits': [], 'gates': [], 'cut': [], 'split': [], 'final': [], 'first': None}
def regs(f, names):
    return {n: f.FindRegister(n).GetValueAsUnsigned() for n in names}
def mem32(proc, addr):
    e = lldb.SBError()
    b = proc.ReadMemory(addr, 4, e)
    return int.from_bytes(b, 'little') if e.Success() else 0
def on_check(frame, bp_loc, d):
    r = regs(frame, ['w28', 'w10', 'w9', 'w3'])
    pos, stop, p9, size = r['w28'], r['w10'], r['w9'], r['w3']
    taken = (pos < stop) and (p9 <= size)
    if rec['first'] is None:
        rec['first'] = (pos, stop, p9, size)
    if taken:
        rec['taken'] += 1
    else:
        rec['exits'].append((pos, stop, p9, size))
    return False
def on_gate(frame, bp_loc, d):
    th = frame.GetThread()
    proc = th.GetProcess()
    r = regs(frame, ['w28', 'w9', 'w8', 'w10', 'sp'])
    sp = frame.FindRegister('sp').GetValueAsUnsigned()
    tok = mem32(proc, sp + 0x98)
    lenc = mem32(proc, sp + 0x88)
    rec['gates'].append((r['w28'], r['w9'], r['w8'], r['w10'], tok, lenc))
    return False
def on_cut(frame, bp_loc, d):
    r = regs(frame, ['w9', 'w3', 'w28', 'w8'])
    rec['cut'].append((r['w9'], r['w3'], r['w28'], r['w8']))
    return False
def on_split(frame, bp_loc, d):
    r = regs(frame, ['w1', 'w8', 'w10', 'w9'])
    rec['split'].append((r['w1'], r['w8'], r['w10'], r['w9']))
    return False
def on_final(frame, bp_loc, d):
    r = regs(frame, ['x1', 'x3'])
    rec['final'].append((r['x1'], r['x3']))
    return False
def add(off, fn):
    b = t.BreakpointCreateByAddress(B0 + off)
    b.SetAutoContinue(True)
    b.SetScriptCallbackFunction('lldb_cell.on_check' if fn == 'check' else
        'lldb_cell.on_gate' if fn == 'gate' else
        'lldb_cell.on_cut' if fn == 'cut' else
        'lldb_cell.on_split' if fn == 'split' else 'lldb_cell.on_final')
    return b
add(CHECK_OFF, 'check')
add(GATE_OFF, 'gate')
add(7676, 'cut')
add(7740, 'split')
add(7804, 'final')
print('B0=0x%x level=%d size=%d' % (B0, LEVEL, SIZE), flush=True)
d.HandleCommand('process continue')
print('== L%d n=%d ==' % (LEVEL, SIZE))
print('check bp@(B0+%d): taken=%d exits=%d first(pos,stop,p9,size)=' % (CHECK_OFF, rec['taken'], len(rec['exits'])), rec['first'])
for e in rec['exits']:
    print('  exit pos=%d stop=%d p9=%d size=%d overshoot=%d tail=%d' % (e[0], e[1], e[2], e[3], e[0] - e[1] if e[0] >= e[1] else 0, e[3] - 0 if False else 0))
print('gates=%d (pos,rem,lit,stop,tok,len):' % len(rec['gates']))
for g in rec['gates'][-6:]:
    print('  ', g, 'maxcap_ok=%s' % (max(g[4], g[5]) < 0x4000))
print('cut@+7676 (p9,size,pos,lit):', rec['cut'])
print('split-end@+7740 (C,end,lit,rem,gate):', rec['split'])
print('final-end@+7804 (end,size):', rec['final'])
