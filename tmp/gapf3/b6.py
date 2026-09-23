# b6.py - F2: encode-output write-site census x20 re-arm @E05 + @E09.
# Apple TEXT section-offsets + counts only.
import lldb, collections

def census(algo, infile, tag):
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    br = tgt.BreakpointCreateByName("compression_encode_buffer")
    proc = tgt.LaunchSimple(["enc", hex(algo), infile, "cells/lldb-tmp.lz"], None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print(f"CELL {tag} LAUNCH-FAIL"); return
    th = proc.GetSelectedThread()
    dst = th.GetFrameAtIndex(0).FindRegister("x0").GetValueAsUnsigned()
    tgt.BreakpointDelete(br.GetID())
    sites = collections.Counter()
    order = []
    off = 0
    for s in range(20):
        err = lldb.SBError()
        wr = tgt.WatchAddress(dst + off, 8, False, True, err)
        if not wr.IsValid() or err.Fail():
            break
        proc.Continue()
        if proc.GetState() != lldb.eStateStopped:
            tgt.DeleteWatchpoint(wr.GetID()); break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonWatchpoint:
            tgt.DeleteWatchpoint(wr.GetID()); off += 64; continue
        pc = th.GetFrameAtIndex(0).GetPC()
        addr = tgt.ResolveLoadAddress(pc)
        sec = addr.GetSection()
        sname = sec.GetName() if sec and sec.IsValid() else "?"
        key = (sname, addr.GetOffset())
        sites[key] += 1
        if key not in order: order.append(key)
        tgt.DeleteWatchpoint(wr.GetID())
        off += 64
    proc.Kill()
    tot = sum(sites.values())
    top = " ".join(f"{k[0]}+{k[1]:#x}x{c}" for k, c in sites.most_common(8))
    print(f"CELL {tag} samples={tot}/20 nsites={len(sites)} order=" +
          ",".join(f"{k[0]}+{k[1]:#x}" for k in order[:8]) + f" top={top}")

def go():
    census(0xE05, "cells/f7-take8.bin", "f2-encw-E05")
    census(0xE09, "cells/f7-take8.bin", "f2-encw-E09")
    print("WAVE-F2-DONE")
