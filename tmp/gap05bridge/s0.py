# s0.py v2 — step out of nested helpers, impl = PC beyond dispatcher range + unnamed.
import lldb
def s0(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    br=target.BreakpointCreateByName("compression_decode_buffer")
    process=target.LaunchSimple(args, None, target.GetExecutable().GetDirectory())
    thread=process.GetSelectedThread()
    f=thread.GetFrameAtIndex(0)
    entry=f.GetPC()
    print("entry pc=",hex(entry),"x5=",hex(f.FindRegister("x5").GetValueAsUnsigned()),flush=True)
    impl=None
    for i in range(5000):
        thread.StepInstruction(False)
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        sym=f.GetSymbol()
        name=sym.GetName() if sym else "?"
        # nested named call? step out (but not if WE are the dispatcher frame depth 0... check depth)
        if pc<entry or pc>entry+0x2000:
            # left dispatcher range: named helper or impl?
            # query: is pc inside a KNOWN function with bounds containing pc?
            if sym and name.startswith("compression_"):
                # check if pc is within sym bounds (named fn) vs nearest-public attribution
                sa=sym.GetStartAddress().GetLoadAddress(target); ea=sym.GetEndAddress().GetLoadAddress(target)
                if sa<=pc<ea:
                    print(f"step{i} helper {name} {pc:#x}, stepping out",flush=True)
                    thread.StepOut()
                    continue
            print(f"step{i} IMPL_CAND pc={pc:#x} sym={name}",flush=True)
            impl=pc; break
    if impl is None: print("NO-IMPL-FOUND",flush=True)
    else:
        f=thread.GetFrameAtIndex(0)
        for r in ["x0","x1","x2","x3","x4","x5","x23","sp","fp","lr"]:
            try: print(r,hex(f.FindRegister(r).GetValueAsUnsigned()),flush=True)
            except: print(r,"?",flush=True)
        debugger.HandleCommand(f"image lookup -a {f.GetPC():#x}")
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s0.s0 s0')
