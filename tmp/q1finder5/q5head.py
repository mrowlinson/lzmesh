#!/usr/bin/env python3
"""q5cal.py — lldb-driven calibration: hash-site regs per visit. Run via: lldb -b -o 'command script import ./q5cal.py' -o 'script q5cal.run()'"""
import lldb, struct, sys

CELL = "inputs/cal.bin"
TAG = "cal"

def u64(b, o):
    return struct.unpack_from("<Q", b, o)[0]

def run(cell=None, tag=None):
    global CELL, TAG
    if cell: CELL = cell
    if tag: TAG = tag
    with open(CELL, "rb") as f:
        data = f.read()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget("./qh5")
    li = tgt.GetLaunchInfo()
    li.SetArguments(["enc", CELL, "out/"+TAG+".lz", "0xE05"], True)
    li.SetWorkingDirectory("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder5")
    err = lldb.SBError()
    tgt.BreakpointCreateByName("compression_encode_buffer")
    proc = tgt.Launch(li, err)
    assert err.Success(), err
    assert proc.state == lldb.eStateStopped, proc.state
    for bp in tgt.breakpoint_iter(): tgt.BreakpointDelete(bp.id)
    lib = None
    for mod in tgt.modules:
        if "libcompression" in str(mod.file):
            lib = mod; break
    assert lib is not None, "no libcompression"
    text_base = None
    for sec in lib.section_iter():
        for i in range(sec.GetNumSubSections()):
            sub = sec.GetSubSectionAtIndex(i)
            if sub.name == "__text":
                text_base = sub.GetLoadAddress(tgt); break
    func = text_base + 45952
    mem = proc.ReadMemory(func + 512, 1536, err)
    assert err.Success(), err
    pat = bytes([0x0A, 0x7D, 0x07, 0x9B])
    i = bytes(mem).find(pat)
    assert i >= 0, "mul pattern not found"
    site = func + 512 + i
    # verify full 24B
    expect = bytes([0x0A,0x7D,0x07,0x9B,0x4D,0x25,0xD9,0x9A,0x0A,0x7D,0x1E,0x9B,
                    0x4E,0x25,0xD9,0x9A,0x0A,0x7D,0x01,0x1B,0x4F,0x7D,0x14,0x53])
    got = bytes(proc.ReadMemory(site, 24, err))
    addrlog = open("logs/q5-"+TAG+"-addr.log", "w")
    addrlog.write("text_base=0x%x func=0x%x site=0x%x pat_off=%d match24=%s\n" % (
        text_base, func, site, i, got == expect))
    addrlog.write("site_bytes=" + got.hex(" ") + "\n")
    # disasm slice for record
    ci = dbg.GetCommandInterpreter()
    res = lldb.SBCommandReturnObject()
    ci.HandleCommand("dis -s 0x%x -c 12" % site, res)
    addrlog.write(res.GetOutput())
    addrlog.close()
    bp = tgt.BreakpointCreateByAddress(site + 36)
    assert bp.IsValid() and bp.num_locations > 0
    out = open("logs/q5-"+TAG+".log", "w")
    out.write("# text=0x%x func=0x%x site=0x%x\n" % (text_base, func, site))
    n = 0
    proc.Continue()
    while n < 60000:
        st = proc.state
        if st == lldb.eStateExited or st == lldb.eStateCrashed:
            out.write("# end state=%d\n" % st); break
        th = proc.GetSelectedThread()
        if th.stop_reason != lldb.eStopReasonBreakpoint:
            proc.Continue(); continue
        fr = th.GetFrameAtIndex(0)
        def R(r):
            return fr.FindRegister(r).GetValueAsUnsigned()
        x8, x13, x14 = R("x8"), R("x13"), R("x14")
        w15 = R("x15") & 0xFFFFFFFF
        x25, x28 = R("x25"), R("x28")
        hd1, hd2, hd3 = R("x12") & 0xFFFFFFFF, R("x11") & 0xFFFFFFFF, R("x10") & 0xFFFFFFFF
        # confirm x28=pos: word at data[x28:x28+8] vs x8
        ok = "?"
        if 0 <= x28 <= len(data) - 8:
            ok = "W" if u64(data, x28) == (x8 & 0xFFFFFFFFFFFFFFFF) else "wFAIL"
        out.write("%d %d 0x%x %d %d %d %d %d %d %d %s\n" % (n, x28, x8, x13, x14, w15, x25, hd1, hd2, hd3, ok))
        n += 1
        proc.Continue()
    out.close()
    print("CAL-DONE hits=%d site=0x%x" % (n, site))
    lldb.SBDebugger.Destroy(dbg)
