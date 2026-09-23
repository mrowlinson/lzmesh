# hcalls.py — log H-call args by named breakpoints (Fetch/Append/Flush/HuffmanIO).
import lldb
LOGS = {"MshDecoderFetchStream": [], "MshEncoderAppendStream": [],
        "MshEncoderFlush": [], "HuffmanBufferDecodeIO": [], "HuffmanBufferEncodeIO": []}
def hcalls(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    for s in LOGS:
        target.BreakpointCreateByName(s)
    process = target.LaunchSimple(None, None, None)
    import time
    # process stops at first H-call (encode side first: Flush? Append? EncodeIO?)
    hits = 0; MAXH = 200
    while hits < MAXH:
        st = process.GetState()
        if st == lldb.eStateExited: break
        if st != lldb.eStateStopped: time.sleep(0.05); continue
        th = process.GetSelectedThread()
        if th.GetStopReason() != lldb.eStopReasonBreakpoint:
            break
        fr = th.GetSelectedFrame()
        pc = fr.GetPC()
        so = target.ResolveLoadAddress(pc)
        sym = so.GetSymbol().GetName() if so.IsValid() else "?"
        regs = {}
        for r in ["x0","x1","x2","x3","x4","x5","w3","w4"]:
            v = fr.FindRegister(r)
            regs[r] = v.GetValueAsUnsigned() if v.IsValid() else None
        caller = th.GetFrameAtIndex(1).GetPC() if th.GetNumFrames()>=2 else 0
        if sym in LOGS:
            LOGS[sym].append((regs["x0"],regs["x1"],regs["x2"],regs["x3"],regs["x4"],regs["w4"],caller))
            hits += 1
            if hits <= 60:
                print(f"hcalls: {sym} x0=0x{regs['x0']:x} x1=0x{regs['x1']:x} x2=0x{regs['x2']:x} x3=0x{regs['x3']:x} x4=0x{regs['x4']:x} w4={regs['w4']} caller=0x{caller:x}")
        process.Continue()
    for s, lst in LOGS.items():
        callers = {}
        for e in lst: callers[e[6]] = callers.get(e[6],0)+1
        print(f"hcalls: {s} total={len(lst)} distinct_callers={len(callers)} {sorted(hex(c) for c in callers)}")
        if s=="MshDecoderFetchStream":
            from collections import Counter
            print(f"hcalls: Fetch w4 hist={Counter(e[5] for e in lst)} x3 hist={Counter(e[3] for e in lst)}")
        if s=="MshEncoderAppendStream":
            from collections import Counter
            print(f"hcalls: Append x3(count) hist={Counter(e[3] for e in lst)}")
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("hcalls: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f hcalls.hcalls hcalls")
    print("hcalls: command installed")
