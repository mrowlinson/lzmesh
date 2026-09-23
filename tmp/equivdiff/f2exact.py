# f2exact.py — F2 w11 vs scalar lane-sum + V3 v2 at mul. Arg target via TARGET file.
import lldb, struct, os
def f2exact(debugger, command, result, internal_dict):
    tgt = command.strip() or "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_huff"
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget(tgt)
    # break on Flush entry to set F2/mul bps early (catch first flush)
    target.BreakpointCreateByName("MshEncoderFlush")
    target.BreakpointCreateByName("MshEncoderAppendStream")
    process = target.LaunchSimple(None, None, None)
    import time
    sc = target.FindSymbols("MshEncoderFlush")
    fb = sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    cbz = fb + 0x6e0; mul = fb + 0x290
    target.BreakpointCreateByAddress(cbz); target.BreakpointCreateByAddress(mul)
    print(f"f2exact: tgt={tgt} fb=0x{fb:x}")
    lanes_ptr=None; ai=0; v3done=False
    hits=0; MAXH=80
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonBreakpoint: break
        fr=th.GetSelectedFrame(); pc=fr.GetPC()
        if pc==mul and not v3done:
            v2=fr.FindRegister("v2")
            # read 16B of v2
            try:
                d=v2.GetData()
                err=lldb.SBError()
                b=d.GetByteString(16,0) if d.IsValid() else b""
            except Exception as e:
                b=f"ERR {e}".encode()
            print(f"f2exact: V3 v2 bytes={b.hex() if isinstance(b,bytes) else b} expect=00000000010000000200000003000000")
            v3done=True
            hits+=1; process.Continue(); continue
        if pc==cbz:
            w11=fr.FindRegister("w11").GetValueAsUnsigned()
            # dump lanes at recorded ptr
            if lanes_ptr:
                err=lldb.SBError()
                lm=target.ReadMemory(lldb.SBAddress(lanes_ptr,target),192,err)
                if err.Success():
                    words=struct.unpack('<48I',lm)
                    s=sum(words[i*6+2]-8*words[i*6+3] for i in range(8)) & 0xFFFFFFFF
                    print(f"f2exact: F2 w11={w11} scalar_sum={s} match={w11==s} taken={w11==0}")
                else:
                    print(f"f2exact: F2 w11={w11} laneread-ERR")
            else:
                print(f"f2exact: F2 w11={w11} (no lanes ptr)")
            hits+=1; process.Continue(); continue
        so=target.ResolveLoadAddress(pc)
        sym=so.GetSymbol().GetName() if so.IsValid() else "?"
        if sym=="MshEncoderAppendStream":
            x1=fr.FindRegister("x1").GetValueAsUnsigned()
            ai+=1
            if ai in (1,5): lanes_ptr=x1
            print(f"f2exact: A{ai} lanes=0x{x1:x}")
            hits+=1; process.Continue(); continue
        # Flush entry or others
        process.Continue()
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("f2exact: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f f2exact.f2exact f2exact")
    print("f2exact: command installed")
