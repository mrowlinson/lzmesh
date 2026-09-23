# s3h.py — si-driver to return. usage: s3h <bin> <exp>
import lldb
def s3h(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    E=f.GetPC(); lr0=f.FindRegister("lr").GetValueAsUnsigned()
    be.SetEnabled(False)
    last=[]; n=0; saw608=False; saw2972=False
    while n<40000:
        thread.StepInstruction(False)
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        if pc==lr0: break
        if E<=pc<E+0x2000:
            off=pc-E
            if off==608: saw608=True
            if off==2972: saw2972=True
            if not last or last[-1]!=off: last.append(off)
            if len(last)>40: last.pop(0)
        else:
            tag=f"EXT:{pc:#x}"
            if not last or last[-1]!=tag: last.append(tag)
            if len(last)>40: last.pop(0)
        n+=1
    print("steps",n,"ret",f.FindRegister("x0").GetValueAsUnsigned(),"saw608",saw608,"saw2972",saw2972,flush=True)
    print("tail",last[-30:],flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s3h.s3h s3h')
