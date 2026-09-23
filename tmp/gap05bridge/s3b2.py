# s3b2.py — dead-4B watch verify. usage: s3b2 <bin> <exp> <off>
import lldb
def s3b2(debugger, command, result, internal_dict):
    bin,exp,off=command.split(); off=int(off)
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    E=f.GetPC(); scr=f.FindRegister("x4").GetValueAsUnsigned()
    be.SetEnabled(False)
    err=lldb.SBError()
    target.WatchAddress(scr+off,4,False,True,err)
    print("watch",hex(scr+off),err.Success(),flush=True)
    n=0
    while n<3:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        print(f"hit{n} pc_off={f.GetPC()-E}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3b2.s3b2 s3b2')
