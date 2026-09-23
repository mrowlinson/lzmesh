# hunt4.py — THE ONE hunt session. 2 launches max, <=8 stops. Regs + guard disasm.
# usage: PYTHONPATH=<lldb> xcrun python3 hunt4.py <probe>
# out: hunt_regs.log (regs at first-A + B hits), hunt_dis.log (disasm, SCRATCH ONLY, never MD)
import sys, os, time
sys.path.insert(0, "/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python")
import lldb
A_C15 = 0x191752688
B_C15 = 0x1917527d4
INVALID = 0xFFFFFFFFFFFFFFFF
REGS = ["x%d" % i for i in range(29)] + ["fp", "lr", "sp", "pc"]
def dump_regs(th, tag, fh):
    fr = th.GetFrameAtIndex(0)
    fh.write("== %s ==\n" % tag)
    for r in REGS:
        try:
            v = fr.FindRegister(r)
            fh.write("%s=%x " % (r, v.GetValueAsUnsigned() if v.IsValid() else 0xDEAD))
            if r in ("x7", "x15", "x23", "lr"): fh.write("\n")
        except Exception:
            fh.write("%s=? " % r)
    fh.write("\n")
    try:
        x23 = fr.FindRegister("x23").GetValueAsUnsigned()
        fh.write("x23_index=%d\n" % x23)
    except Exception:
        pass
def main():
    probe = sys.argv[1]
    here = os.path.dirname(os.path.abspath(probe))
    inputs = [os.path.join(here, "sweep", "per4_4096.bin"),
              os.path.join(here, "trig", "t_C64_64k.bin")]
    lldb.SBDebugger.Initialize()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    ci = dbg.GetCommandInterpreter()
    regf = open(os.path.join(here, "hunt_regs.log"), "w")
    disf = open(os.path.join(here, "hunt_dis.log"), "w")
    dis_done = False
    try:
        for inp in inputs:
            tgt = dbg.CreateTarget(probe)
            bp_entry = tgt.BreakpointCreateByName("do_round")
            li = lldb.SBLaunchInfo(["round", "0xE05", inp])
            li.SetWorkingDirectory(here)
            err = lldb.SBError()
            proc = tgt.Launch(li, err)
            if not err.Success():
                regf.write("launch fail %s\n" % inp); dbg.DeleteTarget(tgt); continue
            mod = tgt.FindModule(lldb.SBFileSpec("libcompression.dylib"))
            ha = mod.GetObjectFileHeaderAddress()
            slide = ha.GetLoadAddress(tgt) - ha.GetFileAddress()
            a_rt = A_C15 + slide; b_rt = B_C15 + slide
            regf.write("# %s slide=%x a_rt=%x b_rt=%x\n" % (inp, slide, a_rt, b_rt))
            if not dis_done:
                for tag, addr in (("A_c15", a_rt), ("B_c15", b_rt)):
                    res = lldb.SBCommandReturnObject()
                    ci.HandleCommand("disass -s 0x%x -c 40" % addr, res)
                    disf.write("== %s @%x ==\n" % (tag, addr))
                    disf.write(res.GetOutput() if res.Succeeded() else "DISFAIL\n")
                dis_done = True
            bpA = tgt.BreakpointCreateByAddress(a_rt)
            bpB = tgt.BreakpointCreateByAddress(b_rt)
            tgt.BreakpointDelete(bp_entry.GetID())
            stops = 0
            a_done = False
            t0 = time.monotonic()
            while stops < 4 and time.monotonic() - t0 < 200:
                if proc.GetState() == lldb.eStateExited: break
                proc.Continue()
                if proc.GetState() == lldb.eStateExited: break
                hit = None
                th = None
                for ti in range(min(proc.GetNumThreads(), 4)):
                    t = proc.GetThreadAtIndex(ti)
                    if t.GetStopReason() == lldb.eStopReasonBreakpoint:
                        for di in range(min(t.GetStopReasonDataCount(), 4)):
                            bid = t.GetStopReasonDataAtIndex(di)
                            if bid == bpA.GetID() and not a_done:
                                hit = "A_first"; th = t
                            elif bid == bpB.GetID():
                                hit = "B"; th = t
                        break
                if hit is None: break
                stops += 1
                dump_regs(th, "%s %s" % (os.path.basename(inp), hit), regf)
                if hit == "A_first":
                    a_done = True
                    tgt.BreakpointDelete(bpA.GetID())
                else:
                    break  # got B; done with this input
            regf.write("exit=%d stops=%d\n" % (proc.GetExitStatus() if proc.GetState() == lldb.eStateExited else -1, stops))
            try:
                if proc.GetState() != lldb.eStateExited: proc.Kill()
            except Exception: pass
            dbg.DeleteTarget(tgt)
    finally:
        regf.close(); disf.close()
        lldb.SBDebugger.Destroy(dbg); lldb.SBDebugger.Terminate()
    print("hunt done")
if __name__ == "__main__":
    main()
