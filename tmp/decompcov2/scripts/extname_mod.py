"""extname_mod.py — own stub-name resolver (U-DC2). break stubs, step to target, name it."""
import lldb
D2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2"
EXTS = [0x1980EC044, 0x1980EC094, 0x1980EC184, 0x1980EDF84, 0x1980EDF94]

def name_exts(debugger, command, result, internal_dict):
    t = debugger.GetSelectedTarget()
    mod = next((m for m in t.modules if "libcompression" in m.file.basename), None)
    slide = mod.FindSection("__TEXT").GetLoadAddress(t) - 0x191747000
    for e in EXTS:
        t.BreakpointCreateByAddress(e + slide)
    t.process.Continue()
    out = [f"slide={slide:#x}"]
    seen = {}
    for _ in range(60):
        th = t.process.selected_thread
        if t.process.state != lldb.eStateStopped:
            break
        pc = th.GetSelectedFrame().GetPC()
        # step add/ldr/braa
        for _ in range(3):
            th.StepInstruction(False)
        npc = th.GetSelectedFrame().GetPC()
        sym = lldb.SBAddress(npc, t).GetSymbol()
        nm = sym.GetName() if sym.IsValid() else "?"
        key = (pc - slide, npc)
        if (pc - slide) not in seen:
            seen[pc - slide] = nm
            out.append(f"stub_unslid={pc-slide:#x} -> {npc:#x} {nm}")
        t.process.Continue()
    if t.process.state == lldb.eStateStopped:
        t.process.Kill()
    open(f"{D2}/logs/extnames-{command.strip() or 'run'}.txt", "w").write("\n".join(out) + "\n")
    result.AppendMessage("\n".join(out))

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f extname_mod.name_exts name-exts")
