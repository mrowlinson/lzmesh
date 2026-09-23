# b4.py - D-A sites: watch decode scratch+0 (distances[0]?) re-arm x8.
# Apple TEXT section-offsets + counts only. Two inputs: near24 (d=16),
# q-carrier (d=0 control).
import lldb, collections

def census(infile, off0, nsamp, tag):
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    if not tgt.IsValid():
        print(f"CELL {tag} TARGET-INVALID"); return
    br = tgt.BreakpointCreateByName("compression_decode_buffer")
    proc = tgt.LaunchSimple(["es", "0xE05", infile, "cells/lldb-tmp.lz"], None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print(f"CELL {tag} LAUNCH-FAIL"); return
    th = proc.GetSelectedThread()
    scr = th.GetFrameAtIndex(0).FindRegister("x4").GetValueAsUnsigned()
    tgt.BreakpointDelete(br.GetID())
    sites = collections.Counter()
    order = []
    for s in range(nsamp):
        err = lldb.SBError()
        wr = tgt.WatchAddress(scr + off0 + s * 4, 4, False, True, err)
        if not wr.IsValid() or err.Fail():
            break
        proc.Continue()
        if proc.GetState() != lldb.eStateStopped:
            tgt.DeleteWatchpoint(wr.GetID()); break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonWatchpoint:
            tgt.DeleteWatchpoint(wr.GetID()); continue
        pc = th.GetFrameAtIndex(0).GetPC()
        addr = tgt.ResolveLoadAddress(pc)
        sec = addr.GetSection()
        sname = sec.GetName() if sec and sec.IsValid() else "?"
        key = (sname, addr.GetOffset())
        sites[key] += 1
        if key not in order: order.append(key)
        tgt.DeleteWatchpoint(wr.GetID())
    proc.Kill()
    tot = sum(sites.values())
    top = " ".join(f"{k[0]}+{k[1]:#x}x{c}" for k, c in sites.most_common(6))
    print(f"CELL {tag} samples={tot}/{nsamp} nsites={len(sites)} order=" +
          ",".join(f"{k[0]}+{k[1]:#x}" for k in order[:6]) + f" top={top}")

def go():
    census("cells/c4-near24.bin", 0, 8, "c4r-scratch-near24")
    census("cells/c3-qrun.bin", 0, 8, "c4r-scratch-qrun")
    print("WAVE-C4R-DONE")
