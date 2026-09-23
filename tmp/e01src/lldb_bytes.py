import lldb

SITES = [
    ("msh_encode_buffer", 580, 12, "DISP"),
    ("msh_encode_buffer", 632, 5, "L0-head"),
    ("msh_encode_buffer", 6652, 8, "L1-head"),
    ("MshEncoderFlush", 2172, 3, "T1-chooser"),
    ("MshEncoderFlush", 388, 3, "T1-RAWpad"),
    ("msh_encode_buffer", 7824, 3, "T2-cmp"),
]

def main():
    tgt = lldb.debugger.GetSelectedTarget()
    proc = tgt.GetProcess()
    mod = None
    for m in tgt.modules:
        if m.GetFileSpec().GetFilename() == "libcompression.dylib":
            mod = m
            break
    for sym, off, ninsn, tag in SITES:
        base = mod.FindSymbols(sym)[0].GetSymbol().GetStartAddress().GetLoadAddress(tgt)
        addr = base + off
        err = lldb.SBError()
        mem = proc.ReadMemory(addr, ninsn * 4, err)
        print(f"{tag} {sym}+{off} = {addr:#x} bytes={mem.hex()}")
        insts = mod.FindSymbols(sym)[0].GetSymbol().GetInstructions(tgt)
        for i in insts:
            a = i.GetAddress().GetLoadAddress(tgt)
            if addr <= a < addr + ninsn * 4:
                print(f"    {a:#x}: {i.GetMnemonic(tgt)} {i.GetOperands(tgt)} ; {i.GetComment(tgt)}")

main()
