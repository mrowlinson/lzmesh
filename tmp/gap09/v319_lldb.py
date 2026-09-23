"""V3-19 lldb driver (runs on `command script import`). Apple TEXT via lldb ONLY."""
import lldb, os, sys

D = os.path.dirname(os.path.abspath(__file__))
TRACE = os.path.join(D, "v319_trace.txt")
DIS = os.path.join(D, "v319_dis.txt")

def w(path, s, mode="a"):
    with open(path, mode) as f:
        f.write(s + "\n")

def dump_insns(target, addr, count, tag):
    base = lldb.SBAddress(addr, target)
    insns = target.ReadInstructions(base, count)
    w(DIS, f"=== {tag} @ {addr:#x} ({insns.GetSize()} insns) ===")
    out = []
    for i in insns:
        a = i.GetAddress().GetLoadAddress(target)
        line = f"{a:#x}: {i.GetMnemonic(target)} {i.GetOperands(target)}".rstrip()
        w(DIS, line)
        out.append(f"{i.GetMnemonic(target)} {i.GetOperands(target)}")
    return out

def func_bounds(frame):
    fn = frame.GetFunction()
    if fn and fn.IsValid():
        return (fn.GetStartAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget()),
                fn.GetEndAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget()),
                fn.GetName() or "?")
    sym = frame.GetSymbol()
    if sym and sym.IsValid():
        sa = sym.GetStartAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget())
        ea = sym.GetEndAddress().GetLoadAddress(frame.GetThread().GetProcess().GetTarget())
        return (sa, ea, sym.GetName() or "?")
    return (0, 0, "?")

PYEXE = "/opt/homebrew/opt/python@3.14/bin/python3.14"

def run():
    open(TRACE, "w").write("")
    open(DIS, "w").write("")
    dbg = lldb.debugger
    dbg.SetAsync(False)
    target = dbg.CreateTarget(PYEXE)
    w(TRACE, f"target={PYEXE} valid={target.IsValid()}")
    bp = target.BreakpointCreateByName("compression_decode_buffer")
    w(TRACE, f"bp id={bp.GetID()} valid={bp.IsValid()} locations={bp.GetNumLocations()}")
    drv = os.path.join(D, "lldb_driver.py")
    err = lldb.SBError()
    proc = target.LaunchSimple([drv], None, D)
    w(TRACE, f"launched state={proc.GetState()} (5=stopped)")
    # advance past launch-stop to our breakpoint
    th = proc.GetSelectedThread()
    for _ in range(10):
        if proc.GetState() != lldb.eStateStopped:
            break
        if th.GetStopReason() == lldb.eStopReasonBreakpoint:
            break
        w(TRACE, f"pre-stop pc={th.GetFrameAtIndex(0).GetPC():#x} reason={th.GetStopReason()}, continuing")
        proc.Continue()
        th = proc.GetSelectedThread()
    if proc.GetState() != lldb.eStateStopped or th.GetStopReason() != lldb.eStopReasonBreakpoint:
        w(TRACE, f"FATAL: never hit bp (state={proc.GetState()} reason={th.GetStopReason()})")
        return
    fr = th.GetFrameAtIndex(0)
    start, end, name = func_bounds(fr)
    pc = fr.GetPC()
    w(TRACE, f"stop-at pc={pc:#x} func={name} bounds=[{start:#x},{end:#x})")
    dump_insns(target, start, (end - start) // 4 + 2, f"DISPATCHER {name}")
    # walk: step-over; on bl*, step-in + capture + step-out; on leaving bounds, capture landing
    seen_entries = set()
    steps = 0
    found_max_refs = []
    MAXSTEPS = 6000
    while steps < MAXSTEPS and proc.GetState() == lldb.eStateStopped:
        fr = th.GetFrameAtIndex(0)
        pc = fr.GetPC()
        if not (start <= pc < end):
            w(TRACE, f"step {steps}: LEFT dispatcher -> pc={pc:#x} depth={th.GetNumFrames()}")
            if pc not in seen_entries:
                seen_entries.add(pc)
                try:
                    txt = dump_insns(target, pc, 400, f"LANDING step={steps}")
                    for j, line in enumerate(txt):
                        if "7fffffff" in line or "2147483647" in line:
                            found_max_refs.append((pc, j, line))
                except Exception as e:
                    w(TRACE, f"landing dump failed: {e!r}")
            break
        # peek insn
        try:
            cur = target.ReadInstructions(lldb.SBAddress(pc, target), 1)
            mnem = cur[0].GetMnemonic(target) if cur.GetSize() else "?"
        except Exception:
            mnem = "?"
        if mnem in ("bl", "blr", "blraa", "blraaz", "blrab", "blrabz"):
            th.StepInto()  # into callee
            steps += 1
            if proc.GetState() != lldb.eStateStopped:
                break
            fr2 = th.GetFrameAtIndex(0)
            epc = fr2.GetPC()
            if epc not in seen_entries:
                seen_entries.add(epc)
                s2, e2, n2 = func_bounds(fr2)
                w(TRACE, f"step {steps}: CALL {mnem} -> entry={epc:#x} sym={n2} depth={th.GetNumFrames()}")
                try:
                    txt = dump_insns(target, epc, 300, f"CALLEE {n2} entry={epc:#x}")
                    for j, line in enumerate(txt):
                        if "7fffffff" in line or "2147483647" in line:
                            found_max_refs.append((epc, j, line))
                except Exception as e:
                    w(TRACE, f"callee dump failed: {e!r}")
            else:
                w(TRACE, f"step {steps}: CALL {mnem} -> repeat entry={epc:#x}, no dump")
            th.StepOut()
            steps += 1
            if proc.GetState() != lldb.eStateStopped:
                break
        else:
            th.StepInstruction(False)
            steps += 1
    w(TRACE, f"walk done steps={steps} state={proc.GetState()} callees={len(seen_entries)}")
    for (epc, j, line) in found_max_refs:
        w(TRACE, f"MAXREF entry={epc:#x} +{j}: {line}")
    if not found_max_refs:
        w(TRACE, "MAXREF: none in captured prologues")
    # let process finish
    try:
        proc.Continue()
    except Exception:
        pass
    w(TRACE, f"final state={proc.GetState()}")

run()
