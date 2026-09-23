# s3f.py — table-region first-write PC + 9xu32. usage: s3f <bin> <exp> <bufEnd>
import lldb
def s3f(debugger, command, result, internal_dict):
    bin,exp,B=command.split(); B=int(B)
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    E=f.GetPC(); scr=f.FindRegister("x4").GetValueAsUnsigned()
    print("entry",hex(E),"scr",hex(scr),"base",hex(scr+B),flush=True)
    be.SetEnabled(False)
    err=lldb.SBError()
    w=target.WatchAddress(scr+B,8,False,True,err)
    print("watch",err.Success(),flush=True)
    n=0
    while n<3:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        mem=process.ReadMemory(scr+B,36,err)
        vals=[int.from_bytes(mem[i:i+4],"little") for i in range(0,36,4)] if err.Success() else []
        print(f"hit{n} pc_off={pc-E} pc={pc:#x} u32={['%#x'%v for v in vals]}",flush=True)
        n+=1
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3f.s3f s3f')
