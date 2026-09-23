"""V3-19b: break at LZMESH impl (dispatcher_entry+0x863C), dump prologue. lldb TEXT only."""
import lldb, os

D = os.path.dirname(os.path.abspath(__file__))
TRACE = os.path.join(D, "v319b_trace.txt")
DIS = os.path.join(D, "v319b_dis.txt")
PYEXE = "/opt/homebrew/opt/python@3.14/bin/python3.14"
IMPL_OFF = 0x463C  # 0x19630dbe0 - 0x1963095a4, measured in-run from dispatcher dump

def w(path, s, mode="a"):
    with open(path, mode) as f:
        f.write(s + "\n")

def dump(target, addr, count, tag):
    insns = target.ReadInstructions(lldb.SBAddress(addr, target), count)
    mod = lldb.SBAddress(addr, target).GetModule()
    mname = mod.GetFileSpec().GetFilename() if mod and mod.IsValid() else "?"
    w(DIS, f"=== {tag} @ {addr:#x} mod={mname} ({insns.GetSize()} insns) ===")
    for i in insns:
        a = i.GetAddress().GetLoadAddress(target)
        w(DIS, f"{a:#x}: {i.GetMnemonic(target)} {i.GetOperands(target)}".rstrip())

def run():
    open(TRACE, "w").write("")
    open(DIS, "w").write("")
    dbg = lldb.debugger
    dbg.SetAsync(False)
    target = dbg.CreateTarget(PYEXE)
    bp = target.BreakpointCreateByName("compression_decode_buffer")
    drv = os.path.join(D, "lldb_driver.py")
    proc = target.LaunchSimple([drv], None, D)
    th = proc.GetSelectedThread()
    for _ in range(10):
        if proc.GetState() != lldb.eStateStopped:
            break
        if th.GetStopReason() == lldb.eStopReasonBreakpoint:
            break
        proc.Continue()
        th = proc.GetSelectedThread()
    fr = th.GetFrameAtIndex(0)
    entry = fr.GetPC()
    w(TRACE, f"dispatcher-entry={entry:#x} x5(alg)={fr.FindRegister('x5').GetValue()}")
    impl = entry + IMPL_OFF
    w(TRACE, f"impl-bp={impl:#x}")
    bp2 = target.BreakpointCreateByAddress(impl)
    w(TRACE, f"bp2 id={bp2.GetID()} valid={bp2.IsValid()}")
    bp.SetEnabled(False)
    proc.Continue()
    th = proc.GetSelectedThread()
    if proc.GetState() == lldb.eStateStopped and th.GetStopReason() == lldb.eStopReasonBreakpoint:
        fr = th.GetFrameAtIndex(0)
        w(TRACE, f"impl-hit pc={fr.GetPC():#x} x5={fr.FindRegister('x5').GetValue()} x1(cap)={fr.FindRegister('x1').GetValue()} x3(srclen)={fr.FindRegister('x3').GetValue()}")
        dump(target, fr.GetPC(), 900, "LZMESH-IMPL")
    else:
        w(TRACE, f"FATAL: impl bp not hit (state={proc.GetState()} reason={th.GetStopReason()})")
    try:
        proc.Continue()
    except Exception:
        pass
    try:
        proc.Kill()
    except Exception:
        pass
    w(TRACE, "done")

run()
