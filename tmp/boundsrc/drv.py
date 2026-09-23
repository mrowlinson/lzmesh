"""boundsrc lldb driver (own code). usage:
  lldb -b -o 'command script import drv_verify.py' -- harness bin512k   (mode via env DRV_MODE)
modes: verify | log
reads: DRV_MODE, DRV_ARG (harness arg), DRV_LOG (log path for log mode)
"""
import lldb
import os
import struct

BASE = 0x191747000
TABLE = 0x1917acc24
# (name, unslid_addr, len_reg, d_reg, lim_reg, take_cond)
# take_cond: 'C0' taken iff C==0 (b.lo), 'C1' taken iff C==1 (b.hs); taken-target role noted
SITES = [
    ("J12", 0x191753334, "w8", "w21", "w9", "C1-reject"),
    ("J34", 0x1917540c8, "w8", "w26", "w9", "C1-reject"),
    ("H5",  0x1917542f4, "w21", "w11", "w12", "C0-take"),
    ("H6",  0x1917543e8, "w21", "w11", "w13", "C1-reject"),
]
EXPECT_OPCODE = {  # u32 at branch site (file bytes)
    "J12": 0x54000E82, "J34": 0x54001C82, "H5": 0x540007C3, "H6": 0x54000202,
}


def slide_of(target):
    for m in target.modules:
        if m.file.basename == "libcompression.dylib":
            for s in m.sections:
                if s.name == "__TEXT":
                    return s.GetLoadAddress(target) - BASE, m
    return None, None


def run(debugger):
    mode = os.environ.get("DRV_MODE", "verify")
    harness = os.environ.get("DRV_HARNESS", "")
    arg = os.environ.get("DRV_ARG", "bin512k")
    logpath = os.environ.get("DRV_LOG", "")
    debugger.SetAsync(False)
    target = debugger.CreateTarget(harness)
    if not target.IsValid():
        print("DRV: bad target");
        return
    # stop at encode entry first (exported symbol, resolves on load)
    entry = target.BreakpointCreateByName("compression_encode_buffer")
    entry.SetOneShot(True)
    err = lldb.SBError()
    proc = target.LaunchSimple([arg], None, os.path.dirname(harness) or ".")
    if err.Fail() or not proc.IsValid():
        print("DRV: launch fail", err);
        return
    def mem_bytes(addr, size):
        res = lldb.SBCommandReturnObject()
        debugger.GetCommandInterpreter().HandleCommand(
            "memory read -c %d -f x -s 1 %#x" % (size, addr), res)
        out = res.GetOutput()
        bs = []
        for tok in out.replace(":", " ").split():
            if tok.startswith("0x") and len(tok) == 4:
                try:
                    bs.append(int(tok, 16))
                except ValueError:
                    pass
        return bytes(bs[:size]) if len(bs) >= size else None
    slide, mod = slide_of(target)
    print("DRV: libcompression slide = %#x" % slide)
    print("DRV: table runtime = %#x" % (TABLE + slide))
    # verify table bytes live
    tb = mem_bytes(TABLE + slide, 28)
    vals = struct.unpack("<7I", tb) if tb else ()
    print("DRV: live table u32 = %s" % (list(vals),))
    print("DRV: live table hex = %s" % (" ".join("%08x" % v for v in vals),))
    # verify site bytes + set breakpoints
    for (name, addr, lr, dr, mr, cond) in SITES:
        rt = addr + slide
        sb = mem_bytes(rt, 4)
        op = struct.unpack("<I", sb)[0] if sb else 0
        ok = "OK" if op == EXPECT_OPCODE[name] else "MISMATCH"
        print("DRV: site %s rt=%#x opcode=%08x expect=%08x %s" % (name, rt, op, EXPECT_OPCODE[name], ok))
        bp = target.BreakpointCreateByAddress(rt)
        bp.SetOneShot(False)
    bps = [target.breakpoints[-len(SITES) + i] for i in range(len(SITES))]
    if mode == "verify":
        # stop at first hit of each site: print regs + bt once, then disable that bp
        seen = set()
        target.LaunchSimple  # noop
        while len(seen) < len(SITES):
            proc.Continue()
            if proc.exit_state != lldb.eStateExited and proc.GetState() != lldb.eStateStopped:
                break
            th = proc.GetSelectedThread()
            if not th.IsValid() or th.stop_reason != lldb.eStopReasonBreakpoint:
                if proc.GetState() == lldb.eStateExited:
                    print("DRV: process exited, seen=%s" % sorted(seen))
                    break
                continue
            bid = th.GetStopReasonDataAtIndex(0)
            idx = None
            for i, bp in enumerate(bps):
                if bp.GetID() == bid:
                    idx = i
            if idx is None or idx in seen:
                continue
            name, addr, lr, dr, mr, cond = SITES[idx]
            fr = th.GetSelectedFrame()
            regs = fr.GetRegisters().GetFirstValueByName("General Purpose Registers")
            def rv(nm):
                v = regs.GetChildMemberWithName(nm)
                return v.GetValueAsUnsigned() if v.IsValid() else None
            print("DRV: FIRSTHIT %s pc=%#x %s=%s %s=%s %s=%s cpsr=%#x" % (
                name, fr.GetPC(), lr, rv(lr), dr, rv(dr), mr, rv(mr), rv("cpsr")))
            print("DRV: BT-%s:" % name)
            for f in th.frames[:6]:
                print("DRV:   #%d pc=%#x %s %s" % (f.idx, f.GetPC(), f.GetFunctionName() or "?", f.GetSymbol().GetName() if f.GetSymbol() else "?"))
            seen.add(idx)
            bps[idx].SetEnabled(False)
            if len(seen) < len(SITES):
                continue
        print("DRV: verify done seen=%s" % sorted(seen))
    else:
        # log mode: python callback per hit (auto-continues)
        import drv as drvmod
        for i, bp in enumerate(bps):
            bp.SetScriptCallbackFunction("drv.cb_%s" % SITES[i][0])
        print("DRV: logging...", flush=True)
        proc.Continue()
        print("DRV: log run ended state=%s counts=%s" % (proc.GetState(), drvmod.COUNTS))
    if proc.IsValid() and proc.GetState() != lldb.eStateExited:
        proc.Kill()


COUNTS = {}


def _cb(frame, bp_loc, name, lr, dr, mr):
    COUNTS[name] = COUNTS.get(name, 0) + 1
    l = frame.FindRegister(lr).GetValueAsUnsigned()
    d = frame.FindRegister(dr).GetValueAsUnsigned()
    m = frame.FindRegister(mr).GetValueAsUnsigned()
    c = frame.FindRegister("cpsr").GetValueAsUnsigned()
    print("HIT %s len=%d d=%d lim=%d C=%d" % (name, l, d, m, (c >> 29) & 1), flush=True)
    if sum(COUNTS.values()) % 100000 == 0:
        print("DRV: progress %s" % (COUNTS,), flush=True)
    return False


def cb_J12(frame, bp_loc, extra, internal):
    return _cb(frame, bp_loc, "J12", "w8", "w21", "w9")


def cb_J34(frame, bp_loc, extra, internal):
    return _cb(frame, bp_loc, "J34", "w8", "w26", "w9")


def cb_H5(frame, bp_loc, extra, internal):
    return _cb(frame, bp_loc, "H5", "w21", "w11", "w12")


def cb_H6(frame, bp_loc, extra, internal):
    return _cb(frame, bp_loc, "H6", "w21", "w11", "w13")


def __lldb_init_module(debugger, internal_dict):
    run(debugger)
