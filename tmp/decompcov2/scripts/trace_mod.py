"""trace_mod.py — own dispatch tracer (U-DC2). step out of dispatcher, name target."""
import lldb
D2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2"

def trace_dispatch(debugger, command, result, internal_dict):
    t = debugger.GetSelectedTarget(); th = t.process.selected_thread; f = th.GetSelectedFrame()
    start = f.GetPC()
    log = [f"entry={start:#x} {f.GetFunctionName()}"]
    for i in range(400):
        th.StepInstruction(False)
        pc = th.GetSelectedFrame().GetPC()
        ins = t.ReadInstructions(lldb.SBAddress(pc, t), 1)
        txt = f"{ins[0].GetMnemonic(t)} {ins[0].GetOperands(t)}" if ins.GetSize() else "?"
        if i % 10 == 0 or abs(pc - start) > 0x400:
            log.append(f"step{i} pc={pc:#x} {txt}")
        if abs(pc - start) > 0x400:
            log.append(f"LEFT at step{i} pc={pc:#x} {txt}")
            # resolve symbol
            so = lldb.SBAddress(pc, t).GetSymbol()
            log.append(f"sym={so.GetName() if so.IsValid() else '?'}")
            break
    open(f"{D2}/logs/dispatch-trace2.txt", "w").write("\n".join(log) + "\n")
    result.AppendMessage("\n".join(log))

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f trace_mod.trace_dispatch trace-dispatch")
