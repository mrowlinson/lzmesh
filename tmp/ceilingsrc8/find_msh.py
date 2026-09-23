#!/usr/bin/env python3
"""locate host msh_encode_buffer by stepping dispatcher; dump disasm to file."""
import lldb, os, sys
D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)
open(os.path.join(D, "t16403.bin"), "rb").close()
dbg = lldb.SBDebugger.Create()
dbg.SetAsync(False)
tgt = dbg.CreateTarget(os.path.join(D, "probe"))
assert tgt.IsValid(), "no target"
bp = tgt.BreakpointCreateByName("compression_encode_buffer")
print("bp locs:", bp.GetNumLocations(), flush=True)
err = lldb.SBError()
proc = tgt.LaunchSimple(["5", "t16403.bin", "lldb_out.lz"], None, D)
th = proc.GetSelectedThread()
fr = th.GetSelectedFrame()
print("entry pc=%#x" % fr.GetPC(), flush=True)
msh_entry = None
for i in range(300):
    insns = tgt.ReadInstructions(fr.GetPC(), 1)
    assert insns.GetSize() == 1, "read fail @%#x" % fr.GetPC()
    ins = insns.GetInstructionAtIndex(0)
    try:
        mne = ins.GetMnemonic(tgt)
    except TypeError:
        mne = ins.GetMnemonic()
    if mne in ("br", "braa", "braaz", "braaz", "bx"):
        try:
            ops = ins.GetOperands(tgt)
        except TypeError:
            ops = ins.GetOperands()
        print(f"indirect branch @{fr.GetPC():#x}: {mne} {ops}", flush=True)
        th.StepInstruction(False)
        fr = th.GetSelectedFrame()
        msh_entry = fr.GetPC()
        break
    if mne == "ret":
        print("hit ret, dispatcher returned?!", flush=True)
        sys.exit(1)
    th.StepInstruction(mne == "bl")  # step over calls
    fr = th.GetSelectedFrame()
print("msh_entry=%#x" % (msh_entry or 0), flush=True)
assert msh_entry, "not found"
# dump 0x8000 bytes of disasm
out = open(os.path.join(D, "host_msh.objdump.txt"), "w")
addr = msh_entry
end = msh_entry + 0x8000
while addr < end:
    insns = tgt.ReadInstructions(addr, 256)
    if insns.GetSize() == 0:
        out.write("%#x: <unreadable>\n" % addr)
        addr += 4
        continue
    for j in range(insns.GetSize()):
        ins = insns.GetInstructionAtIndex(j)
        try:
            mne, ops = ins.GetMnemonic(tgt), ins.GetOperands(tgt)
        except TypeError:
            mne, ops = ins.GetMnemonic(), ins.GetOperands()
        a = ins.GetAddress().GetFileAddress()
        out.write("%#x: %s %s\n" % (a, mne, ops))
        addr += ins.GetByteSize()
print("dumped to host_msh.objdump.txt", flush=True)
proc.Kill()
lldb.SBDebugger.Destroy(dbg)
