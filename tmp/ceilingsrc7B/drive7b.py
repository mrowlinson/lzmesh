"""drive7b: in-lldb site finder + breakpoint setter (own patterns, own session).
Usage inside xcrun lldb (AFTER process stopped at main):
  command script import /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc7B/drive7b.py
  script drive7b.setup()
Patterns come from OUR OWN sim disasm (enc-dis7b.txt), searched in HOST __text.
"""
import lldb

P_B2 = bytes([0x08, 0x7e, 0x9e, 0x52])          # mov w8,#0xf3f0 (sim 0x35b4: 529e7e08)
P_B2FULL = bytes([0x08, 0x7e, 0x9e, 0x52, 0x69, 0xca, 0x40, 0xb9,
                  0x29, 0x79, 0x1f, 0x53])      # +ldr w9,[x19,#0xc8] +lsl w9,w9,#1
P_B0PAIR = bytes([0x09, 0x00, 0x88, 0x52, 0xe9, 0x0f, 0x01, 0xb9])  # mov w9,#0x4000(52880009); str w9,[sp,#0x10c]
P_MOVI = bytes([0x00, 0x24, 0x02, 0x0f])        # movi.2s v0,#0x40,lsl#8 (0x4000 splat)


def _text(tgt):
    for m in tgt.modules:
        if 'libcompression' in m.file.basename:
            for s in m.sections:
                if s.name == '__TEXT':
                    for i in range(s.GetNumSubSections()):
                        ss = s.GetSubSectionAtIndex(i)
                        if ss.name == '__text':
                            return ss.GetLoadAddress(tgt), ss.GetByteSize()
    return 0, 0


def _find(buf, base, needle):
    out, i = [], -1
    while True:
        i = buf.find(needle, i + 1)
        if i < 0:
            return out
        out.append(base + i)


def setup():
    dbg = lldb.debugger
    tgt = dbg.GetSelectedTarget()
    proc = tgt.GetProcess()
    base, size = _text(tgt)
    print(f"DRIVE7B host __text base={base:#x} size={size} ({size:#x})")
    err = lldb.SBError()
    mem = proc.ReadMemory(base, size, err)
    if not err.Success():
        print(f"DRIVE7B ReadMemory FAILED: {err}")
        return
    buf = bytes(mem)
    b2 = _find(buf, base, P_B2)
    b2f = _find(buf, base, P_B2FULL)
    b0 = _find(buf, base, P_B0PAIR)
    movi = _find(buf, base, P_MOVI)
    print(f"DRIVE7B P-B2(mov f3f0) hits={len(b2)} {[f'{a:#x}' for a in b2]}")
    print(f"DRIVE7B P-B2FULL(12B) hits={len(b2f)} {[f'{a:#x}' for a in b2f]}")
    print(f"DRIVE7B P-B0PAIR hits={len(b0)} {[f'{a:#x}' for a in b0]}")
    print(f"DRIVE7B P-MOVI count={len(movi)} {[f'{a:#x}' for a in movi[:16]]}")
    def disat(addr, n):
        interp = dbg.GetCommandInterpreter()
        res = lldb.SBCommandReturnObject()
        interp.HandleCommand(f"dis -s {addr:#x} -c {n}", res)
        print(res.GetOutput() or f"(dis empty err={res.GetError()})")
    # verify B2 shape: disasm at full-pattern hit
    if b2f:
        m = b2f[0]
        print(f"DRIVE7B verify B2 @ {m:#x}:")
        disat(m, 14)
        print(f"DRIVE7B raw16 @B2: {buf[m-base:m-base+16].hex(' ')}")
        print(f"DRIVE7B raw16 @B2+16: {buf[m-base+16:m-base+32].hex(' ')}")
        print(f"DRIVE7B raw16 @B2+32: {buf[m-base+32:m-base+48].hex(' ')}")
        # breakpoint AFTER csel (M+20), where w8=new, w9=2*old, [x19+0xc8]=old
        bp = tgt.BreakpointCreateByAddress(m + 20)
        print(f"DRIVE7B bpB2 id={bp.id} addr={m+20:#x} (M+20)")
    # verify B0: disasm each pair hit
    for a in b0:
        print(f"DRIVE7B verify B0 @ {a:#x}:")
        disat(a - 16, 10)
        print(f"DRIVE7B raw16 @B0: {buf[a-base:a-base+16].hex(' ')}")
    if len(b0) == 1:
        bp = tgt.BreakpointCreateByAddress(b0[0] + 4)
        print(f"DRIVE7B bpB0 id={bp.id} addr={b0[0]+4:#x} (mov+4, w9 must read 0x4000)")
    elif len(b0) > 1:
        print("DRIVE7B B0 ambiguous: no bp set, inspect disasm above")
    else:
        print("DRIVE7B B0 pair absent on host: frame layout differs; fallback: dis around UNIQUE movi")
        for a in movi:
            print(f"DRIVE7B movi-ctx @ {a:#x}:")
            disat(a - 24, 14)
            print(f"DRIVE7B raw32 @movi-16: {buf[a-base-16:a-base+16].hex(' ')}")
        for m in tgt.modules:
            if 'libcompression' in m.file.basename:
                for sym in m.symbols:
                    if sym.name == 'msh_encode_buffer':
                        ea = sym.addr.load_addr
                        print(f"DRIVE7B msh_encode_buffer load={ea:#x}")
