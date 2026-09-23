# s3b.py — pattern scratch, diff untouched 4B runs. usage: s3b <bin> <exp>
import lldb
def s3b(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    scr=f.FindRegister("x4").GetValueAsUnsigned()
    err=lldb.SBError()
    process.WriteMemory(scr,bytes([0xAA])*65536,err)
    print("pattern",err.Success(),flush=True)
    be.SetEnabled(False)
    thread.StepOut()
    f=thread.GetFrameAtIndex(0)
    print("ret",f.FindRegister("x0").GetValueAsUnsigned(),flush=True)
    mem=process.ReadMemory(scr,65536,err)
    runs=[]; i=0
    while i<65536:
        if mem[i]==0xAA:
            j=i
            while j<65536 and mem[j]==0xAA: j+=1
            if j-i>=4: runs.append((i,j-i))
            i=j
        else: i+=1
    print("untouched-runs(>=4B)",len(runs),"total",sum(l for _,l in runs),flush=True)
    for o,l in runs[:12]: print(f"  run off={o} len={l}",flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3b.s3b s3b')
