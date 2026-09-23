# b5b.py - E01 encode-side redo: regs + ret-break post-words (1 cell).
import lldb, struct

def go():
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    br = tgt.BreakpointCreateByName("compression_encode_buffer")
    proc = tgt.LaunchSimple(["state", "0xE01", "cells/e1-near24.bin", "cells/lldb-tmp.lz"],
                            None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print("CELL e1c-lldb LAUNCH-FAIL"); return
    th = proc.GetSelectedThread()
    fr = th.GetFrameAtIndex(0)
    regs = {}
    for r in ("x4", "x5", "lr"):
        regs[r] = fr.FindRegister(r).GetValueAsUnsigned()
    ret = tgt.BreakpointCreateByAddress(regs["lr"])
    tgt.BreakpointDelete(br.GetID())
    proc.Continue()
    post30 = postc0 = -1
    hit_ret = (proc.GetState() == lldb.eStateStopped)
    if hit_ret and regs["x4"]:
        e2 = lldb.SBError()
        m30 = proc.ReadMemory(regs["x4"] + 0x30, 8, e2)
        if e2.Success() and m30 and len(m30) == 8:
            post30 = struct.unpack("<Q", bytes(m30))[0]
        e3 = lldb.SBError()
        mc0 = proc.ReadMemory(regs["x4"] + 0xC0, 8, e3)
        if e3.Success() and mc0 and len(mc0) == 8:
            postc0 = struct.unpack("<Q", bytes(mc0))[0]
    proc.Kill()
    print(f'CELL e1c-lldb x5={regs["x5"]:#x} x4={regs["x4"]:#x} hitret={int(hit_ret)} '
          f'post30={post30:#x} postc0={postc0:#x}')
    print("WAVE-E1C-DONE")
