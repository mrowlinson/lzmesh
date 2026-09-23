"""lldb in-process helper: locate msh_encode_buffer + dump. import via `command script import`."""
import lldb, os
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc8"

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f find_msh_lldb.locate locate")

def locate(debugger, command, result, internal_dict):
    tgt = debugger.GetSelectedTarget()
    proc = tgt.GetProcess()
    th = proc.GetSelectedThread()
    fr = th.GetSelectedFrame()
    print("entry pc=%#x" % fr.GetPC(), flush=True)
    msh_entry = None
    for i in range(300):
        insns = tgt.ReadInstructions(lldb.SBAddress(fr.GetPC(), tgt), 1)
        assert insns.GetSize() == 1, "read fail @%#x" % fr.GetPC()
        ins = insns.GetInstructionAtIndex(0)
        mne = ins.GetMnemonic(tgt)
        if mne in ("br", "braa", "braaz", "bx"):
            ops = ins.GetOperands(tgt)
            print("indirect branch @%#x: %s %s" % (fr.GetPC(), mne, ops), flush=True)
            th.StepInstruction(False)
            fr = th.GetSelectedFrame()
            msh_entry = fr.GetPC()
            break
        if mne == "ret":
            print("hit ret?!", flush=True)
            return
        th.StepInstruction(mne == "bl")
        fr = th.GetSelectedFrame()
    print("msh_entry=%#x" % (msh_entry or 0), flush=True)
    assert msh_entry, "not found"
    out = open(os.path.join(D, "host_msh.objdump.txt"), "w")
    addr, end = msh_entry, msh_entry + 0x8000
    while addr < end:
        insns = tgt.ReadInstructions(lldb.SBAddress(addr, tgt), 256)
        if insns.GetSize() == 0:
            out.write("%#x: <unreadable>\n" % addr)
            addr += 4
            continue
        for j in range(insns.GetSize()):
            ins = insns.GetInstructionAtIndex(j)
            a = ins.GetAddress().GetLoadAddress(tgt)
            out.write("%#x: %s %s\n" % (a, ins.GetMnemonic(tgt), ins.GetOperands(tgt)))
            addr += ins.GetByteSize()
    out.close()
    print("dumped host_msh.objdump.txt", flush=True)
