# s4p4b.py — FetchStream log-only. usage: s4p4b <bin> <exp>
import lldb
OFFS=[864,896,928,960]
def s4p4b(debugger, command, result, internal_dict):
    args=command.split()
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_decode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    E=thread.GetFrameAtIndex(0).GetPC()
    be.SetEnabled(False)
    for o in OFFS: target.BreakpointCreateByAddress(E+o)
    n=0
    while n<12:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        pc=f.GetPC()
        if pc-E not in OFFS:
            print("other stop",hex(pc),flush=True); break
        regs={r:hex(f.FindRegister(r).GetValueAsUnsigned()) for r in ["x2","x3","x4"]}
        print(f"call{n} off={pc-E} x2={regs['x2']} x3_count={regs['x3']} x4_mode={regs['x4']}",flush=True)
        n+=1
    print("total",n,flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4p4b.s4p4b s4p4b')
