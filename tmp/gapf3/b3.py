# b3.py - lldb SB-API: output-write-site census (2 cells). Apple TEXT offsets
# only (pc/module-base), hit counts, no disassembly.
import lldb, collections

def census(watch_off, maxhits, tag):
    dbg = lldb.debugger
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("gapf3_probe")
    if not tgt.IsValid():
        print(f"CELL {tag} TARGET-INVALID"); return
    br = tgt.BreakpointCreateByName("compression_decode_buffer")
    err = lldb.SBError()
    proc = tgt.LaunchSimple(["enc", "0xE05", "cells/a1m-take.bin", "cells/lldb-tmp.lz"],
                            None, ".")
    if not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        print(f"CELL {tag} LAUNCH-FAIL state={proc.GetState() if proc.IsValid() else 'invalid'}"); return
    th = proc.GetSelectedThread()
    dst = th.GetFrameAtIndex(0).FindRegister("x0").GetValueAsUnsigned()
    mod = None
    for m in tgt.modules:
        if "libcompression" in m.file.basename:
            mod = m; break
    # continue to real decode call (probe calls decode once; first stop may be it)
    waddr = dst + watch_off
    wr = tgt.WatchAddress(waddr, 8, False, True, err)  # write-only
    if not wr.IsValid() or err.Fail():
        print(f"CELL {tag} WATCH-FAIL {err.GetCString()}"); proc.Kill(); return
    sites = collections.Counter()
    order = []
    hits = 0
    while hits < maxhits:
        proc.Continue()
        if proc.GetState() != lldb.eStateStopped:
            break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonWatchpoint:
            # breakpoint re-hit or exit; step past breakpoints
            tgt.BreakpointDelete(br.GetID())
            continue
        fr = th.GetFrameAtIndex(0)
        pc = fr.GetPC()
        lr = fr.FindRegister("lr").GetValueAsUnsigned()
        addr = tgt.ResolveLoadAddress(pc)
        sec = addr.GetSection()
        sname = sec.GetName() if sec and sec.IsValid() else "?"
        key = (sname, addr.GetOffset())
        sites[key] += 1
        if key not in order: order.append(key)
        hits += 1
    proc.Kill()
    tot = sum(sites.values())
    def fmt(k, c): return f"{k[0]}+{k[1]:#x}x{c}"
    top = " ".join(fmt(k, c) for k, c in sites.most_common(8))
    print(f"CELL {tag} watch=+{watch_off} hits={tot} nsites={len(sites)} order=" +
          ",".join(f"{k[0]}+{k[1]:#x}" for k in order[:8]) + f" top={top}")

def go():
    census(0, 60, "b3-site0")
    census(2048, 60, "b3-site2048")
    print("WAVE-B3-DONE")
