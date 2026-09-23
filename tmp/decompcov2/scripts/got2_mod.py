"""got2_mod.py — own external-BL resolver (U-DC2). decode BL live, lookup target sym."""
import lldb, struct
D2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2"
CALLERS = [0x191751E40, 0x191752A24, 0x191752AC0, 0x191752CEC, 0x191755214]

def res_ext(debugger, command, result, internal_dict):
    t = debugger.GetSelectedTarget()
    mod = next((m for m in t.modules if "libcompression" in m.file.basename), None)
    slide = mod.FindSection("__TEXT").GetLoadAddress(t) - 0x191747000
    out = [f"slide={slide:#x}"]
    err = lldb.SBError()
    for c in CALLERS:
        live = c + slide
        w = struct.unpack("<I", bytes(t.process.ReadMemory(live, 4, err)))[0]
        imm = w & 0x3FFFFFF
        if imm & 0x2000000: imm -= 0x4000000
        tgt = live + imm * 4  # A64 BL: rel to insn addr
        addr = lldb.SBAddress(tgt, t)
        sym = addr.GetSymbol()
        sec = addr.GetSection()
        out.append(f"caller_unslid={c:#x} word={w:#010x} tgt_live={tgt:#x} "
                   f"sec={sec.GetName() if sec.IsValid() else '?'} sym={sym.GetName() if sym.IsValid() else '?'}")
        # follow one stub hop: disassemble target, if branch stub read next
        ins = t.ReadInstructions(addr, 4)
        for i in range(ins.GetSize()):
            ii = ins[i]
            out.append(f"    +{i*4}: {ii.GetMnemonic(t)} {ii.GetOperands(t)}")
    open(f"{D2}/logs/got2.txt", "w").write("\n".join(out) + "\n")
    result.AppendMessage("\n".join(out))

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f got2_mod.res_ext res-ext")
