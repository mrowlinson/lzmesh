# flushdiff.py — host flush/decode full inventory + vector-insn addrs/shapes.
import lldb
from collections import Counter
def flushdiff(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    def base(sym):
        sc = target.FindSymbols(sym)
        return sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    fb = base("MshEncoderFlush"); ab = base("MshEncoderAppendStream")
    db = base("msh_decode_buffer"); feb = base("MshDecoderFetchStream")
    eb = base("msh_encode_buffer")
    for name, b, nb in [("flush",fb,ab),("decode",db,feb),("encode",eb,fb)]:
        size = nb - b
        n = size//4
        insns = target.ReadInstructions(lldb.SBAddress(b, target), n)
        c = Counter()
        for j in range(insns.GetSize()):
            c[insns.GetInstructionAtIndex(j).GetMnemonic(target)] += 1
        print(f"flushdiff: {name} fullinv({len(c)}): " + " ".join(f"{k}x{v}" for k,v in sorted(c.items(), key=lambda kv:-kv[1])))
        # vector insn addrs (file = load - slide; slide via known? just print offset from func base)
        for j in range(insns.GetSize()):
            ins = insns.GetInstructionAtIndex(j)
            m = ins.GetMnemonic(target)
            if m.split(".")[0] in ("dup","mul","add","sub","shl","addv","fmov","movi","ld1","st1") and "." in m:
                off = j*4
                print(f"flushdiff: {name}+0x{off:x} {m} {ins.GetOperands(target)}")
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("flushdiff: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f flushdiff.flushdiff flushdiff")
    print("flushdiff: command installed")
