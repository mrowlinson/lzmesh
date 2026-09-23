# retsmini.py — entry log + one-shot return-site bp logging w0. Target lldb_mini.
import lldb
FUNCS = ["MshDecoderFetchStream","MshEncoderAppendStream","MshEncoderFlush",
         "HuffmanBufferDecodeIO","HuffmanBufferEncodeIO"]
RETBPS = {}  # addr -> func name
ENTRY = []
RETLOG = []
def retsmini(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    for s in FUNCS:
        target.BreakpointCreateByName(s)
    process = target.LaunchSimple(None, None, None)
    import time
    hits=0; MAXH=400
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonBreakpoint: break
        fr=th.GetSelectedFrame()
        pc=fr.GetPC()
        # return-site hit?
        if pc in RETBPS:
            w0=fr.FindRegister("w0").GetValueAsUnsigned()
            fn=RETBPS[pc]
            RETLOG.append((fn,w0,pc))
            print(f"retsmini: RET {fn} w0={w0} (0x{w0:x}) at=0x{pc:x}")
            hits+=1
            process.Continue(); continue
        so=target.ResolveLoadAddress(pc)
        sym=so.GetSymbol().GetName() if so.IsValid() else "?"
        if sym not in FUNCS:
            process.Continue(); continue
        x0=fr.FindRegister("x0").GetValueAsUnsigned(); x1=fr.FindRegister("x1").GetValueAsUnsigned()
        x2=fr.FindRegister("x2").GetValueAsUnsigned(); x3=fr.FindRegister("x3").GetValueAsUnsigned()
        x4=fr.FindRegister("x4").GetValueAsUnsigned(); w4=fr.FindRegister("w4").GetValueAsUnsigned()
        caller=th.GetFrameAtIndex(1).GetPC() if th.GetNumFrames()>=2 else 0
        ENTRY.append((sym,x0,x1,x2,x3,x4,w4,caller))
        print(f"retsmini: ENTRY {sym} x0=0x{x0:x} x1=0x{x1:x} x2=0x{x2:x} x3=0x{x3:x} x4=0x{x4:x} w4={w4} caller=0x{caller:x}")
        # one-shot return bp at caller (if new)
        if caller and caller not in RETBPS:
            RETBPS[caller]=sym
            bp=target.BreakpointCreateByAddress(caller)
            # leave enabled (multiple returns to same site across blocks)
        hits+=1
        process.Continue()
    from collections import Counter, defaultdict
    rh=defaultdict(list)
    for fn,w0,pc in RETLOG: rh[fn].append(w0)
    for fn in FUNCS:
        print(f"retsmini: {fn} entries={sum(1 for e in ENTRY if e[0]==fn)} rets={Counter(rh.get(fn,[]))}")
    # Fetch w4/x3 per caller; Append x3 per caller
    for sym in ("MshDecoderFetchStream","MshEncoderAppendStream"):
        per=defaultdict(list)
        for e in ENTRY:
            if e[0]==sym: per[e[7]].append((e[4],e[6]))  # x3,w4 for Fetch; x3,? for Append
        for c,v in sorted(per.items()):
            print(f"retsmini: {sym} caller=0x{c:x} hits={v}")
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("retsmini: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f retsmini.retsmini retsmini")
    print("retsmini: command installed")
