"""dispatch_step.py — dispatcher breakpoint + step-over tracer for 03 §7.4.

Usage inside lldb:
  command script import /Users/mrowlinson/Projects/LZMESH/tmp/re/lldbdesk/dispatch_step.py
  ds <logpath> [func=compression_decode_buffer] [steps=200]
  ds_regs                        # print x0-x5 at current stop
  ds_trace <func> <logpath> [steps]  # same as ds with explicit func first

Flow (§7.4): break func, run, print x0-x5 (x0=dst x1=dst_size x2=src
x3=src_size x4=scratch x5=algorithm; expect x5=0xe05 for LZMESH), then
step-inst-over loop logging pc+symbol per step. Sync stepping (async off
during loop, restored after). Stops early on process exit/return past
start module without error.
"""
try:
    import lldb
except ImportError:
    lldb = None

import shlex


def _print_regs(frame, result=None):
    regs = {}
    for r in ("x0", "x1", "x2", "x3", "x4", "x5", "pc", "lr", "sp"):
        try:
            v = frame.FindRegister(r)
            regs[r] = v.GetValueAsUnsigned() if v and v.IsValid() else None
        except Exception:
            regs[r] = None
    lines = []
    for r in ("x0", "x1", "x2", "x3", "x4", "x5"):
        v = regs[r]
        lines.append(f"{r}={v:#x}" if v is not None else f"{r}=ERR")
    lines.append("pc={} lr={} sp={}".format(
        f"{regs['pc']:#x}" if regs["pc"] is not None else "ERR",
        f"{regs['lr']:#x}" if regs["lr"] is not None else "ERR",
        f"{regs['sp']:#x}" if regs["sp"] is not None else "ERR",
    ))
    msg = "regs: " + " ".join(lines)
    print(msg, flush=True)
    if result is not None:
        result.AppendMessage(msg)
    return regs


def cmd_ds_regs(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target or not target.IsValid():
        result.SetError("ds_regs: no target")
        return
    proc = target.GetProcess()
    if not proc or not proc.IsValid() or proc.GetState() != lldb.eStateStopped:
        result.SetError("ds_regs: no stopped process")
        return
    th = proc.GetSelectedThread()
    fr = th.GetSelectedFrame() if th else None
    if fr is None:
        result.SetError("ds_regs: no frame")
        return
    regs = _print_regs(fr, result)
    if regs.get("x5") == 0xE05:
        result.AppendMessage("x5=0xe05 (LZMESH selector)")


def _sym_of(frame, target=None):
    try:
        s = frame.GetSymbol()
        if s and s.IsValid():
            n = s.GetName()
            if target is not None:
                try:
                    base = s.GetStartAddress().GetLoadAddress(target)
                    if base != 0 and base != 2**64 - 1:
                        return f"{n}+{frame.GetPC() - base}"
                except Exception:
                    pass
            return n
    except Exception:
        pass
    try:
        fn = frame.GetFunctionName()
        if fn:
            return fn.split("(")[0]
    except Exception:
        pass
    try:
        m = frame.GetModule()
        if m and m.IsValid():
            return f"({m.GetFileSpec().GetFilename()})"
    except Exception:
        pass
    return "?"


def cmd_ds(debugger, command, result, internal_dict):
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"ds: arg parse: {e}")
        return
    if len(args) < 1:
        result.SetError("usage: ds <logpath> [func=compression_decode_buffer] [steps=200]")
        return
    logpath = args[0]
    func = args[1] if len(args) > 1 else "compression_decode_buffer"
    try:
        steps = int(args[2], 0) if len(args) > 2 else 200
    except Exception:
        result.SetError("ds: bad steps")
        return
    _run_ds(debugger, result, func, logpath, steps)


def cmd_ds_trace(debugger, command, result, internal_dict):
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"ds_trace: arg parse: {e}")
        return
    if len(args) < 2:
        result.SetError("usage: ds_trace <func> <logpath> [steps=200]")
        return
    func, logpath = args[0], args[1]
    try:
        steps = int(args[2], 0) if len(args) > 2 else 200
    except Exception:
        result.SetError("ds_trace: bad steps")
        return
    _run_ds(debugger, result, func, logpath, steps)


def _run_ds(debugger, result, func, logpath, steps):
    target = debugger.GetSelectedTarget()
    if not target or not target.IsValid():
        result.SetError("ds: no target; run `target create <exe>` first")
        return
    if steps <= 0 or steps > 100000:
        result.SetError("ds: steps out of range (1..100000)")
        return
    bp = target.BreakpointCreateByName(func)
    if not bp.IsValid() or bp.GetNumLocations() == 0:
        try:
            target.BreakpointDelete(bp.GetID())
        except Exception:
            pass
        result.SetError(f"ds: symbol unresolved: {func} (check `image lookup -rn {func}`)")
        return
    print(f"ds: bp={bp.GetID()} @ {func} ({bp.GetNumLocations()} loc), log={logpath} steps={steps}", flush=True)
    proc = target.GetProcess()
    if proc and proc.IsValid() and proc.GetState() not in (
        lldb.eStateExited, lldb.eStateCrashed, lldb.eStateInvalid, lldb.eStateUnloaded,
    ):
        # SB Continue: nested HandleCommand('continue') fails after a nested
        # run ('Command requires a current process'); SB is immune.
        cerr = proc.Continue()
        if cerr.Fail():
            result.SetError(f"ds: continue failed: {cerr.GetCString()}")
            return
    else:
        debugger.HandleCommand("run")  # nested run launches fine; only CLI continue is broken
    proc = target.GetProcess()
    if not proc or not proc.IsValid():
        result.SetError("ds: no process after run/continue")
        return
    if proc.GetState() == lldb.eStateExited:
        result.SetError(f"ds: exited before hitting {func} (code {proc.GetExitStatus()})")
        return
    th = proc.GetSelectedThread()
    fr = th.GetSelectedFrame() if th else None
    if fr is None:
        result.SetError("ds: no frame at breakpoint")
        return
    # confirm we stopped at our bp (warn only)
    try:
        stop_bp_id = th.GetStopReasonDataAtIndex(0) if th.GetStopReason() == lldb.eStopReasonBreakpoint else None
        if stop_bp_id != bp.GetID():
            print(f"ds: note: stopped at bp {stop_bp_id}, wanted {bp.GetID()} (continuing anyway)")
    except Exception:
        pass
    regs = _print_regs(fr)
    try:
        f = open(logpath, "w")
    except Exception as e:
        result.SetError(f"ds: cannot open log: {e}")
        return
    with f:
        f.write(f"# ds func={func} steps={steps} entry_pc={fr.GetPC():#x}\n")
        for r in ("x0", "x1", "x2", "x3", "x4", "x5"):
            v = regs.get(r)
            f.write(f"# {r}={v:#x}\n" if v is not None else f"# {r}=ERR\n")
        f.write("# i pc symbol\n")
        old_async = debugger.GetAsync()
        debugger.SetAsync(False)
        try:
            n = 0
            for i in range(steps):
                pc = th.GetFrameAtIndex(0).GetPC() if th.IsValid() else 0
                sym = _sym_of(th.GetFrameAtIndex(0), target) if th.IsValid() else "?"
                line = f"{i} {pc:#x} {sym}"
                f.write(line + "\n")
                if i < 5 or i % 50 == 0:
                    print(f"ds: {line}", flush=True)
                # step over one instruction
                try:
                    th.StepInstruction(True)
                except Exception as e:
                    f.write(f"# StepInstruction raised at i={i}: {e}\n")
                    print(f"ds: step raised at i={i}: {e}", flush=True)
                    break
                n = i + 1
                st = proc.GetState()
                if st == lldb.eStateExited:
                    f.write(f"# exited after {n} steps status={proc.GetExitStatus()}\n")
                    print(f"ds: exited after {n} steps", flush=True)
                    break
                if st != lldb.eStateStopped:
                    f.write(f"# unexpected state {st} after {n} steps\n")
                    print(f"ds: state {st} after {n} steps", flush=True)
                    break
                # refresh thread/frame handles after step
                try:
                    th = proc.GetSelectedThread()
                except Exception:
                    break
            # final pc line
            try:
                if proc.GetState() == lldb.eStateStopped:
                    fr2 = proc.GetSelectedThread().GetFrameAtIndex(0)
                    f.write(f"# end pc={fr2.GetPC():#x} sym={_sym_of(fr2, target)} steps_done={n}\n")
                    print(f"ds: done steps={n} end_pc={fr2.GetPC():#x} {_sym_of(fr2, target)}", flush=True)
                else:
                    f.write(f"# end state={proc.GetState()} steps_done={n}\n")
            except Exception as e:
                f.write(f"# end err: {e}\n")
        finally:
            debugger.SetAsync(old_async)
    result.AppendMessage(f"ds: wrote {logpath}")


def __lldb_init_module(debugger, internal_dict):
    for name, fn in [
        ("ds", "dispatch_step.cmd_ds"),
        ("ds_trace", "dispatch_step.cmd_ds_trace"),
        ("ds_regs", "dispatch_step.cmd_ds_regs"),
    ]:
        debugger.HandleCommand(f"command script add -f {fn} {name}")
    print("dispatch_step loaded: ds <log> [func] [steps]; ds_trace <func> <log> [steps]; ds_regs")
