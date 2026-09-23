# s4p3.py — encoder lane-end write census. usage: s4p3 <in> <out> <sel> <scr> <o0,o1,o2,o3>
import lldb
def base_of(target,name):
    for m in target.modules:
        if "libcompression" in m.GetFileSpec().GetFilename():
            s=m.FindSymbols(name)
            if s.GetSize()>0: return s.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    return None
def s4p3(debugger, command, result, internal_dict):
    p=command.split(); offs=[int(x) for x in p[4].split(",")]
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("compression_encode_buffer")
    process=target.LaunchSimple(p[:4],None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    dst=f.FindRegister("x0").GetValueAsUnsigned()
    EE=base_of(target,"msh_encode_buffer")
    print("dst",hex(dst),"enc",hex(EE) if EE else None,flush=True)
    be.SetEnabled(False)
    err=lldb.SBError()
    for o in offs: target.WatchAddress(dst+o,1,False,True,err)
    print("watch",err.Success(),flush=True)
    n=0
    while n<16:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        vals=[]
        for o in offs:
            b=process.ReadMemory(dst+o,1,err)
            vals.append(f"{b[0]:#04x}" if err.Success() else "?")
        print(f"hit{n} encoff={pc-EE if EE else '?'} bytes={vals}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4p3.s4p3 s4p3')
