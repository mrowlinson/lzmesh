#!/usr/bin/env python3
"""wp_api.py own — sync lldb API: WP on addr, log (pc,x0..x5,x23) per hit. No per-hit I/O.
usage: python3 wp_api.py <addr_hex> <size> <mode> <infile> <outfile> [cap]
  mode: enc (WP at encode entry, covers enc+dec) | dec (WP at decode entry)
"""
import lldb, sys, os
def main():
    addr_arg = sys.argv[1]
    size = int(sys.argv[2])
    mode = sys.argv[3]
    infile = sys.argv[4]
    outfile = sys.argv[5]
    cap = int(sys.argv[6]) if len(sys.argv) > 6 else 50000
    D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
    P = os.path.join(D, "idx3_probe")
    lldb.SBDebugger.Initialize()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget(P)
    if not tgt.IsValid():
        print("target invalid"); return 2
    entry = "compression_encode_buffer" if mode == "enc" else "compression_decode_buffer"
    bp = tgt.BreakpointCreateByName(entry)
    li = tgt.GetLaunchInfo()
    li.SetArguments(["round", "E05", infile], True)
    li.SetWorkingDirectory(D)
    err = lldb.SBError()
    proc = tgt.Launch(li, err)
    if not err.Success():
        print(f"launch fail: {err}"); return 2
    hits = []
    wp_set = False
    wp_id = None
    iters = 0
    while True:
        iters += 1
        if iters > cap + 100:
            print("iter cap"); break
        st = proc.GetState()
        if st == lldb.eStateExited:
            code = proc.GetExitStatus()
            break
        if st != lldb.eStateStopped:
            print(f"unexpected state {st}"); break
        th = proc.GetSelectedThread()
        reason = th.GetStopReason()
        if reason == lldb.eStopReasonBreakpoint and not wp_set:
            # at entry: resolve addr (static hex or REG:xN), set WP
            if addr_arg.startswith("REG:"):
                rn = addr_arg.split(":")[1]
                fr0 = th.GetFrameAtIndex(0)
                addr = fr0.FindRegister(rn).GetValueAsUnsigned()
            else:
                addr = int(addr_arg, 16)
            werr = lldb.SBError()
            wp = tgt.WatchpointCreateByAddress(addr, size, True, False, werr)
            if not werr.Success():
                print(f"wp fail: {werr}"); return 2
            wp_id = wp.GetID()
            wp_set = True
            proc.Continue()
            continue
        elif reason == lldb.eStopReasonWatchpoint:
            fr = th.GetFrameAtIndex(0)
            pc = fr.GetPC()
            regs = {}
            for r in ["x0","x1","x2","x3","x4","x5","x23","x9","x10","x11"]:
                v = fr.FindRegister(r)
                regs[r] = v.GetValueAsUnsigned() if v.IsValid() else -1
            hits.append((pc, regs))
            if len(hits) >= cap:
                print(f"hit cap {cap}")
                proc.Kill()
                break
            proc.Continue()
            continue
        elif reason == lldb.eStopReasonBreakpoint and wp_set:
            # re-hit entry? (shouldn't for round single) just continue
            proc.Continue()
            continue
        else:
            print(f"stop reason {reason}, continuing once then break")
            # e.g., signal? break
            break
    # write hits
    with open(outfile, "w") as f:
        f.write(f"addr={addr:#x} size={size} mode={mode} file={infile} nhits={len(hits)}\n")
        for pc, regs in hits:
            f.write(f"pc={pc:#x} " + " ".join(f"{k}={v:#x}" for k, v in regs.items()) + "\n")
    # summary: distinct PCs
    from collections import Counter
    c = Counter(pc for pc, _ in hits)
    print(f"nhits={len(hits)} npcs={len(c)}")
    for pc, n in c.most_common(20):
        print(f"  pc={pc:#x} n={n}")
    lldb.SBDebugger.Terminate()
    return 0
sys.exit(main())
