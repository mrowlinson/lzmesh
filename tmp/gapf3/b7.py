# b7.py - F3: src READ-site census x8 re-arm @E05 + @E00 (finder reads?).
# Apple TEXT section-offsets + counts only. VOID-risk documented.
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
    src = th.GetFrameAtIndex(0).FindRegister("x2").GetValueAsUnsigned()
    tgt.BreakpointDelete(br.GetID())
    sites = collections.Counter()
    order = []
    for s in range(8):
        err = lldb.SBError()
        wr = tgt.WatchAddress(src + 2048 + s * 512, 8, True, False, err)
        if not wr.IsValid() or err.Fail():
            print(f"CELL {tag} WATCH-FAIL@{s} {err.GetCString()}"); break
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
    top = " ".join(f"{k[0]}+{k[1]:#x}x{c}" for k, c in sites.most_common(8))
    print(f"CELL {tag} samples={tot}/8 nsites={len(sites)} order=" +
          ",".join(f"{k[0]}+{k[1]:#x}" for k in order[:8]) + f" top={top}")

def go():
    census(0xE05, "cells/f7-take8.bin", "f3-srcread-E05")
    census(0xE00, "cells/f7-take8.bin", "f3-srcread-E00")
    print("WAVE-F3-DONE")
