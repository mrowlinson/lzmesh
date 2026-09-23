# s0e.py — map compression_encode_buffer -> impl. usage: s0e <in> <out> <sel> <scr>
import lldb
def s0e(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    br=target.BreakpointCreateByName("compression_encode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    entry=f.GetPC()
    print("entry",hex(entry),"x5=",hex(f.FindRegister("x5").GetValueAsUnsigned()),flush=True)
    for i in range(5000):
        thread.StepInstruction(False)
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC(); sym=f.GetSymbol(); name=sym.GetName() if sym else "?"
        if pc<entry or pc>entry+0x2000:
            if sym and name.startswith("compression_"):
                sa=sym.GetStartAddress().GetLoadAddress(target); ea=sym.GetEndAddress().GetLoadAddress(target)
                if sa<=pc<ea:
                    print(f"step{i} helper {name}, out",flush=True)
                    thread.StepOut(); continue
            print(f"step{i} ENC_IMP pc={pc:#x} sym={name}",flush=True)
            for r in ["x0","x1","x2","x3","x4","x5"]:
                try: print(r,hex(f.FindRegister(r).GetValueAsUnsigned()),flush=True)
                except: pass
            debugger.HandleCommand(f"image lookup -a {pc:#x}")
            break
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s0e.s0e s0e')
