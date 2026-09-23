import lldb

# args: cell label for log prefix
BPS = [
    ("msh_encode_buffer", 580, ["register read w5", "continue"], "DISP"),
    ("msh_encode_buffer", 632, ["p/x $pc", "continue"], "L0-path"),
    ("msh_encode_buffer", 6652, ["p/x $pc", "continue"], "L1-path"),
    ("MshEncoderFlush", 380, ["register read w10", "continue"], "F-pre100"),
    ("MshEncoderFlush", 2176, ["register read w12 w10", "continue"], "T1-cmp"),
    ("MshEncoderFlush", 2184, ["p/x $pc", "continue"], "T1-COMP"),
    ("MshEncoderFlush", 388, ["p/x $pc", "continue"], "T1-RAW"),
    ("MshEncoderFlush", 448, ["p/x $pc", "continue"], "F-retneg1"),
    ("msh_encode_buffer", 7824, ["register read w8 w3", "continue"], "T2-cmp"),
    ("msh_encode_buffer", 7832, ["p/x $pc", "continue"], "T2-RAW"),
    ("msh_encode_buffer", 7932, ["p/x $pc", "continue"], "T2-keep?"),
]

def main():
    tgt = lldb.debugger.GetSelectedTarget()
    mod = None
    for m in tgt.modules:
        if m.GetFileSpec().GetFilename() == "libcompression.dylib":
            mod = m
            break
    if mod is None:
        print("SETUP-FAIL no-module")
        return
    for sym, off, cmds, tag in BPS:
        found = mod.FindSymbols(sym)
        if found.GetSize() == 0:
            print(f"SETUP-FAIL {sym}")
            continue
        base = found[0].GetSymbol().GetStartAddress().GetLoadAddress(tgt)
        addr = base + off
        bp = tgt.BreakpointCreateByAddress(addr)
        sl = lldb.SBStringList()
        for c in cmds:
            sl.AppendString(c)
        bp.SetCommandLineCommands(sl)
        bp.SetAutoContinue(True)
        print(f"BP {tag} {sym}+{off} = {addr:#x} id={bp.GetID()}")

main()
