"""idx2_count.py — own lldb counter, no sibling code read.
setup_decode/setup_encode/setup_all create addr breakpoints with py callbacks.
Watchpoints via setup_watch. dump writes histograms. No per-hit I/O.
Regs: decode w23; T4-1..4 w9; T4-5 w12; T4-6 w11.
"""
import collections

SLIDE = 0x4bbc000
FILE_SITES = {
 "A-T3": (0x191752698, "w23"), "A-T1": (0x1917526a4, "w23"), "A-T2": (0x1917526c8, "w23"),
 "B-T3": (0x1917527e4, "w23"), "B-T1": (0x1917527f0, "w23"), "B-T2": (0x191752814, "w23"),
 "T4-1": (0x19175306c, "w9"), "T4-2": (0x191753328, "w9"), "T4-3": (0x191753e00, "w9"),
 "T4-4": (0x1917540bc, "w9"), "T4-5": (0x1917542e8, "w12"), "T4-6": (0x1917543dc, "w11"),
}
FILE_WP = {
 "D3a": 0x1917acbb8, "D3b": 0x1917acbec, "D3c": 0x1917acc20, "CTRL-T1": 0x1917acbbc,
}
COUNTS = {k: collections.Counter() for k in FILE_SITES}
WPCOUNTS = {k: 0 for k in FILE_WP}
WPHITS = {k: [] for k in FILE_WP}  # first few pcs

def _rt(f): return f + SLIDE

def _mk_cb(site, reg):
    def cb(frame, bp_loc, d):
        try:
            v = frame.FindRegister(reg).GetValueAsUnsigned()
            COUNTS[site][int(v) & 0xFFFFFFFF] += 1
        except Exception:
            pass
        return False  # auto-continue, no stop
    cb.__name__ = f"cb_{site.replace('-','_').replace('/','_')}"
    return cb

# prebuild callbacks (lldb needs named funcs)
cb_A_T3 = _mk_cb("A-T3", "w23"); cb_A_T1 = _mk_cb("A-T1", "w23"); cb_A_T2 = _mk_cb("A-T2", "w23")
cb_B_T3 = _mk_cb("B-T3", "w23"); cb_B_T1 = _mk_cb("B-T1", "w23"); cb_B_T2 = _mk_cb("B-T2", "w23")
cb_T4_1 = _mk_cb("T4-1", "w9"); cb_T4_2 = _mk_cb("T4-2", "w9"); cb_T4_3 = _mk_cb("T4-3", "w9")
cb_T4_4 = _mk_cb("T4-4", "w9"); cb_T4_5 = _mk_cb("T4-5", "w12"); cb_T4_6 = _mk_cb("T4-6", "w11")
CB = {"A-T3": cb_A_T3, "A-T1": cb_A_T1, "A-T2": cb_A_T2, "B-T3": cb_B_T3,
      "B-T1": cb_B_T1, "B-T2": cb_B_T2, "T4-1": cb_T4_1, "T4-2": cb_T4_2,
      "T4-3": cb_T4_3, "T4-4": cb_T4_4, "T4-5": cb_T4_5, "T4-6": cb_T4_6}

def _target():
    import lldb
    return lldb.debugger.GetSelectedTarget()

def _setup(sites):
    t = _target()
    out = []
    for s in sites:
        f, reg = FILE_SITES[s]
        bp = t.BreakpointCreateByAddress(_rt(f))
        bp.SetScriptCallbackFunction(f"idx2_count.{CB[s].__name__}")
        bp.SetAutoContinue(True)
        out.append(f"{s} id={bp.GetID()} addr={_rt(f):#x} en={bp.IsEnabled()}")
    return "\n".join(out)

def setup_decode():
    return _setup(["A-T3","A-T1","A-T2","B-T3","B-T1","B-T2"])

def setup_encode():
    return _setup(["T4-1","T4-2","T4-3","T4-4","T4-5","T4-6"])

def setup_all():
    return _setup(list(FILE_SITES.keys()))

def _wp_cb(frame, wp, d):
    # identify which wp by address
    try:
        addr = wp.GetHitAddress() if hasattr(wp, "GetHitAddress") else 0
    except Exception:
        addr = 0
    # fallback: match by wp id order is fragile; instead caller binds site via closure
    return False

def _mk_wpcb(site):
    def cb(frame, wp, d):
        WPCOUNTS[site] += 1
        if len(WPHITS[site]) < 5:
            try: WPHITS[site].append(hex(frame.GetPC()))
            except Exception: pass
        return False
    cb.__name__ = f"wpcb_{site.replace('-','_')}"
    return cb

WPCB = {k: _mk_wpcb(k) for k in FILE_WP}
wpcb_D3a = WPCB["D3a"]; wpcb_D3b = WPCB["D3b"]; wpcb_D3c = WPCB["D3c"]; wpcb_CTRL_T1 = WPCB["CTRL-T1"]

def setup_watch():
    import lldb
    t = _target()
    out = []
    for site, f in FILE_WP.items():
        err = lldb.SBError()
        # read watch, 4B (read=True, write=False); no py cb via SB (unsupported) —
        # caller attaches via `watchpoint command add -s python -F ...`
        wp = t.WatchAddress(_rt(f), 4, True, False, err)
        if not err.Success() or not wp.IsValid():
            out.append(f"{site} FAIL {err}")
            continue
        out.append(f"{site} wpid={wp.GetID()} addr={_rt(f):#x}")
    return "\n".join(out)

def reset():
    for k in COUNTS: COUNTS[k].clear()
    for k in WPCOUNTS: WPCOUNTS[k] = 0; WPHITS[k] = []
    return "reset ok"

def fmt_hist(c):
    if not c: return "n=0"
    n = sum(c.values())
    parts = " ".join(f"{k}:{c[k]}" for k in sorted(c))
    return f"n={n}: {parts}"

def dump(path="idx2_hist.txt"):
    lines = []
    for s in ["A-T3","A-T1","A-T2","B-T3","B-T1","B-T2","T4-1","T4-2","T4-3","T4-4","T4-5","T4-6"]:
        lines.append(f"{s} {fmt_hist(COUNTS[s])}")
    for s in ["D3a","D3b","D3c","CTRL-T1"]:
        lines.append(f"WP-{s} n={WPCOUNTS[s]} pcs={' '.join(WPHITS[s])}")
    open(path, "w").write("\n".join(lines) + "\n")
    return "\n".join(lines)
