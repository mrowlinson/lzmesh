# fmovrbit.py — find host fmov in Flush + rbit addrs in Encode (offsets + shapes).
import lldb
def fmovrbit(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_huff")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    def base(sym):
        sc = target.FindSymbols(sym)
        return sc.GetContextAtIndex(0).GetSymbol().GetStartAddress().GetLoadAddress(target)
    fb=base("MshEncoderFlush"); ab=base("MshEncoderAppendStream")
    eb=base("msh_encode_buffer")
    # flush: print all insns from +0x6d0 to +0x700 (F2 tail) with offsets
    for off in range(0x6d0, 0x710, 4):
        ins=target.ReadInstructions(lldb.SBAddress(fb+off,target),1)
        if ins.GetSize()>0:
            i0=ins.GetInstructionAtIndex(0)
            print(f"fmovrbit: flush+0x{off:x} {i0.GetMnemonic(target)} {i0.GetOperands(target)}")
    # encode rbits: scan full encode for rbit, print offset + next 4 insns shapes
    n=(fb-eb)//4
    insns=target.ReadInstructions(lldb.SBAddress(eb,target),n)
    cnt=0
    for j in range(insns.GetSize()):
        m=insns.GetInstructionAtIndex(j).GetMnemonic(target)
        if m=="rbit":
            cnt+=1
            if cnt<=3 or cnt>19:  # first 3 + last 3
                print(f"fmovrbit: rbit#{cnt} encode+0x{j*4:x}")
                for k in range(6):
                    ii=insns.GetInstructionAtIndex(j-1+k) if j-1+k>=0 else None
                    if ii is not None:
                        print(f"fmovrbit:   +0x{(j-1+k)*4:x} {ii.GetMnemonic(target)} {ii.GetOperands(target)}")
    print(f"fmovrbit: rbit_total={cnt}")
    if process.GetState()!=lldb.eStateExited:
        process.Kill()
    print("fmovrbit: done")
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f fmovrbit.fmovrbit fmovrbit")
    print("fmovrbit: command installed")
