# s3g.py — output copy-loop census. usage: s3g <bin> <exp> [off2]
import lldb
def s3g(debugger, command, result, internal_dict):
    parts=command.split(); bin,exp=parts[0],parts[1]
    off2=int(parts[2]) if len(parts)>2 else None
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("compression_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    dst=f.FindRegister("x0").GetValueAsUnsigned()
    E=None
    for m in target.modules:
        if "libcompression" in m.GetFileSpec().GetFilename():
            s=m.FindSymbols("msh_decode_buffer")
            if s.GetSize()>0: E=s.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    print("dst",hex(dst),"impl",hex(E) if E else None,flush=True)
    be.SetEnabled(False)
    err=lldb.SBError()
    target.WatchAddress(dst,8,False,True,err)
    if off2: target.WatchAddress(dst+off2,8,False,True,err)
    print("watch",err.Success(),flush=True)
    pcs={}
    n=0
    while n<20:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC(); off=pc-E if E else -1
        pcs[off]=pcs.get(off,0)+1
        n+=1
    print("hits",n,"distinct",sorted(pcs.items()),flush=True)
    for off in sorted(pcs):
        debugger.HandleCommand(f"dis -s {E+off-4:#x} -c 3")
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3g.s3g s3g')
