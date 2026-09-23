# s6.py — clz 8-site hit counts. usage: s6 <bin> <exp>
import lldb
OFFS=[872,908,944,980,1016,1052,1092,1128]
def s6(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("HuffmanBufferDecodeWithLengths")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    E=thread.GetFrameAtIndex(0).GetPC()
    be.SetEnabled(False)
    for o in OFFS: target.BreakpointCreateByAddress(E+o)
    from collections import Counter
    c=Counter(); n=0
    while n<2000:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        c[f.GetPC()-E]+=1; n+=1
    print("total",n,dict(sorted(c.items())),flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s6h.s6 s6h')
