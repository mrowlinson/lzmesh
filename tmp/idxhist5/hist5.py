#!/usr/bin/env python3
"""hist5.py — own SB-API hist driver. x23 counters, no per-hit I/O. Bound loops/time.
Usage: PYTHONPATH=<lldb-python> /usr/bin/python3 hist5.py <in> <sel> <enc_out> <hist_out>
File PCs from IDXHIST4.md (allowed). Slide via __TEXT load-file every run (method=hdr).
lldb on own harness only. No disassembly.
"""
import sys, os, time, collections

# File PCs (IDXHIST4.md lines 7-9, allowed)
FILE_PCS = {
    "A_c15": 0x191752688, "A_T3": 0x191752698, "A_T1": 0x1917526a4,
    "A_c7": 0x1917526b8, "A_T2": 0x1917526c8,
    "B_c15": 0x1917527d4, "B_T3": 0x1917527e4, "B_T1": 0x1917527f0,
    "B_c7": 0x191752804, "B_T2": 0x191752814,
}
MAX_HITS = 60000
TIME_BUDGET = 100.0

def main():
    if len(sys.argv) != 5:
        print("usage: hist5.py <in> <sel> <enc_out> <hist_out>", file=sys.stderr)
        return 2
    in_path, sel, enc_out, hist_out = sys.argv[1:5]
    import lldb
    d = os.path.dirname(os.path.abspath(__file__))
    probe = os.path.join(d, "idx5_probe")
    t0 = time.time()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget(probe)
    if not tgt.IsValid():
        print("target invalid", file=sys.stderr)
        return 1
    # stop at hist_ready (own marker after dlopen, lib loaded)
    bp_main = tgt.BreakpointCreateByName("hist_ready")
    if not bp_main.IsValid() or bp_main.GetNumLocations() < 1:
        print(f"ready BP invalid locs={bp_main.GetNumLocations() if bp_main.IsValid() else -1}",
              file=sys.stderr)
        return 1
    err = lldb.SBError()
    argv = [in_path, sel, enc_out]  # lldb prepends target; with-exe gives argc=5
    proc = tgt.Launch(dbg.GetListener(), argv, None, None, None, None, None, 0, False, err)
    if not err.Success():
        print(f"launch fail {err}", file=sys.stderr)
        return 1
    # expect stop at hist_ready
    st = proc.GetState()
    if st != lldb.eStateStopped:
        print(f"no ready stop state={st}", file=sys.stderr)
        try:
            proc.Kill()
        except Exception:
            pass
        return 1
    # find libcompression module + slide via __TEXT
    mod = tgt.FindModule(lldb.SBFileSpec("libcompression.dylib"))
    if not mod.IsValid():
        # try full path
        for m in tgt.module_iter():
            n = m.GetFileSpec().GetFilename()
            if n == "libcompression.dylib":
                mod = m
                break
    if not mod.IsValid():
        print("mod not found", file=sys.stderr)
        try:
            proc.Kill()
        except Exception:
            pass
        return 1
    sec = mod.FindSection("__TEXT")
    if not sec.IsValid():
        print("no __TEXT", file=sys.stderr)
        try:
            proc.Kill()
        except Exception:
            pass
        return 1
    load = sec.GetLoadAddress(tgt)
    faddr = sec.GetFileAddress()
    if load == 0xFFFFFFFFFFFFFFFF or load == 2**64 - 1:
        print(f"bad load {load:#x} file {faddr:#x}", file=sys.stderr)
        try:
            proc.Kill()
        except Exception:
            pass
        return 1
    slide = load - faddr
    # set 10 BPs
    tgt.BreakpointDelete(bp_main.GetID())
    bp_ids = {}
    locs_ok = True
    for name, fpc in FILE_PCS.items():
        rpc = fpc + slide
        bp = tgt.BreakpointCreateByAddress(rpc)
        nl = bp.GetNumLocations()
        bp_ids[bp.GetID()] = name
        if nl != 1:
            locs_ok = False
    # counters
    counts = collections.Counter()
    vals = collections.defaultdict(collections.Counter)  # site -> x23 -> n
    oob = []  # (site, x23) with x23>2**24? track
    hits = 0
    # continue loop, bound hits + time
    proc.Continue()
    while True:
        if hits >= MAX_HITS:
            break
        if time.time() - t0 > TIME_BUDGET:
            break
        st = proc.GetState()
        if st == lldb.eStateExited:
            exit_code = proc.GetExitStatus()
            break
        if st == lldb.eStateCrashed:
            exit_code = -1
            break
        if st != lldb.eStateStopped:
            # unexpected (running/detached?) — bound: break after short wait
            time.sleep(0.05)
            if time.time() - t0 > TIME_BUDGET:
                break
            continue
        th = proc.GetSelectedThread()
        reason = th.GetStopReason()
        if reason != lldb.eStopReasonBreakpoint:
            # not our BP (signal etc.) — continue, bound iterations
            proc.Continue()
            continue
        # which BP? data0 = BP id
        ndata = th.GetStopReasonDataCount()
        bid = None
        if ndata >= 1:
            bid = int(th.GetStopReasonDataAtIndex(0))
        name = bp_ids.get(bid, f"UNKNOWN-{bid}")
        # read x23, no I/O
        try:
            fr = th.GetFrameAtIndex(0)
            r = fr.FindRegister("x23")
            x23 = r.GetValueAsUnsigned() if r.IsValid() else 2**64 - 1
        except Exception:
            x23 = 2**64 - 1
        counts[name] += 1
        # bound distinct values stored (avoid blowup): cap 5000 keys per site
        if len(vals[name]) < 5000:
            vals[name][x23] += 1
        hits += 1
        proc.Continue()
    else:
        pass
    # cleanup
    try:
        if proc.GetState() not in (lldb.eStateExited, lldb.eStateCrashed):
            proc.Kill()
    except Exception:
        pass
    try:
        lldb.SBDebugger.Destroy(dbg)
    except Exception:
        pass
    wall = time.time() - t0
    # write hist_out
    with open(hist_out, "w") as f:
        f.write(f"in={in_path} sel={sel} slide={slide:#x} load={load:#x} file={faddr:#x}\n")
        f.write(f"locs_ok={locs_ok} hits={hits} wall={wall:.1f}s maxhits={MAX_HITS}\n")
        order = ["A_c15", "A_T3", "A_T1", "A_c7", "A_T2",
                 "B_c15", "B_T3", "B_T1", "B_c7", "B_T2"]
        for s in order:
            f.write(f"{s}={counts.get(s,0)}")
            # top values, bound 40 entries
            vc = vals.get(s, {})
            if vc:
                items = sorted(vc.items(), key=lambda kv: (-kv[1], kv[0]))[:40]
                f.write(" " + " ".join(f"{v}:{c}" for v, c in items))
            f.write("\n")
        # invariants
        a_t3 = counts.get("A_T3", 0); a_t1 = counts.get("A_T1", 0)
        a_c7 = counts.get("A_c7", 0); a_c15 = counts.get("A_c15", 0)
        a_t2 = counts.get("A_T2", 0)
        b_t3 = counts.get("B_T3", 0); b_t1 = counts.get("B_T1", 0)
        b_c7 = counts.get("B_c7", 0); b_c15 = counts.get("B_c15", 0)
        b_t2 = counts.get("B_T2", 0)
        f.write(f"invA_T3eqT1eqc7={a_t3==a_t1==a_c7} invB_T3eqT1eqc7={b_t3==b_t1==b_c7} "
                f"invA_T2leT3lec15={a_t2<=a_t3<=a_c15} invB_T2leT3lec15={b_t2<=b_t3<=b_c15}\n")
        # OOB audit: T3 vals must be 1..15, T2 1..7
        def bad(site, lo, hi):
            out = []
            for v, c in vals.get(site, {}).items():
                if not (lo <= v <= hi):
                    out.append(f"{v}:{c}")
                    if len(out) >= 10:
                        break
            return out
        f.write(f"OOB_A_T3={bad('A_T3',1,15)} OOB_A_T2={bad('A_T2',1,7)} "
                f"OOB_B_T3={bad('B_T3',1,15)} OOB_B_T2={bad('B_T2',1,7)}\n")
        # zero-read check
        f.write(f"zero_A_T3={vals.get('A_T3',{}).get(0,0)} zero_A_T2={vals.get('A_T2',{}).get(0,0)} "
                f"zero_B_T3={vals.get('B_T3',{}).get(0,0)} zero_B_T2={vals.get('B_T2',{}).get(0,0)}\n")
    print(f"done {hist_out} hits={hits} locs_ok={locs_ok} wall={wall:.1f}s")
    return 0

if __name__ == "__main__":
    sys.exit(main())
