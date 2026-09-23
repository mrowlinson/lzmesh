# lanes.py — F1 lane dump at A1 (x1 mem 192B + E+0x30) + F2 sum at host addv + V2 header.
# Target lldb_huff (text1K 2000 + rnd16 2222).
import lldb
def lanes(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_huff")
    # break on Append (A1 logging) — need 1st Append per Flush only? Log all 8, dump lanes at each.
    target.BreakpointCreateByName("MshEncoderAppendStream")
    # F2 addv: host flush+0x6d8 (from flushdiff). Compute runtime: flush_base+0x6d8.
    process = target.LaunchSimple(None, None, None)
    import time
    # get flush base while alive (stopped at 1st Append? Actually 1st stop is Flush? No bp on Flush, so 1st stop is A1.)
    # Flush base via symbols:
    sc = target.FindSymbols("MshEncoderFlush")
    fb = sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    addv_rt = fb + 0x6d8
    # fmov after addv? assume +0x6dc. Break there to log w8 (sum).
    b_addv = target.BreakpointCreateByAddress(addv_rt + 4)  # insn after addv (fmov or next)
    print(f"lanes: flush_base=0x{fb:x} addv_ret_bp=0x{addv_rt+4:x}")
    hits=0; MAXH=40
    ai=0
    while hits<MAXH:
        st=process.GetState()
        if st==lldb.eStateExited: break
        if st!=lldb.eStateStopped: time.sleep(0.05); continue
        th=process.GetSelectedThread()
        if th.GetStopReason()!=lldb.eStopReasonBreakpoint: break
        fr=th.GetSelectedFrame()
        pc=fr.GetPC()
        so=target.ResolveLoadAddress(pc)
        sym=so.GetSymbol().GetName() if so.IsValid() else "?"
        if pc==addv_rt+4:
            w8=fr.FindRegister("w8").GetValueAsUnsigned()
            s0=fr.FindRegister("s0").GetValueAsUnsigned() if fr.FindRegister("s0").IsValid() else None
            print(f"lanes: F2 sum w8={w8} s0={s0}")
            hits+=1
            process.Continue(); continue
        if sym!="MshEncoderAppendStream":
            process.Continue(); continue
        x0=fr.FindRegister("x0").GetValueAsUnsigned()  # E
        x1=fr.FindRegister("x1").GetValueAsUnsigned()  # lanes
        x3=fr.FindRegister("x3").GetValueAsUnsigned()
        caller=th.GetFrameAtIndex(1).GetPC() if th.GetNumFrames()>=2 else 0
        ai+=1
        # E+0x30 u32
        err=lldb.SBError()
        e30=target.ReadMemory(lldb.SBAddress(x0+0x30,target),4,err)
        e30v=int.from_bytes(e30,'little') if err.Success() else -1
        # lanes 192B
        lm=target.ReadMemory(lldb.SBAddress(x1,target),192,err)
        lanes_hex=lm.hex() if err.Success() else "ERR"
        print(f"lanes: A{ai} caller=0x{caller:x} E=0x{x0:x} lanes=0x{x1:x} count={x3} E+0x30=0x{e30v:x}({e30v})")
        if err.Success():
            import struct
            words=struct.unpack('<48I',lm)
            # lane i base at words[i*6+3]? Layout: 24B/lane = 6 u32. SEMANTICS: +8 bitpos (w2), +12 base (w3), +16 cap (w4). +0(w0),+4(w1),+20(w5) zero.
            for i in range(8):
                w=words[i*6:(i+1)*6]
                print(f"lanes:   lane{i} w0={w[0]} w1={w[1]} bitpos={w[2]} base={w[3]} cap={w[4]} w5={w[5]}")
        # V2 header at A1 of each flush (ai==1 or 5): E+0x80..0xC4 (68B)
        if ai in (1,5):
            hm=target.ReadMemory(lldb.SBAddress(x0+0x80,target),68,err)
            if err.Success():
                import struct
                hw=struct.unpack('<17I',hm)
                print(f"lanes:   E+0x80..0xC3 = {list(hw)}")
        hits+=1
        process.Continue()
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("lanes: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f lanes.lanes lanes")
    print("lanes: command installed")
