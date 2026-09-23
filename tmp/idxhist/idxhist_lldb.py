# idxhist_lldb.py — table-index histogram logging, host libcompression.
# Own harness in-process, log-only auto-continue breakpoints + read watchpoints.
# No DTrace/Frida. Run: lldb -b -s run.lldb (see below).
import lldb
from collections import Counter

# File VMAs (unslid, host macOS 27.0 26A428 cache), own disassembly [MEASURED].
F_DECODE = 0x191751be0
F_ENCODE = 0x191752b40
SITES_DECODE = [  # (name, fileVMA, reg)
    ("A-T3", 0x191752698, "w23"),
    ("A-T1", 0x1917526a4, "w23"),
    ("A-T2", 0x1917526c8, "w23"),
    ("B-T3", 0x1917527e4, "w23"),
    ("B-T1", 0x1917527f0, "w23"),
    ("B-T2", 0x191752814, "w23"),
]
SITES_ENCODE = [
    ("T4-1", 0x19175306c, "w9"),
    ("T4-2", 0x191753328, "w9"),
    ("T4-3", 0x191753e00, "w9"),
    ("T4-4", 0x1917540bc, "w9"),
    ("T4-5", 0x1917542e8, "w12"),
    ("T4-6", 0x1917543dc, "w11"),
]
DEAD = [  # (name, fileVMA)
    ("D3a-headgap", 0x1917acbb8),
    ("D3b-tailgap", 0x1917acbec),
    ("D3c-t4gap", 0x1917acc20),
]
CTRL = [("CTRL-T1", 0x1917acbbc)]  # positive control: T1[0..3], expect hits

HISTS = {}
WPHITS = []
SLIDE = None
LAUNCH_ARGS = None

def _reg(frame, name):
    v = frame.FindRegister(name)
    if not v.IsValid():
        return None
    return v.GetValueAsUnsigned()

def bp_cb(frame, bp_loc, internal_dict):
    try:
        bid = bp_loc.GetBreakpoint().GetID()
        info = internal_dict.get(str(bid)) or CBINFO.get(bid)
        if info is None:
            return False
        name, reg = info
        val = _reg(frame, reg)
        if val is None:
            val = 0xFFFFFFFFFFFFFFFF
        HISTS[name][val & 0xFFFFFFFF] += 1
    except Exception:
        pass
    return False

CBINFO = {}

def wp_cb(frame, wp, internal_dict):
    try:
        pc = frame.GetPC()
        # backtrace pcs for attribution
        th = frame.GetThread()
        pcs = []
        for i in range(3):
            f = th.GetFrameAtIndex(i)
            pcs.append("0x%x" % f.GetPC())
        WPHITS.append((wp.GetID(), "0x%x" % pc, pcs))
    except Exception as e:
        WPHITS.append((-1, "err", [str(e)]))
    return False

def _sym_addr(target, name):
    lst = target.FindSymbols(name)
    for i in range(lst.GetSize()):
        sym = lst.GetContextAtIndex(i).GetSymbol()
        if sym.IsValid() and sym.GetName() == name:
            a = sym.GetStartAddress().GetLoadAddress(target)
            if a != lldb.LLDB_INVALID_ADDRESS:
                return a
    return None

def setup_and_run(debugger, target_name="probe_idx"):
    global SLIDE, HISTS, WPHITS, CBINFO
    HISTS = {}
    WPHITS = []
    CBINFO = {}
    debugger = debugger
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        print("ERR no target")
        return
    # stop at entry to get slide
    ebp = target.BreakpointCreateByName("main")
    proc = target.LaunchSimple(LAUNCH_ARGS, None, target.GetExecutable().GetDirectory())
    # process should be stopped at main (breakpoint, not auto-continue)
    if proc.GetState() != lldb.eStateStopped:
        print("ERR launch state %d" % proc.GetState())
        return
    dec_rt = _sym_addr(target, "msh_decode_buffer")
    enc_rt = _sym_addr(target, "msh_encode_buffer")
    if dec_rt is None or enc_rt is None:
        print("ERR sym lookup dec=%s enc=%s" % (dec_rt, enc_rt))
        return
    slide = dec_rt - F_DECODE
    SLIDE = slide
    print("SLIDE 0x%x dec_rt 0x%x enc_rt 0x%x" % (slide, dec_rt, enc_rt))
    # verify encode slide matches
    if enc_rt - F_ENCODE != slide:
        print("WARN encode slide differs 0x%x" % (enc_rt - F_ENCODE))
    # breakpoints
    for (name, fva, reg) in SITES_DECODE + SITES_ENCODE:
        rt = fva + slide
        bp = target.BreakpointCreateByAddress(rt)
        bp.SetAutoContinue(True)
        HISTS[name] = Counter()
        CBINFO[bp.GetID()] = (name, reg)
        bp.SetScriptCallbackFunction("idxhist_lldb.bp_cb")
        print("BP %d %s file 0x%x rt 0x%x reg %s locs %d" % (bp.GetID(), name, fva, rt, reg, bp.GetNumLocations()))
    # watchpoints (read-only, 4B); no auto-continue commands — stops handled in loop
    # MAIN run uses DEAD only (expect zero stops); CTRL run uses CTRL only (expect hits).
    # Select via target_name suffix: "probe_idx" -> DEAD, "probe_ctrl" -> CTRL.
    import os
    exe = target.GetExecutable().GetFilename()
    if "ctrl" in exe:
        wplist = CTRL
    else:
        wplist = DEAD
    for (name, fva) in wplist:
        rt = fva + slide
        err = lldb.SBError()
        wp = target.WatchAddress(rt, 4, True, False, err)
        if not err.Success() or not wp.IsValid():
            print("ERR wp %s rt 0x%x: %s" % (name, rt, err.GetCString()))
            continue
        print("WP %d %s file 0x%x rt 0x%x" % (wp.GetID(), name, fva, rt))
    # disable entry bp, run to exit, logging WP stops then continuing
    debugger.SetAsync(False)
    target.BreakpointDelete(ebp.GetID())
    nstops = 0
    while True:
        proc.Continue()  # sync: blocks till stop/exit
        st = proc.GetState()
        if st == lldb.eStateExited:
            break
        if st != lldb.eStateStopped:
            print("BREAK state=%d" % st)
            break
        th = proc.GetSelectedThread()
        rs = th.GetStopReason()
        if rs == lldb.eStopReasonWatchpoint:
            wid = th.GetStopReasonDataAtIndex(0)
            pc = th.GetFrameAtIndex(0).GetPC()
            pcs = []
            for i in range(3):
                try:
                    pcs.append("0x%x" % th.GetFrameAtIndex(i).GetPC())
                except Exception:
                    break
            WPHITS.append((wid, "0x%x" % pc, pcs))
            nstops += 1
            if nstops <= 20:
                print("WPSTOP wid=%d pc=0x%x bt=%s" % (wid, pc, ">".join(pcs)))
            # loop continues (resume)
            continue
        else:
            print("BREAK stopreason=%d" % rs)
            break
    print("EXIT state=%d status=%d wpstops=%d" % (proc.GetState(), proc.GetExitStatus(), nstops))
    # report
    for (name, fva, reg) in SITES_DECODE + SITES_ENCODE:
        h = HISTS.get(name, Counter())
        tot = sum(h.values())
        keys = sorted(h.keys())
        print("HIST %s n=%d distinct=%d range=%s" % (name, tot, len(keys), ("0..%d" % max(keys)) if keys else "-"))
        # full value:count pairs
        print("  " + " ".join("%d:%d" % (k, h[k]) for k in keys))
    print("WPHITS n=%d" % len(WPHITS))
    for (wid, pc, pcs) in WPHITS[:50]:
        print("  wp%d pc=%s bt=%s" % (wid, pc, ">".join(pcs)))

def __lldb_init_module(debugger, internal_dict):
    print("idxhist_lldb loaded")
