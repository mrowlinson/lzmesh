#!/usr/bin/env python3
# hist6: lldb-embedded idx-history driver. import via `command script import`.
# usage inside lldb: run_hist <input> <enc_out> <selector> <hist_out> [deadline_s]
# no disassembly. regs + counts only. own harness only.
import time

PCS = {
    "A_c15": 0x191752688, "A_T3": 0x191752698, "A_T1": 0x1917526a4,
    "A_c7": 0x1917526b8, "A_T2": 0x1917526c8,
    "B_c15": 0x1917527d4, "B_T3": 0x1917527e4, "B_T1": 0x1917527f0,
    "B_c7": 0x191752804, "B_T2": 0x191752814,
}
GPRS = [f"x{i}" for i in range(29)]  # x0-x28
MAX_STOPS = 5000

def run_hist(debugger, command, result, internal_dict):
    import lldb
    args = command.split()
    if len(args) < 4:
        result.SetError("usage: run_hist <input> <enc_out> <selector> <hist_out> [deadline_s]")
        return
    inp, enc_out, sel, hist_out = args[0], args[1], args[2], args[3]
    deadline = float(args[4]) if len(args) > 4 else 120.0
    t0 = time.time()
    debugger.SetAsync(False)
    target = debugger.CreateTargetWithFileAndArch(
        "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist6/idx6_probe", "arm64")
    if not target or not target.IsValid():
        result.SetError("target create fail")
        return
    # launch stopped
    err = lldb.SBError()
    argv = [inp, enc_out, sel]
    proc = target.Launch(debugger.GetListener(), argv, None, None, None, None,
                         "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist6",
                         0, True, err)
    if not proc or not proc.IsValid() or err.Fail():
        result.AppendMessage(f"launch fail: {err.GetCString()}")
        debugger.DeleteTarget(target)
        return
    # wait for dlopen: pending name BP on encode entry, then slide
    pre = target.BreakpointCreateByName("compression_encode_buffer")
    proc.Continue()
    waited = 0
    while waited < 200:  # bound 200 stops x 0.1s
        time.sleep(0.1); waited += 1
        if time.time() - t0 > deadline:
            break
        st = proc.GetState()
        if st == lldb.eStateStopped:
            break
        if st == lldb.eStateExited:
            break
    st = proc.GetState()
    if st == lldb.eStateExited:
        result.AppendMessage("exited before encode entry")
        debugger.DeleteTarget(target)
        return
    # slide via __TEXT load-file
    slide = None; base = 0
    for m in target.modules:
        fn = m.GetFileSpec().GetFilename() or ""
        if fn == "libcompression.dylib":
            sec = m.FindSection("__TEXT")
            if sec and sec.GetLoadAddress(target) != 0xFFFFFFFFFFFFFFFF:
                slide = sec.GetLoadAddress(target) - sec.GetFileAddress()
                base = sec.GetLoadAddress(target)
            break
    target.BreakpointDelete(pre.GetID())
    if slide is None:
        result.AppendMessage("slide fail: libcompression not found")
        try: proc.Kill()
        except Exception: pass
        debugger.DeleteTarget(target)
        return
    # set BPs
    bpmap = {}  # bp_id -> name
    locs_ok = True
    for name, faddr in PCS.items():
        bp = target.BreakpointCreateByAddress(faddr + slide)
        bpmap[bp.GetID()] = name
        if bp.GetNumLocations() != 1:
            locs_ok = False
    counts = {k: 0 for k in PCS}
    c15_hits = []  # (site, regs dict, phase)
    stops = 0
    # step past entry stop
    st = proc.GetState()
    proc.Continue()
    while True:
        if time.time() - t0 > deadline:
            result.AppendMessage("deadline hit, killing")
            break
        if stops >= MAX_STOPS:
            result.AppendMessage("max stops hit, killing")
            break
        st = proc.GetState()
        if st == lldb.eStateExited:
            break
        if st != lldb.eStateStopped:
            proc.Continue()
            continue
        th = proc.GetSelectedThread()
        reason = th.GetStopReason()
        if reason == lldb.eStopReasonBreakpoint:
            stops += 1
            bid = th.GetStopReasonDataAtIndex(0)
            name = bpmap.get(bid, f"?{bid}")
            counts[name] = counts.get(name, 0) + 1
            if name in ("A_c15", "B_c15"):
                fr = th.GetFrameAtIndex(0)
                regs = {}
                for rn in GPRS:
                    v = fr.FindRegister(rn)
                    if v and v.IsValid():
                        regs[rn] = v.GetValueAsUnsigned()
                # phase via top frames
                phase = "?"
                for i in range(min(6, th.GetNumFrames())):
                    f = th.GetFrameAtIndex(i)
                    fn = (f.GetFunctionName() or "") + "|" + (f.GetSymbol().GetName() if f.GetSymbol() else "")
                    if "encode" in fn: phase = "enc"; break
                    if "decode" in fn or "Decode" in fn: phase = "dec"; break
                c15_hits.append((name, regs, phase))
            proc.Continue()
        elif reason == lldb.eStopReasonSignal:
            proc.Continue()
        else:
            proc.Continue()
            # avoid spin on unexpected stops
            stops += 1
    ec = proc.GetExitStatus() if proc.GetState() == lldb.eStateExited else -1
    try:
        if proc.IsValid() and proc.GetState() not in (lldb.eStateExited, lldb.eStateDetached):
            proc.Kill()
    except Exception:
        pass
    # write hist
    with open(hist_out, "w") as g:
        g.write(f"# slide=0x{slide:x} base=0x{base:x} locs1={int(locs_ok)} stops={stops} exit={ec}\n")
        for k in PCS: g.write(f"C {k} {counts.get(k,0)}\n")
        for site, regs, ph in c15_hits:
            rs = " ".join(f"{k}={v}" for k, v in sorted(regs.items(), key=lambda kv: int(kv[0][1:])))
            g.write(f"H {site} phase={ph} {rs}\n")
    result.AppendMessage(f"done slide=0x{slide:x} locs1={int(locs_ok)} stops={stops} exit={ec} "
                         + " ".join(f"{k}={counts.get(k,0)}" for k in PCS))
    debugger.DeleteTarget(target)

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f hist6.run_hist run_hist")
    print("hist6 loaded")
