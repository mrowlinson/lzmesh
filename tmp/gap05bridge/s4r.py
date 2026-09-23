# s4r.py — encoder rbit 22-site census. usage: s4r <in> <out> <sel> <scr>
import lldb, re
def s4r(debugger, command, result, internal_dict):
    args=command.split()
    # offs from enc_dis (recomputed at runtime? hardcode file-offs via grep at gen time)
    offs=[int(x) for x in open("waves/enc_rbit_offs.txt").read().split()]
    target=debugger.GetSelectedTarget()
    be=target.BreakpointCreateByName("msh_encode_buffer")
    process=target.LaunchSimple(args,None,None)
    thread=process.GetSelectedThread()
    EE=thread.GetFrameAtIndex(0).GetPC()
    print("enc",hex(EE),"nsites",len(offs),flush=True)
    be.SetEnabled(False)
    for o in offs: target.BreakpointCreateByAddress(EE+o)
    from collections import Counter
    c=Counter(); n=0; firsts={}
    while n<60:
        process.Continue()
        if process.GetState()!=lldb.eStateStopped: break
        f=thread.GetFrameAtIndex(0)
        off=f.GetPC()-EE; c[off]+=1
        if off not in firsts:
            vals={}
            for r in ["x8","x10","x11"]:
                try: vals[r]=hex(f.FindRegister(r).GetValueAsUnsigned())
                except: pass
            firsts[off]=vals
        n+=1
    print("total",n,flush=True)
    for o in sorted(c): print(f" site+{o} hits={c[o]} first={firsts[o]}",flush=True)
    print("cold",sorted(set(offs)-set(c)),flush=True)
    process.Kill()
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand('command script add -f s4r.s4r s4r')
