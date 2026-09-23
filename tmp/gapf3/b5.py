# b5.py - E01 encode-side: regs + dispatch + own-scratch +0x30/+0xC0 pre/post.
# Apple TEXT section-offsets + register values + own-memory words only.
import lldb, struct

def go():
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    br = tgt.BreakpointCreateByName("compression_encode_buffer")
    proc = tgt.LaunchSimple(["state", "0xE01", "cells/e1-near24.bin", "cells/lldb-tmp.lz"],
                            None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print("CELL e1-lldb LAUNCH-FAIL"); return
    th = proc.GetSelectedThread()
    fr = th.GetFrameAtIndex(0)
    regs = {}
    for r in ("x0", "x1", "x2", "x3", "x4", "x5", "lr"):
        regs[r] = fr.FindRegister(r).GetValueAsUnsigned()
    err = lldb.SBError()
    if regs["x4"]:
        w0 = struct.unpack("<Q", bytes(proc.ReadMemory(regs["x4"] + 0x30, 8, err)))[0]
        wc = struct.unpack("<Q", bytes(proc.ReadMemory(regs["x4"] + 0xC0, 8, err)))[0]
    else:
        w0 = wc = -1
    land = None
    for _ in range(500):
        th.StepInstruction(True)
        if proc.GetState() != lldb.eStateStopped:
            break
        fr2 = th.GetFrameAtIndex(0)
        sym = fr2.GetSymbol().GetName() if fr2.GetSymbol().IsValid() else "?"
        if sym != "compression_encode_buffer":
            a = tgt.ResolveLoadAddress(fr2.GetPC())
            sec = a.GetSection()
            land = ((sec.GetName() if sec and sec.IsValid() else "?"), a.GetOffset(), sym)
            break
    # break at encode-return (caller lr), read post words
    ret = tgt.BreakpointCreateByAddress(regs["lr"])
    tgt.BreakpointDelete(br.GetID())
    proc.Continue()
    post30 = postc0 = -1
    if proc.GetState() == lldb.eStateStopped and regs["x4"]:
        e2 = lldb.SBError()
        m30 = proc.ReadMemory(regs["x4"] + 0x30, 8, e2)
        if e2.Success() and m30 and len(m30) == 8:
            post30 = struct.unpack("<Q", bytes(m30))[0]
        e3 = lldb.SBError()
        mc0 = proc.ReadMemory(regs["x4"] + 0xC0, 8, e3)
        if e3.Success() and mc0 and len(mc0) == 8:
            postc0 = struct.unpack("<Q", bytes(mc0))[0]
    proc.Kill()
    d = f"{land[0]}+{land[1]:#x} sym={land[2]}" if land else "NO-LAND"
    print(f'CELL e1-lldb x5={regs["x5"]:#x} x4={regs["x4"]:#x} x3srclen={regs["x3"]} '
          f'pre30={w0:#x} prec0={wc:#x} post30={post30:#x} postc0={postc0:#x} dispatch={d}')
    print("WAVE-E1L-DONE")
