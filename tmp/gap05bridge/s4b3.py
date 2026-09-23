# s4b3.py — memmove caller census. usage: s4b3 <bin> <exp>
import lldb
def s4b3(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    E=thread.GetFrameAtIndex(0).GetPC()
    be.SetEnabled(False)
    b=target.BreakpointCreateByName("_platform_memmove")
    n=0
    while n<10:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f0=thread.GetFrameAtIndex(0); f1=thread.GetFrameAtIndex(1)
        try: x2=hex(f0.FindRegister("x2").GetValueAsUnsigned())
        except: x2="?"
        cp=f1.GetPC()
        print(f"mm{n} caller_off={cp-E if E<=cp<E+0x8000 else hex(cp)} len={x2}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4b3.s4b3 s4b3')
