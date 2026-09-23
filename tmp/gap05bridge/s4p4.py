# s4p4.py — FetchStream x4 order + args. usage: s4p4 <bin> <exp>
import lldb
OFFS=[864,896,928,960]
def s4p4(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    E=thread.GetFrameAtIndex(0).GetPC()
    be.SetEnabled(False)
    for o in OFFS: target.BreakpointCreateByAddress(E+o)
    n=0
    while n<12:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC(); off=pc-E
        regs={r:hex(f.FindRegister(r).GetValueAsUnsigned()) for r in ["x0","x1","x2","x3"]}
        thread.StepOut()
        f=thread.GetFrameAtIndex(0)
        ret=hex(f.FindRegister("x0").GetValueAsUnsigned())
        print(f"call{n} off={off} args={regs} ret={ret}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4p4.s4p4 s4p4')
