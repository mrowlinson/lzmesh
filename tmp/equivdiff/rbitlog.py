# rbitlog.py — rbit#1 chain: xor->ctz->extra->len via step-inst. + V3 v2 via register read.
import lldb
def rbitlog(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_rbit")
    target.BreakpointCreateByName("msh_encode_buffer")
    process = target.LaunchSimple(None, None, None)
    import time
    sc = target.FindSymbols("MshEncoderFlush"); fb = sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    sc2 = target.FindSymbols("msh_encode_buffer"); eb = sc2.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    rbit = eb + 0x2f4; mul = fb + 0x290
    target.BreakpointCreateByAddress(rbit); target.BreakpointCreateByAddress(mul)
    print(f"rbitlog: eb=0x{eb:x} rbit=0x{rbit:x} mul=0x{mul:x}")
    hits=0; chains=0; MAXH=120; v3done=False
    import collections
    extras=collections.Counter()
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonBreakpoint: break
        fr=th.GetSelectedFrame(); pc=fr.GetPC()
        if pc==mul and not v3done:
            print("rbitlog: V3 at mul:")
            debugger.HandleCommand("register read v2")
            v3done=True; hits+=1; process.Continue(); continue
        if pc!=rbit:
            process.Continue(); continue
        # at rbit (before exec): x8=xor, w11=base
        x8_xor=fr.FindRegister("x8").GetValueAsUnsigned()
        w11=fr.FindRegister("w11").GetValueAsUnsigned()
        # step rbit, clz
        th.StepInstruction(False); _wait(process)
        th.StepInstruction(False); _wait(process)
        fr2=process.GetSelectedThread().GetSelectedFrame()
        x8_ctz=fr2.FindRegister("x8").GetValueAsUnsigned()
        # step add
        process.GetSelectedThread().StepInstruction(False); _wait(process)
        fr3=process.GetSelectedThread().GetSelectedFrame()
        w8_add=fr3.FindRegister("w8").GetValueAsUnsigned()
        # step sub
        process.GetSelectedThread().StepInstruction(False); _wait(process)
        fr4=process.GetSelectedThread().GetSelectedFrame()
        w27=fr4.FindRegister("w27").GetValueAsUnsigned()
        # scalar check
        x=x8_xor & 0xFFFFFFFFFFFFFFFF
        if x==0:
            exp_extra="EQ?"; exp_ctz=64
        else:
            c=0
            while ((x>>c)&1)==0: c+=1
            exp_ctz=c; exp_extra=c>>3
        got_extra=(x8_ctz&0xFFFFFFFF)>>3 if x!=0 else -1
        ok = (x8_ctz==exp_ctz) and (w8_add==((w11+got_extra)&0xFFFFFFFF)) and (w27==((w8_add-8)&0xFFFFFFFF))
        extras[got_extra if x!=0 else -1]+=1
        chains+=1
        if chains<=25 or not ok:
            print(f"rbitlog: xor=0x{x8_xor:016x} ctz={x8_ctz}(exp{exp_ctz}) extra={got_extra}(exp{exp_extra}) base=w11={w11} w8={w8_add} len=w27={w27} ok={ok}")
        if not ok:
            print(f"rbitlog: DIVERGE chain#{chains}")
        hits+=1
        process.Continue()
    print(f"rbitlog: chains={chains} extras_hist={dict(sorted(extras.items()))} v3done={v3done}")
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("rbitlog: done")

def _wait(process):
    import time
    for _ in range(100):
        if process.GetState()==lldb.eStateStopped: return
        time.sleep(0.02)

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f rbitlog.rbitlog rbitlog")
    print("rbitlog: command installed")
