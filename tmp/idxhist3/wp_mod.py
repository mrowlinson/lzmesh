"""wp_mod.py own — embedded lldb: WP on addr, log regs per hit. Import via lldb only."""
import lldb
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
def run(addr_arg, size, mode, infile, outfile, cap=50000):
    dbg = lldb.debugger
    dbg.SetAsync(False)
    P = D + "/idx3_probe"
    tgt = dbg.CreateTarget(P)
    if not tgt.IsValid():
        print("target invalid"); return
    entry = "compression_encode_buffer" if mode == "enc" else "compression_decode_buffer"
    bp = tgt.BreakpointCreateByName(entry)
    li = tgt.GetLaunchInfo()
    li.SetArguments(["round", "E05", infile], True)
    li.SetWorkingDirectory(D)
    err = lldb.SBError()
    proc = tgt.Launch(li, err)
    if not err.Success():
        print(f"launch fail: {err}"); return
    hits = []
    addr = None
    wp_set = False
    iters = 0
    while True:
        iters += 1
        if iters > cap + 100:
            print("iter cap"); break
        st = proc.GetState()
        if st == lldb.eStateExited:
            break
        if st != lldb.eStateStopped:
            print(f"unexpected state {st}"); break
        th = proc.GetSelectedThread()
        reason = th.GetStopReason()
        if reason == lldb.eStopReasonBreakpoint and not wp_set:
            if addr_arg.startswith("REG:"):
                rn = addr_arg.split(":")[1]
                fr0 = th.GetFrameAtIndex(0)
                addr = fr0.FindRegister(rn).GetValueAsUnsigned()
            else:
                addr = int(addr_arg, 16)
            opts = lldb.SBWatchpointOptions()
            opts.SetWatchpointTypeRead(True)
            opts.SetWatchpointTypeWrite(False)
            werr = lldb.SBError()
            wp = tgt.WatchpointCreateByAddress(addr, size, opts, werr)
            if not werr.Success():
                print(f"wp fail: {werr}"); return
            wp_set = True
            proc.Continue()
            continue
        elif reason == lldb.eStopReasonWatchpoint:
            fr = th.GetFrameAtIndex(0)
            pc = fr.GetPC()
            regs = {}
            for r in ["x0","x1","x2","x3","x4","x5","x23","x9","x10","x11","x12"]:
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
            proc.Continue()
            continue
        else:
            print(f"stop reason {reason}; break")
            break
    with open(outfile, "w") as f:
        f.write(f"addr={addr:#x} size={size} mode={mode} file={infile} nhits={len(hits)}\n" if addr is not None else f"nowp mode={mode} file={infile}\n")
        for pc, regs in hits:
            f.write(f"pc={pc:#x} " + " ".join(f"{k}={v:#x}" for k, v in regs.items()) + "\n")
    from collections import Counter
    c = Counter(pc for pc, _ in hits)
    print(f"nhits={len(hits)} npcs={len(c)}")
    for pc, n in c.most_common(20):
        print(f"  pc={pc:#x} n={n}")
