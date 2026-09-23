# s4f.py — V-word (table-base u32x3) writer census. usage: s4f <bin> <exp> <B>
import lldb
def s4f(debugger, command, result, internal_dict):
    bin,exp,B=command.split(); B=int(B)
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    E=f.GetPC(); scr=f.FindRegister("x4").GetValueAsUnsigned()
    be.SetEnabled(False)
    err=lldb.SBError()
    for i in range(3): target.WatchAddress(scr+B+i*4,4,False,True,err)
    print("watch",err.Success(),hex(scr+B),flush=True)
    prev=[0,0,0]; n=0
    while n<15:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        cur=[]
        for i in range(3):
            m=process.ReadMemory(scr+B+i*4,4,err)
            cur.append(int.from_bytes(m,"little") if err.Success() else -1)
        chg=[i for i in range(3) if cur[i]!=prev[i]]
        print(f"hit{n} pc_off={f.GetPC()-E} chg={chg} vals={[hex(v) for v in cur]}",flush=True)
        prev=cur; n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4f.s4f s4f')
