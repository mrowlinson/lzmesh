#!/usr/bin/env python3
"""q5sites.py — steady-state output sites: watch dst+4096/+32768 during decode."""
import lldb

CELL = "out/mb-alpha16-60000-0.lz"
CAP = "60000"

def run(cell=None, tag=None):
    if cell: globals()["CELL"] = cell
    if tag: globals()["TAG"] = tag
    tag = globals().get("TAG", "sites")
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("./qh5")
    tgt.BreakpointCreateByName("compression_decode_buffer")
    li = tgt.GetLaunchInfo()
    li.SetArguments(["dec", CELL, "out/sites.dec", CAP], True)
    li.SetWorkingDirectory("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder5")
    err = lldb.SBError()
    proc = tgt.Launch(li, err)
    assert err.Success(), err
    assert proc.state == lldb.eStateStopped, proc.state
    for bp in tgt.breakpoint_iter():
        tgt.BreakpointDelete(bp.id)
    fr = proc.GetSelectedThread().GetFrameAtIndex(0)
    x0 = fr.FindRegister("x0").GetValueAsUnsigned()
    ci = dbg.GetCommandInterpreter()
    res = lldb.SBCommandReturnObject()
    out = open("logs/q5-%s.log" % tag, "w")
    out.write("# dst=0x%x\n" % x0)
    for off in (4096, 32768):
        ci.HandleCommand("watchpoint set expression -w write -s 8 -- (char *)0x%x" % (x0 + off), res)
        out.write(res.GetOutput())
    # commands on all watchpoints: bt 2 + continue
    n = tgt.GetNumWatchpoints()
    for i in range(n):
        wp = tgt.GetWatchpointAtIndex(i)
        cmds = lldb.SBStringList()
        cmds.AppendString("bt 2")
        cmds.AppendString("continue")
        wp.SetCommandCallback(None) if False else None
        # use command list via HandleCommand
        ci.HandleCommand("watchpoint command add %d" % wp.GetID(), res)
    # HandleCommand interactive add won't work in batch; use one-shot loop instead:
    # delete command approach: manually continue + bt in loop
    for i in range(n):
        tgt.GetWatchpointAtIndex(i).SetEnabled(True)
    hits = []
    proc.Continue()
    while len(hits) < 60:
        st = proc.state
        if st in (lldb.eStateExited, lldb.eStateCrashed):
            out.write("# end state=%d\n" % st); break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonWatchpoint:
            proc.Continue(); continue
        fr0 = th.GetFrameAtIndex(0); fr1 = th.GetFrameAtIndex(1)
        wid = th.GetStopReasonDataAtIndex(0) if th.GetStopReasonDataCount() else -1
        pc = fr0.GetPC()
        sym = fr1.GetSymbol().GetName() if fr1.GetSymbol() else "?"
        hits.append((pc, sym, wid))
        out.write("hit pc=0x%x %s wp=%s\n" % (pc, sym, wid))
        proc.Continue()
    # distinct sites
    seen = {}
    for pc, sym, wid in hits:
        seen.setdefault(pc, []).append(wid)
    out.write("# distinct=%d\n" % len(seen))
    for pc, wids in sorted(seen.items()):
        sym = hits[0][1]
        # function-relative offset via image lookup
        ci.HandleCommand("image lookup -a 0x%x" % pc, res)
        out.write("site 0x%x wps=%s\n%s\n" % (pc, sorted(set(wids)), res.GetOutput()))
    out.close()
    print("SITES-DONE hits=%d distinct=%d" % (len(hits), len(seen)))
    lldb.SBDebugger.Destroy(dbg)
