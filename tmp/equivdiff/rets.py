# rets.py — log H-call entry args + step-out ret w0. Target: lldb_huff.
import lldb
FUNCS = ["MshDecoderFetchStream","MshEncoderAppendStream","MshEncoderFlush",
         "HuffmanBufferDecodeIO","HuffmanBufferEncodeIO"]
def rets(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_huff")
    for s in FUNCS:
        target.BreakpointCreateByName(s)
    process = target.LaunchSimple(None, None, None)
    import time
    hits=0; MAXH=120
    summary={s:[] for s in FUNCS}
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonBreakpoint: break
        fr=th.GetSelectedFrame()
        so=target.ResolveLoadAddress(fr.GetPC())
        sym=so.GetSymbol().GetName() if so.IsValid() else "?"
        if sym not in summary:
            process.Continue(); continue
        x0=fr.FindRegister("x0").GetValueAsUnsigned(); x1=fr.FindRegister("x1").GetValueAsUnsigned()
        x2=fr.FindRegister("x2").GetValueAsUnsigned(); x3=fr.FindRegister("x3").GetValueAsUnsigned()
        x4=fr.FindRegister("x4").GetValueAsUnsigned(); w4=fr.FindRegister("w4").GetValueAsUnsigned()
        caller=th.GetFrameAtIndex(1).GetPC() if th.GetNumFrames()>=2 else 0
        # step out to get ret
        th.StepOut()
        # wait for stop
        for _ in range(400):
            st2=process.GetState()
            if st2==lldb.eStateStopped: break
            if st2==lldb.eStateExited: break
            time.sleep(0.02)
        if process.GetState()==lldb.eStateExited: break
        th2=process.GetSelectedThread()
        # after step-out, selected frame is caller; ret in w0/x0 of... need current frame regs (caller frame, w0 holds ret)
        fr2=th2.GetSelectedFrame()
        w0=fr2.FindRegister("w0").GetValueAsUnsigned()
        x0r=fr2.FindRegister("x0").GetValueAsUnsigned()
        summary[sym].append((x3,w4,w0,caller))
        hits+=1
        print(f"rets: {sym} x3(count)={x3} w4={w4} ret_w0={w0} ret_x0=0x{x0r:x} caller=0x{caller:x}")
        process.Continue()
    for s,lst in summary.items():
        from collections import Counter
        print(f"rets: {s} n={len(lst)} ret_hist={Counter(w0 for _,_,w0,_ in lst)}")
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("rets: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f rets.rets rets")
    print("rets: command installed")
