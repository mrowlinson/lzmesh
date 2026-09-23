# s3d.py — spill slot [sp,#0x30] producer/consumer watch. usage: s3d <bin> <exp>
import lldb
def s3d(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    E=f.GetPC(); sp0=f.FindRegister("sp").GetValueAsUnsigned()
    slot=sp0-0x1f0+0x30
    print("entry",hex(E),"sp0",hex(sp0),"slot",hex(slot),flush=True)
    be.SetEnabled(False)
    err=lldb.SBError()
    w1=target.WatchAddress(slot,8,False,True,err)  # write
    w2=target.WatchAddress(slot,8,True,False,err)  # read
    print("watch set",err.Success(),err.GetCString() if not err.Success() else "",flush=True)
    n=0
    while n<12:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        x5=f.FindRegister("x5").GetValueAsUnsigned() if f.FindRegister("x5").IsValid() else -1
        x19=f.FindRegister("x19").GetValueAsUnsigned() if f.FindRegister("x19").IsValid() else -1
        print(f"hit{n} pc_off={pc-E} pc={pc:#x} x5={x5:#x} x19={x19:#x}",flush=True)
        n+=1
    print("total hits(>=cap?)",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3d.s3d s3d')
