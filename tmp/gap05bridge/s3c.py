# s3c.py — sample clz sites. usage: s3c <bin> <exp>
import lldb
SITES=[(1072,"x4"),(1120,"x3"),(1168,"x2")]
def s3c(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    E=thread.GetFrameAtIndex(0).GetPC()
    print("entry",hex(E),flush=True)
    be.SetEnabled(False)
    brs=[]
    for off,reg in SITES:
        b=target.BreakpointCreateByAddress(E+off)
        brs.append(b)
    hits={off:[] for off,_ in SITES}
    total=0
    while total<15:
        process.Continue()
        st=process.GetState()
        if st!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC(); off=pc-E
        reg=dict(SITES).get(off,None)
        if reg is None:
            print("stop elsewhere",hex(pc),flush=True); break
        rin=f.FindRegister(reg).GetValueAsUnsigned()
        thread.StepInstruction(False)
        f=thread.GetFrameAtIndex(0)
        rout=f.FindRegister(reg).GetValueAsUnsigned()
        hits[off].append((rin,rout))
        print(f"clz+{off} {reg} in={rin:#x} out={rout}",flush=True)
        total+=1
        if all(len(v)>=5 for v in hits.values()): break
    for off,v in hits.items(): print(f"SITE+{off}",v,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3c.s3c s3c')
