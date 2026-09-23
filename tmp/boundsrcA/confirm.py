import lldb

FILE_TEXT_BASE = 0x191747000
TABLE_FILEVM = 0x1917ACC24
# cmp sites: name -> dict(cmp, dreg, breg, take, skip)
CMP = {
    'H2': {'cmp': 0x191753330, 'dreg': 'w21', 'breg': 'w9', 'take': 0x19175333c, 'skip': 0x191753504},
    'H4': {'cmp': 0x1917540c4, 'dreg': 'w26', 'breg': 'w9', 'take': 0x1917540d0, 'skip': 0x191754458},
    'H5': {'cmp': 0x1917542f0, 'dreg': 'w11', 'breg': 'w12', 'take': 0x1917543f0, 'skip': 0x191754428},
    'H6': {'cmp': 0x1917543e4, 'dreg': 'w11', 'breg': 'w13', 'take': 0x1917543f0, 'skip': 0x191754428},
}
# load sites: name -> dict(load, idxreg, feeds)
LOAD = {
    'H1': {'load': 0x19175306c, 'idx': 'w9', 'feeds': 'H2'},
    'H2': {'load': 0x191753328, 'idx': 'w9', 'feeds': 'H2'},
    'H3': {'load': 0x191753e00, 'idx': 'w9', 'feeds': 'H4'},
    'H4': {'load': 0x1917540bc, 'idx': 'w9', 'feeds': 'H4'},
    'H5': {'load': 0x1917542e8, 'idx': 'w12', 'feeds': 'H5'},
    'H6': {'load': 0x1917543dc, 'idx': 'w11', 'feeds': 'H6'},
}

ST = {'case': -1, 'setup': False, 'slide': 0, 'pending': {}, 'last': None,
      'counts': {}, 'printed3': 0}


def reg(frame, name):
    return frame.FindRegister(name).GetValueAsUnsigned()


def setup(target):
    inter = lldb.debugger.GetCommandInterpreter()
    base = None
    names = []
    for m in target.modules:
        fp = m.GetFileSpec().GetFilename()
        names.append(fp)
        if fp and 'libcompression' in fp:
            base = m.GetObjectFileHeaderAddress().GetLoadAddress(target)
            break
    assert base is not None and base != 0xFFFFFFFFFFFFFFFF, \
        'libcompression module not found among: %s' % names
    ST['slide'] = base - FILE_TEXT_BASE
    print(f'[setup] libcompression TEXT base={base:#x} slide={ST["slide"]:#x}', flush=True)
    # verify adrp decode per load site
    proc = target.GetProcess()
    err = lldb.SBError()
    for name, L in LOAD.items():
        la = L['load'] + ST['slide']
        raw = proc.ReadMemory(la - 8, 8, err)
        ok = False
        if err.Success() and len(raw) == 8:
            import struct
            adrp, add = struct.unpack('<II', raw)
            immlo = (adrp >> 29) & 3
            immhi = (adrp >> 5) & 0x7FFFF
            imm = (immhi << 2) | immlo
            if imm & 0x100000:
                imm -= 0x200000
            page = ((la - 8) & ~0xFFF) + imm * 0x1000
            aimm = (add >> 10) & 0xFFF
            if (add >> 22) & 1:
                aimm <<= 12
            ok = (page + aimm == TABLE_FILEVM + ST['slide'])
        print(f'[setup] {name} adrp->table {"PASS" if ok else "FAIL"}', flush=True)
    def arm(addr, fn):
        bp = target.BreakpointCreateByAddress(addr)
        ro2 = lldb.SBCommandReturnObject()
        # NOTE: SBBreakpoint.SetScriptCallbackFunction silently never fires in this
        # lldb build (verified); the `breakpoint command add -F` path does. Use it.
        inter.HandleCommand(
            f'breakpoint command add -s python -F confirm.{fn} {bp.GetID()}', ro2)
        if not ro2.Succeeded():
            print(f'[setup] WARN attach {fn}@{addr:#x}: {ro2.GetError()}', flush=True)
    for name, L in LOAD.items():
        arm(L['load'] + ST['slide'], 'load_cb')
    for name, C in CMP.items():
        arm(C['cmp'] + ST['slide'], 'cmp_cb')
    done = set()
    for name, C in CMP.items():
        for kind in ('take', 'skip'):
            a = C[kind] + ST['slide']
            if a in done:
                continue
            done.add(a)
            arm(a, 'edge_cb')
    print('[setup] breakpoints armed', flush=True)
    ST['setup'] = True


def mark_cb(frame, bp_loc, extra):
    d = {'case': -1}
    try:
        d['case'] = reg(frame, 'w0')
    except Exception:
        pass
    ST['case'] = d['case']
    if not ST['setup']:
        setup(frame.GetThread().GetProcess().GetTarget())
    print(f'[mark] case={ST["case"]}', flush=True)
    return False


def load_cb(frame, bp_loc, extra):
    addr = bp_loc.GetAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget())
    name = None
    for n, L in LOAD.items():
        if L['load'] + ST['slide'] == addr:
            name = n
            break
    try:
        idx = reg(frame, LOAD[name]['idx'])
    except Exception:
        return False
    ST['pending'][LOAD[name]['feeds']] = (name, idx)
    return False


def bound2idx(b):
    return {0: '0-2', 4096: 3, 65536: 4, 1048576: 5, 0x80000000: '6+'}.get(b, f'?{b}')


def cmp_cb(frame, bp_loc, extra):
    addr = bp_loc.GetAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget())
    name = None
    for n, C in CMP.items():
        if C['cmp'] + ST['slide'] == addr:
            name = n
            break
    if name is None:
        return False
    C = CMP[name]
    try:
        d = reg(frame, C['dreg'])
        b = reg(frame, C['breg'])
    except Exception:
        return False
    pend = ST['pending'].get(name, ('?', -1))
    key = (name, bound2idx(b))
    ST['counts'][key] = ST['counts'].get(key, 0) + 1
    ev = {'site': name, 'load': pend[0], 'idx': pend[1], 'd': d, 'b': b, 'case': ST['case']}
    doprint = False
    if d in (4095, 4096):
        doprint = True
    elif b == 4096 and ST['printed3'] < 6:
        ST['printed3'] += 1
        doprint = True
    ev['printed'] = doprint
    ST['last'] = ev
    if doprint:
        print(f"[cmp] case={ev['case']} {name} via-load={ev['load']} idx_minlen6={ev['idx']} "
              f"d={d} bound={b} expect={'TAKE' if d < b else 'SKIP'}", flush=True)
    return False


def edge_cb(frame, bp_loc, extra):
    last = ST['last']
    if last is None or not last.get('printed'):
        return False
    addr = bp_loc.GetAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget())
    # do not consume: take/skip addrs shared across sites; print once per event
    if last.get('edged'):
        return False
    last['edged'] = True
    kind = 'TAKE' if addr in [CMP['H2']['take'] + ST['slide'], CMP['H4']['take'] + ST['slide'],
                             CMP['H5']['take'] + ST['slide']] else 'SKIP'
    print(f"[edge] case={last['case']} {last['site']} d={last['d']} bound={last['b']} -> {kind}", flush=True)
    return False


def confirm_summary():
    print('=== COUNTS (cmp-site, idx-bucket) ===', flush=True)
    for k in sorted(ST['counts'], key=str):
        print(f'  {k}: {ST["counts"][k]}', flush=True)


# no auto-arm at import: cmd file owns bp creation + -F attach (API form never fires here)
print('[init] confirm module loaded', flush=True)
