import lldb


def stepout(debugger, command, result, internal_dict):
    args = command.split()
    maxsteps = int(args[0]) if args else 60
    t = debugger.GetSelectedTarget().GetProcess().GetSelectedThread()
    fr0 = t.GetSelectedFrame()
    start = fr0.GetSymbol().GetName() if fr0.GetSymbol() else "?"
    for i in range(maxsteps):
        fr = t.GetSelectedFrame()
        pc = fr.GetPC()
        sym = fr.GetSymbol().GetName() if fr.GetSymbol() else "?"
        print(f"step {i}: pc={pc:#x} `{sym}")
        if sym != start:
            print(f"LEFT {start} at step {i} pc={pc:#x}")
            return
        t.StepInstruction(False)
    print("cap reached, still inside")


def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f stepout.stepout stepout")
