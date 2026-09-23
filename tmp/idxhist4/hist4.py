# hist4.py — own lldb SB-API hist driver. No sibling read. Bound loops only.
# usage: PYTHONPATH=<lldb> xcrun python3 hist4.py <probe> <alghex> <input> <mode:full|B|A> <out> [timeout_s] [hitcap]
# mode full=10 PCs, B=5 B-sites, A=5 A-sites. Index in x23. Counters in mem, write once.
import sys, os, time, collections
sys.path.insert(0, "/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python")
import lldb

FILE_PCS = {
    "A_c15": 0x191752688, "A_T3": 0x191752698, "A_T1": 0x1917526a4,
    "A_c7": 0x1917526b8, "A_T2": 0x1917526c8,
    "B_c15": 0x1917527d4, "B_T3": 0x1917527e4, "B_T1": 0x1917527f0,
    "B_c7": 0x191752804, "B_T2": 0x191752814,
}
MODES = {"full": list(FILE_PCS.keys()),
         "B": ["B_c15", "B_T3", "B_T1", "B_c7", "B_T2"],
         "A": ["A_c15", "A_T3", "A_T1", "A_c7", "A_T2"]}
INVALID = 0xFFFFFFFFFFFFFFFF

def main():
    if len(sys.argv) < 6:
        print("usage: hist4.py probe alghex input mode out [timeout] [hitcap]")
        return 2
    probe, alghex, inp, mode, out = sys.argv[1:6]
    timeout = float(sys.argv[6]) if len(sys.argv) > 6 else 240.0
    hitcap = int(sys.argv[7]) if len(sys.argv) > 7 else 100000
    names = MODES.get(mode)
    if not names:
        print("bad mode")
        return 2
    lldb.SBDebugger.Initialize()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    counts = {k: 0 for k in names}
    dists = {k: collections.Counter() for k in names}
    x23fail = 0
    slide_s = "?"
    method = "none"
    timed_out = 0
    capped = 0
    exitcode = -1
    t0 = time.monotonic()
    proc = None
    tgt = None
    try:
        tgt = dbg.CreateTarget(probe)
        if not tgt or not tgt.IsValid():
            print("target fail")
            return 1
        # break at do_round (dlopen already done in main -> lib loaded)
        bp_entry = tgt.BreakpointCreateByName("do_round")
        li = lldb.SBLaunchInfo(["round", alghex, inp])
        li.SetWorkingDirectory(os.path.dirname(os.path.abspath(probe)))
        err = lldb.SBError()
        proc = tgt.Launch(li, err)
        if not err.Success() or not proc or not proc.IsValid():
            print("launch fail: " + str(err))
            return 1
        st = proc.GetState()
        if st == lldb.eStateExited:
            exitcode = proc.GetExitStatus()
            print("early exit " + str(exitcode))
            return 0
        # lib now loaded: slide from module header
        mod = tgt.FindModule(lldb.SBFileSpec("libcompression.dylib"))
        if not mod.IsValid():
            mod = tgt.FindModule(lldb.SBFileSpec("/usr/lib/libcompression.dylib"))
        slide = None
        if mod.IsValid():
            try:
                ha = mod.GetObjectFileHeaderAddress()
                lf = ha.GetLoadAddress(tgt)
                ff = ha.GetFileAddress()
                if lf != INVALID:
                    slide = lf - ff
                    method = "hdr"
            except Exception:
                slide = None
        if slide is None and mod.IsValid():
            for i in range(min(mod.GetNumSections(), 64)):
                s = mod.GetSectionAtIndex(i)
                if s.GetName() == "__TEXT":
                    fa = s.GetFileAddress()
                    la = s.GetLoadAddress(tgt)
                    if la != INVALID:
                        slide = la - fa
                        method = "seg"
                        break
        if slide is None:
            slide = 0x4bbc000  # last resort, IDXHIST3 value
            method = "hardcode"
        slide_s = hex(slide)
        rt = {k: FILE_PCS[k] + slide for k in names}
        # set BPs
        bpid2name = {}
        for k in names:
            bp = tgt.BreakpointCreateByAddress(rt[k])
            if bp.IsValid():
                bpid2name[bp.GetID()] = k
                print("bp %s rt=%x locs=%d" % (k, rt[k], bp.GetNumLocations()))
            else:
                print("bp fail " + k)
        # drop entry bp
        tgt.BreakpointDelete(bp_entry.GetID())
        # loop
        total = 0
        iters = 0
        maxiters = hitcap + 1000
        while True:
            iters += 1
            if iters > maxiters:
                capped = 1
                break
            if time.monotonic() - t0 > timeout:
                timed_out = 1
                break
            if proc.GetState() == lldb.eStateExited:
                exitcode = proc.GetExitStatus()
                break
            err2 = proc.Continue()
            if not err2.Success():
                # continue failed; check exit
                if proc.GetState() == lldb.eStateExited:
                    exitcode = proc.GetExitStatus()
                break
            if proc.GetState() == lldb.eStateExited:
                exitcode = proc.GetExitStatus()
                break
            # stopped: find bp thread
            hit = False
            for ti in range(proc.GetNumThreads()):
                if ti > 16: break
                th = proc.GetThreadAtIndex(ti)
                if th.GetStopReason() == lldb.eStopReasonBreakpoint:
                    nb = th.GetStopReasonDataCount()
                    bname = None
                    for di in range(min(nb, 8)):
                        bid = th.GetStopReasonDataAtIndex(di)
                        if bid in bpid2name:
                            bname = bpid2name[bid]
                            break
                    if bname is None:
                        continue
                    hit = True
                    counts[bname] += 1
                    total += 1
                    try:
                        fr = th.GetFrameAtIndex(0)
                        rg = fr.FindRegister("x23")
                        if rg.IsValid():
                            v = rg.GetValueAsUnsigned()
                            dists[bname][v] += 1
                        else:
                            x23fail += 1
                    except Exception:
                        x23fail += 1
                    if total >= hitcap:
                        capped = 1
                    break
            if capped:
                break
            if not hit:
                # stop w/o bp (signal/crash/exit?)
                if proc.GetState() == lldb.eStateExited:
                    exitcode = proc.GetExitStatus()
                    break
                # unknown stop; bail to avoid spin
                print("non-bp stop state=" + str(proc.GetState()))
                break
    finally:
        el = time.monotonic() - t0
        try:
            if proc is not None and proc.IsValid() and proc.GetState() != lldb.eStateExited:
                proc.Kill()
        except Exception:
            pass
        try:
            if tgt is not None and dbg is not None:
                dbg.DeleteTarget(tgt)
        except Exception:
            pass
        try:
            lldb.SBDebugger.Destroy(dbg)
            lldb.SBDebugger.Terminate()
        except Exception:
            pass
        # write once
        try:
            with open(out, "w") as f:
                f.write("# hist4 %s %s %s %s\n" % (probe, alghex, inp, mode))
                f.write("ret=%d timeout=%d cap=%d elapsed=%.1f x23fail=%d slide=%s method=%s\n" % (
                    exitcode, timed_out, capped, el, x23fail, slide_s, method))
                for k in names:
                    f.write("%s=%d\n" % (k, counts[k]))
                for k in names:
                    dd = dists[k]
                    if dd:
                        items = sorted(dd.items())
                        # cap dist line at 200 entries
                        s = " ".join("%d:%d" % (kk, vv) for kk, vv in items[:200])
                        if len(items) > 200:
                            s += " ...+%d" % (len(items) - 200)
                        f.write("%s_dist=%s\n" % (k, s))
                    else:
                        f.write("%s_dist=\n" % k)
        except Exception as e:
            print("write fail " + str(e))
            return 1
    print("hist done ret=%d t/o=%d cap=%d el=%.1f" % (exitcode, timed_out, capped, el))
    return 0

if __name__ == "__main__":
    sys.exit(main())
