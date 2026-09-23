# cshapes.py — dst[0]/+4096/+32768 watches, log trigger insn at PC-4 + PC shapes.
import lldb
def cshapes(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    th = process.GetSelectedThread(); fr = th.GetSelectedFrame()
    dst = fr.FindRegister("x0").GetValueAsUnsigned()
    print(f"cshapes: decode1 dst=0x{dst:x}")
    # let decode1 (run) finish, catch decode2 (text) for steady-state? Actually want both.
    # Watch dst[0] for decode1 (run: C1+C3 dist1) then re-arm for decode2.
    # Simplify: watch dst[0], dst+4096, dst+9000 (run is 10K) for decode1.
    br.SetEnabled(False)
    err = lldb.SBError()
    w0 = target.WatchAddress(dst, 8, False, True, err)
    w1 = target.WatchAddress(dst+4096, 8, False, True, err)
    w2 = target.WatchAddress(dst+9000, 8, False, True, err)
    print(f"cshapes: w0={w0.GetID() if w0.IsValid() else -1} w1={w1.GetID() if w1.IsValid() else -1} w2={w2.GetID() if w2.IsValid() else -1}")
    import time
    hits=0; MAXH=100
    seen={}
    process.Continue()
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonWatchpoint: break
        pc=th.GetFrameAtIndex(0).GetPC()
        nwp=th.GetStopReasonDataCount()
        wps=[th.GetStopReasonDataAtIndex(i) for i in range(nwp)]
        # shapes at pc-4 (trigger) and pc (next)
        trig="?"; nxt="?"
        ti=target.ReadInstructions(lldb.SBAddress(pc-4,target),1)
        if ti.GetSize()>0:
            i0=ti.GetInstructionAtIndex(0); trig=f"{i0.GetMnemonic(target)} {i0.GetOperands(target)}"
        ni=target.ReadInstructions(lldb.SBAddress(pc,target),1)
        if ni.GetSize()>0:
            i0=ni.GetInstructionAtIndex(0); nxt=f"{i0.GetMnemonic(target)} {i0.GetOperands(target)}"
        # func offset
        so=target.ResolveLoadAddress(pc-4)
        sym=so.GetSymbol().GetName() if so.IsValid() else "?"
        faddr=so.GetFileAddress() if so.IsValid() else 0
        print(f"cshapes: hit pc=0x{pc:x} trig_pc=0x{pc-4:x} file=0x{faddr:x} sym={sym} wp={wps} :: TRIG[{trig}] NEXT[{nxt}]")
        hits+=1
        process.Continue()
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print(f"cshapes: done hits={hits}")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f cshapes.cshapes cshapes")
    print("cshapes: command installed")
