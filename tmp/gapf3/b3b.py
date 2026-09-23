# b3b.py - re-arming write-site census. Apple TEXT section-offsets + counts only.
import lldb, collections

def census(start, step, nsamp, tag):
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    if not tgt.IsValid():
        print(f"CELL {tag} TARGET-INVALID"); return
    br = tgt.BreakpointCreateByName("compression_decode_buffer")
    proc = tgt.LaunchSimple(["enc", "0xE05", "cells/a1m-take.bin", "cells/lldb-tmp.lz"],
                            None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print(f"CELL {tag} LAUNCH-FAIL"); return
    th = proc.GetSelectedThread()
    dst = th.GetFrameAtIndex(0).FindRegister("x0").GetValueAsUnsigned()
    tgt.BreakpointDelete(br.GetID())
    sites = collections.Counter()
    order = []
    off = start
    for s in range(nsamp):
        err = lldb.SBError()
        wr = tgt.WatchAddress(dst + off, 8, False, True, err)
        if not wr.IsValid() or err.Fail():
            print(f"CELL {tag} WATCH-FAIL@{off}"); break
        proc.Continue()
        if proc.GetState() != lldb.eStateStopped:
            tgt.DeleteWatchpoint(wr.GetID()); break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonWatchpoint:
            tgt.DeleteWatchpoint(wr.GetID())
            off += step
            continue
        pc = th.GetFrameAtIndex(0).GetPC()
        addr = tgt.ResolveLoadAddress(pc)
        sec = addr.GetSection()
        sname = sec.GetName() if sec and sec.IsValid() else "?"
        key = (sname, addr.GetOffset())
        sites[key] += 1
        if key not in order: order.append(key)
        tgt.DeleteWatchpoint(wr.GetID())
        off += step
    proc.Kill()
    tot = sum(sites.values())
    top = " ".join(f"{k[0]}+{k[1]:#x}x{c}" for k, c in sites.most_common(10))
    print(f"CELL {tag} samples={tot}/{nsamp} nsites={len(sites)} order=" +
          ",".join(f"{k[0]}+{k[1]:#x}" for k in order[:10]) + f" top={top}")

def go():
    census(0, 64, 60, "b3b-even")
    census(32, 64, 60, "b3b-odd")
    print("WAVE-B3B-DONE")
