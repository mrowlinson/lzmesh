# s3a.py — read-watch ib byte. usage: s3a <bin> <exp> <fileoff>
import lldb
def s3a(debugger, command, result, internal_dict):
    bin,exp,off=command.split(); off=int(off)
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("compression_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    src=f.FindRegister("x2").GetValueAsUnsigned()
    E=None
    # find impl base for offs: resolve msh_decode_buffer addr
    for m in target.modules:
        if "libcompression" in m.GetFileSpec().GetFilename():
            syms=m.FindSymbols("msh_decode_buffer")
            if syms.GetSize()>0:
                E=syms.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    print("src",hex(src),"watch",hex(src+off),"impl",hex(E) if E else None,flush=True)
    be.SetEnabled(False)
    err=lldb.SBError()
    w=target.WatchAddress(src+off,1,True,False,err)
    print("watch",err.Success(),flush=True)
    n=0
    while n<12:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        regs={}
        for r in ["x0","x1","x2","x3","x4","x5","x6","x7","x8","x23"]:
            try: regs[r]=hex(f.FindRegister(r).GetValueAsUnsigned())
            except: regs[r]="?"
        print(f"hit{n} pc={pc:#x} imploff={pc-E if E else '?'} regs={regs}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3a.s3a s3a')
