# s4c.py — helper-PC sampler. usage: s4c <bin> <exp> <off> <N>
import lldb
def base_of(target,name):
    for m in target.modules:
        if "libcompression" in m.GetFileSpec().GetFilename():
            s=m.FindSymbols(name)
            if s.GetSize()>0: return s.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    return None
def s4c(debugger, command, result, internal_dict):
    bin,exp,off,N=command.split(); off=int(off); N=int(N)
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    H=base_of(target,"HuffmanBufferDecodeWithLengths")
    print("helper",hex(H) if H else None,"pc",hex(H+off),flush=True)
    be.SetEnabled(False)
    target.BreakpointCreateByAddress(H+off)
    n=0
    while n<N:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        if off==648:
            w26=f.FindRegister("w26").GetValueAsUnsigned(); w10=f.FindRegister("w10").GetValueAsUnsigned()
            thread.StepInstruction(False)
            f=thread.GetFrameAtIndex(0)
            w13=f.FindRegister("w13").GetValueAsUnsigned()
            print(f"s{n} w26={w26:#x} w13={w13:#x} w10={w10:#x}",flush=True)
        else:
            x2=f.FindRegister("x2").GetValueAsUnsigned()
            thread.StepInstruction(False)
            f=thread.GetFrameAtIndex(0)
            x1=f.FindRegister("x1").GetValueAsUnsigned()
            print(f"s{n} in={x2:#x} out={x1}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4c.s4c s4c')
