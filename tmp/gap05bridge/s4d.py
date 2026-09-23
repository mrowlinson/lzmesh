# s4d.py — sentinel-orr + w10-orr sampler. usage: s4d <bin> <exp> <mode>
import lldb
SENT=[(1100,"x5"),(1148,"x6"),(1196,"x7"),(1244,"x19"),(1292,"x21"),(1340,"x22"),(1388,"x23"),(1436,"x24")]
def s4d(debugger, command, result, internal_dict):
    bin,exp,mode=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple([bin,exp],None,None)
    thread=process.GetSelectedThread()
    E=thread.GetFrameAtIndex(0).GetPC()
    be.SetEnabled(False)
    sites=SENT if mode=="sent" else [(1060,"w10")]
    mp=dict(sites)
    for o,_ in sites: target.BreakpointCreateByAddress(E+o)
    cap=10 if mode=="sent" else 5
    n=0
    while n<cap:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        off=f.GetPC()-E; reg=mp.get(off,"?")
        pre=f.FindRegister(reg).GetValueAsUnsigned() if reg!="?" else -1
        thread.StepInstruction(False)
        f=thread.GetFrameAtIndex(0)
        post=f.FindRegister(reg).GetValueAsUnsigned() if reg!="?" else -1
        print(f"hit{n} off={off} {reg} pre={pre:#x} post={post:#x} topbit={(post>>63)&1 if reg.startswith('x') else post}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4d.s4d s4d')
