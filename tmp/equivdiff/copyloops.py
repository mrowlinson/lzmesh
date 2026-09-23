# copyloops.py — lldb Python: output-cursor watchpoint, distinct caller inventory.
# Usage: lldb -b -o 'command script import copyloops.py' -o 'copyloops' -- lldb_mini
import lldb

def copyloops(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        print("copyloops: no target; creating")
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    # break at decode entry to grab dst (x0)
    br = target.BreakpointCreateByName("compression_decode_buffer")
    print(f"copyloops: decode bp {br.GetNumLocations()} locs")
    process = target.LaunchSimple(None, None, None)
    if not process or process.GetState() != lldb.eStateStopped:
        print("copyloops: launch did not stop"); return
    # first stop is at decode entry (encode hits? no, only decode bp). Actually encode runs first (no bp), then decode stops.
    th = process.GetSelectedThread()
    fr = th.GetSelectedFrame()
    dst = fr.FindRegister("x0").GetValueAsUnsigned()
    dsz = fr.FindRegister("x1").GetValueAsUnsigned()
    src = fr.FindRegister("x2").GetValueAsUnsigned()
    ssz = fr.FindRegister("x3").GetValueAsUnsigned()
    alg = fr.FindRegister("x5").GetValueAsUnsigned()
    print(f"copyloops: decode entry dst=0x{dst:x} dsz={dsz} src=0x{src:x} ssz={ssz} alg=0x{alg:x}")
    # watch dst[0] 8B write
    err = lldb.SBError()
    wp = target.WatchAddress(dst, 8, False, True, err)
    if not wp.IsValid() or not err.Success():
        print(f"copyloops: watch failed: {err}"); return
    print(f"copyloops: watchpoint {wp.GetID()} on dst 0x{dst:x}")
    callers = {}
    hits = 0
    MAXHITS = 400
    # disable decode bp to avoid re-stop on 2nd decode? keep for 2nd input: re-arm watch there. Simplify: one decode only, kill after.
    br.SetEnabled(False)
    process.Continue()
    while hits < MAXHITS:
        st = process.GetState()
        if st == lldb.eStateExited:
            print("copyloops: process exited"); break
        if st != lldb.eStateStopped:
            # still running? wait
            import time; time.sleep(0.05); continue
        th = process.GetSelectedThread()
        reason = th.GetStopReason()
        if reason == lldb.eStopReasonWatchpoint:
            # caller = frame 1 pc
            if th.GetNumFrames() >= 2:
                caller_pc = th.GetFrameAtIndex(1).GetPC()
                store_pc = th.GetFrameAtIndex(0).GetPC()
            else:
                caller_pc = th.GetFrameAtIndex(0).GetPC(); store_pc = caller_pc
            callers[caller_pc] = callers.get(caller_pc, 0) + 1
            hits += 1
            if hits <= 20 or hits % 50 == 0:
                print(f"copyloops: hit {hits} store_pc=0x{store_pc:x} caller=0x{caller_pc:x}")
            process.Continue()
        elif reason == lldb.eStopReasonBreakpoint:
            print("copyloops: unexpected breakpoint, continuing")
            process.Continue()
        else:
            print(f"copyloops: stop reason {reason}, exiting loop")
            break
    print(f"copyloops: total_hits={hits} distinct_callers={len(callers)}")
    for pc, c in sorted(callers.items(), key=lambda kv: -kv[1]):
        # resolve symbol if any
        so = target.ResolveLoadAddress(pc)
        name = so.GetSymbol().GetName() if so.IsValid() and so.GetSymbol().IsValid() else "?"
        print(f"copyloops: caller 0x{pc:x} x{c} sym={name}")
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("copyloops: done")

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f copyloops.copyloops copyloops")
    print("copyloops: command installed")
