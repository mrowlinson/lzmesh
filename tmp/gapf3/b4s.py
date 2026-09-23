# b4s.py - full D-A site print (1 cell). TEXT offsets only.
import lldb, collections

def go():
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    br = tgt.BreakpointCreateByName("compression_decode_buffer")
    proc = tgt.LaunchSimple(["es", "0xE05", "cells/c4-near24.bin", "cells/lldb-tmp.lz"], None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print("CELL c4s-near24 LAUNCH-FAIL"); return
    th = proc.GetSelectedThread()
    scr = th.GetFrameAtIndex(0).FindRegister("x4").GetValueAsUnsigned()
    tgt.BreakpointDelete(br.GetID())
    sites = []
    for s in range(8):
        err = lldb.SBError()
        wr = tgt.WatchAddress(scr + s * 4, 4, False, True, err)
        if not wr.IsValid() or err.Fail():
            sites.append("WFAIL"); break
        proc.Continue()
        if proc.GetState() != lldb.eStateStopped:
            tgt.DeleteWatchpoint(wr.GetID()); sites.append("NOHIT"); break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonWatchpoint:
            tgt.DeleteWatchpoint(wr.GetID()); sites.append("OTHER"); continue
        pc = th.GetFrameAtIndex(0).GetPC()
        addr = tgt.ResolveLoadAddress(pc)
        sec = addr.GetSection()
        sname = sec.GetName() if sec and sec.IsValid() else "?"
        sites.append(f"{sname}+{addr.GetOffset():#x}")
        tgt.DeleteWatchpoint(wr.GetID())
    proc.Kill()
    print(f'CELL c4s-near24 per-u32 sites: {" ".join(f"[{i}]={s}" for i, s in enumerate(sites))}')
    print("WAVE-C4S-DONE")
