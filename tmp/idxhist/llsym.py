import lldb
import sys
dbg = lldb.SBDebugger.Create()
dbg.SetAsync(False)
tgt = dbg.CreateTarget("probe_host")
# need to launch to load shared libs? use image list after launch
err = lldb.SBError()
proc = tgt.LaunchSimple(None, None, tgt.GetExecutable().GetDirectory())
print("state", proc.GetState(), file=sys.stderr)
for pat in ["msh_decode_buffer", "Msh", "rep_distance", "compression_decode_buffer"]:
    ctx = tgt.FindSymbols(pat)
    print(pat, ctx.GetSize())
    for i in range(min(ctx.GetSize(), 10)):
        s = ctx.GetContextAtIndex(i).GetSymbol()
        print(" ", hex(s.GetStartAddress().GetFileAddress()), hex(s.GetStartAddress().GetLoadAddress(tgt)), s.GetName())
