# resolve.py — re-run watches, resolve module/symbol/offset + 1-insn mnemonic per PC.
import lldb

def resolve(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    import time
    # skip decode1
    process.Continue()
    for _ in range(200):
        st = process.GetState()
        if st == lldb.eStateStopped: break
        if st == lldb.eStateExited: print("resolve: exited early"); return
        time.sleep(0.05)
    th = process.GetSelectedThread(); fr = th.GetSelectedFrame()
    dst = fr.FindRegister("x0").GetValueAsUnsigned()
    src = fr.FindRegister("x2").GetValueAsUnsigned()
    ssz = fr.FindRegister("x3").GetValueAsUnsigned()
    print(f"resolve: decode2 dst=0x{dst:x} src=0x{src:x} ssz={ssz}")
    # module list while alive
    for m in target.modules:
        n = m.GetFileSpec().GetFilename()
        if n and ("compress" in n or "system" in n or "mini" in n):
            print(f"resolve: module {n} ASLR-slide-text={hex(m.GetObjectFileHeaderAddress().GetLoadAddress(target))}")
    br.SetEnabled(False)
    err = lldb.SBError()
    w1 = target.WatchAddress(dst+4096, 8, False, True, err)
    w2 = target.WatchAddress(dst+32768, 8, False, True, err)
    mid = ssz//2 if ssz>8 else 4
    r1 = target.WatchAddress(src, 8, True, False, err)
    r2 = target.WatchAddress(src+mid, 8, True, False, err)
    pcs = {}
    process.Continue()
    hits=0
    while hits < 600:
        st = process.GetState()
        if st == lldb.eStateExited: break
        if st != lldb.eStateStopped: time.sleep(0.05); continue
        th = process.GetSelectedThread()
        if th.GetStopReason() == lldb.eStopReasonWatchpoint:
            pc = th.GetFrameAtIndex(0).GetPC()
            pcs[pc]=pcs.get(pc,0)+1
            hits+=1
            process.Continue()
        else: break
    print(f"resolve: distinct_pc={len(pcs)} total={hits}")
    for pc, c in sorted(pcs.items(), key=lambda kv:-kv[1]):
        so = target.ResolveLoadAddress(pc)
        mod = so.GetModule().GetFileSpec().GetFilename() if so.IsValid() else "?"
        sym = so.GetSymbol().GetName() if so.IsValid() and so.GetSymbol().IsValid() else "?"
        sec = so.GetSection().GetName() if so.IsValid() and so.GetSection().IsValid() else "?"
        # file addr = load - slide; get via SO address
        faddr = so.GetFileAddress() if so.IsValid() else 0
        # 1 insn mnemonic+operands shape
        insns = target.ReadInstructions(lldb.SBAddress(pc, target), 1)
        shape = "?"
        if insns.GetSize()>0:
            i0 = insns.GetInstructionAtIndex(0)
            shape = f"{i0.GetMnemonic(target)} {i0.GetOperands(target)}"
        print(f"resolve: pc=0x{pc:x} file=0x{faddr:x} mod={mod} sec={sec} sym={sym} x{c} :: {shape}")
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("resolve: done")

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f resolve.resolve resolve")
    print("resolve: command installed")
