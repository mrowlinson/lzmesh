# f2v1m.py — F2 w11 at cbz (flush+0x6e0) + V1 S-header at Fetch F1. Target lldb_mini.
import lldb
def f2v1m(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    target.BreakpointCreateByName("MshDecoderFetchStream")
    process = target.LaunchSimple(None, None, None)
    import time
    sc = target.FindSymbols("MshEncoderFlush")
    fb = sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    cbz = fb + 0x6e0
    target.BreakpointCreateByAddress(cbz)
    print(f"f2v1m: flush_base=0x{fb:x} cbz=0x{cbz:x}")
    hits=0; MAXH=60; fi=0
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonBreakpoint: break
        fr=th.GetSelectedFrame(); pc=fr.GetPC()
        if pc==cbz:
            w11=fr.FindRegister("w11").GetValueAsUnsigned()
            # cbz target vs next: log w11==0 (taken=skip compaction)
            print(f"f2v1m: F2 w11(sum)={w11} taken={w11==0}")
            hits+=1
            process.Continue(); continue
        so=target.ResolveLoadAddress(pc)
        sym=so.GetSymbol().GetName() if so.IsValid() else "?"
        if sym!="MshDecoderFetchStream":
            process.Continue(); continue
        x0=fr.FindRegister("x0").GetValueAsUnsigned()
        x3=fr.FindRegister("x3").GetValueAsUnsigned(); w4=fr.FindRegister("w4").GetValueAsUnsigned()
        caller=th.GetFrameAtIndex(1).GetPC() if th.GetNumFrames()>=2 else 0
        fi+=1
        print(f"f2v1m: Fetch#{fi} S=0x{x0:x} count={x3} w4={w4} caller=0x{caller:x}")
        if fi in (1,5):  # F1 of each decode: dump S+0x00-0x1F (V1 ones?)
            err=lldb.SBError()
            m=target.ReadMemory(lldb.SBAddress(x0,target),32,err)
            if err.Success():
                import struct
                print(f"f2v1m:   S+0x00-0x1F = {list(struct.unpack('<8I',m))}")
            m2=target.ReadMemory(lldb.SBAddress(x0+0x50,target),40,err)
            if err.Success():
                import struct
                print(f"f2v1m:   S+0x50-0x77 = {struct.unpack('<8I',m2[:32]).__str__()} + {m2[32:].hex()}")
        hits+=1
        process.Continue()
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("f2v1m: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f f2v1m.f2v1m f2v1m")
    print("f2v1m: command installed")
