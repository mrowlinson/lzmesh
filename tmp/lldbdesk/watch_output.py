"""watch_output.py — output-cursor write watchpoint driver for 03 §7.5.

Usage inside lldb (batch or interactive):
  command script import /Users/mrowlinson/Projects/LZMESH/tmp/re/lldbdesk/watch_output.py
  wo <addr_expr> <logpath> [size=8] [maxhits_per_arm=0] [rearm_csv=""] [hit_cap=100000]
  wo_status
  wo_rearm <addr_expr> [size]
  wo_next
  wo_summary [logpath]

addr_expr evaluated in stopped frame (e.g. &out, (char*)$x0, 0x1234).
logpath: one line per hit (hit/pc/ret/new/wp/waddr) + summary.
size: 1/2/4/8; addr auto-aligned down. hw limit ~4 watchpoints total.
maxhits_per_arm + rearm_csv ("4096,32768"): auto re-arm base+off after K hits.
hit_cap: safety bound on total stops (prevents runaway on hot cells).

Mechanics: synchronous continue-loop. lldb-2103 SBWatchpoint exposes NO
SetScriptCallbackFunction/SetAutoContinue, so the driver issues SB
proc.Continue() (NOT CLI `continue`: after a nested `run` the interpreter
has no current process and CLI continue is a silent no-op), inspects each
stop (watchpoint => log + maybe re-arm; other => note), repeats until
exit/crash/cap. Distinct return addrs = copy-loop inventory.
"""
try:
    import lldb
except ImportError:
    lldb = None  # syntax-check outside lldb

import shlex
import os

_WO_LOG = set()
_WO_LOGFILE = None
_WO_HITS = 0
_WO_ARM_HITS = 0
_WO_BASE = 0
_WO_SIZE = 8
_WO_REARM = []
_WO_REARM_IDX = -1
_WO_MAXHITS = 0
_WO_WP_ID = None
_WO_WP_ADDR = 0
_WO_TARGET = None
_WO_MAIN_BP = None
_WO_OTHER_STOPS = 0


def _resolve_addr(debugger, expr):
    target = debugger.GetSelectedTarget()
    proc = target.GetProcess() if target and target.IsValid() else None
    if proc and proc.IsValid():
        thread = proc.GetSelectedThread()
        if thread and thread.IsValid():
            frame = thread.GetSelectedFrame()
            if frame and frame.IsValid():
                v = frame.EvaluateExpression(expr)
                if v and v.IsValid():
                    try:
                        u = v.GetValueAsUnsigned()
                        err = v.GetError()
                        if err is None or err.Success():
                            return u
                    except Exception:
                        pass
    try:
        return int(expr.strip(), 0)
    except Exception:
        return None


def _align(addr, size):
    if size not in (1, 2, 4, 8):
        return None
    return addr & ~(size - 1)


def _create_write_wp(target, addr, size):
    """Plain-write watchpoint (type w: fires on EVERY store).
    MUST use WatchpointCreateByAddress + SBWatchpointOptions. The older
    SBTarget.WatchAddress(read,modify) maps to type m (modify = fires only
    when the stored value DIFFERS), which silently drops value-identical
    stores (measured 7/8 on a memset-then-copy pattern). Never use it.
    """
    err = lldb.SBError()
    try:
        opts = lldb.SBWatchpointOptions()
        opts.SetWatchpointTypeWrite(True)
        opts.SetWatchpointTypeRead(False)
        wp = target.WatchpointCreateByAddress(addr, size, opts, err)
        if wp is not None and wp.IsValid() and err.Success():
            return wp
        print(f"wo: WatchpointCreateByAddress failed: {err.GetCString()}")
    except Exception as e:
        print(f"wo: create raised: {e}")
    return None


def _write_log(line):
    if _WO_LOGFILE:
        with open(_WO_LOGFILE, "a") as f:
            f.write(line + "\n")


def _log_hit(thread):
    global _WO_HITS, _WO_ARM_HITS, _WO_LOG
    _WO_HITS += 1
    _WO_ARM_HITS += 1
    try:
        frame = thread.GetFrameAtIndex(0)
        pc = frame.GetPC()
    except Exception:
        pc = 0
    try:
        ret = thread.GetFrameAtIndex(1).GetPC() if thread.GetNumFrames() > 1 else pc
    except Exception:
        ret = pc
    is_new = ret not in _WO_LOG
    _WO_LOG.add(ret)
    line = (f"hit={_WO_HITS} arm_hits={_WO_ARM_HITS} pc={pc:#x} ret={ret:#x} "
            f"new={int(is_new)} wp={_WO_WP_ID} waddr={_WO_WP_ADDR:#x}")
    print(line, flush=True)
    _write_log(line)


def _maybe_rearm(target):
    """Auto re-arm if per-arm budget spent and offsets remain. Returns True if rearmed."""
    global _WO_REARM_IDX, _WO_ARM_HITS, _WO_WP_ID, _WO_WP_ADDR
    if not (_WO_MAXHITS > 0 and _WO_ARM_HITS >= _WO_MAXHITS):
        return False
    nxt = _WO_REARM_IDX + 1
    if nxt >= len(_WO_REARM):
        return False
    new_addr = _align(_WO_BASE + _WO_REARM[nxt], _WO_SIZE)
    if _WO_WP_ID is not None:
        try:
            target.DeleteWatchpoint(_WO_WP_ID)
        except Exception:
            pass
    wp = _create_write_wp(target, new_addr, _WO_SIZE)
    if wp is None:
        msg = f"# rearm FAILED at {new_addr:#x}; continuing without watchpoint"
        print(msg, flush=True)
        _write_log(msg)
        _WO_WP_ID = None
        return False
    wp.SetEnabled(True)
    _WO_WP_ID = wp.GetID()
    _WO_WP_ADDR = new_addr
    _WO_REARM_IDX = nxt
    _WO_ARM_HITS = 0
    msg = f"# rearmed to {new_addr:#x} (off={_WO_REARM[nxt]}) wp={_WO_WP_ID}"
    print(msg, flush=True)
    _write_log(msg)
    return True


def _sb_continue(target):
    """Resume via SB API. MUST NOT use HandleCommand('continue'): after a
    nested HandleCommand('run') the interpreter has no current process and
    CLI continue fails with 'Command requires a current process' (silent
    no-op loop). SB Continue() operates on the explicit object. Returns
    (proc, errstr_or_None)."""
    proc = target.GetProcess()
    if proc is None or not proc.IsValid():
        return None, "no-process"
    err = proc.Continue()
    if err.Fail():
        return proc, f"continue-failed: {err.GetCString()}"
    return target.GetProcess(), None


def _drive_loop(debugger, target, hit_cap):
    """continue/stop loop until exit/crash/cap. Returns end reason string."""
    global _WO_OTHER_STOPS
    old_async = debugger.GetAsync()
    debugger.SetAsync(False)  # SB Continue() must block to next stop
    try:
        return _drive_loop_inner(debugger, target, hit_cap)
    finally:
        debugger.SetAsync(old_async)


def _drive_loop_inner(debugger, target, hit_cap):
    global _WO_OTHER_STOPS
    stops = 0
    while True:
        stops += 1
        if stops > hit_cap:
            msg = f"# STOP: hit_cap {hit_cap} reached (hits={_WO_HITS})"
            print(msg, flush=True)
            _write_log(msg)
            return "cap"
        proc, cerr = _sb_continue(target)
        if cerr == "no-process":
            return "no-process"
        if cerr:
            msg = f"# STOP: {cerr}"
            print(msg, flush=True)
            _write_log(msg)
            return cerr
        if proc is None or not proc.IsValid():
            return "no-process"
        st = proc.GetState()
        if st == lldb.eStateExited:
            return f"exited status={proc.GetExitStatus()}"
        if st == lldb.eStateCrashed:
            msg = "# STOP: process crashed"
            print(msg, flush=True)
            _write_log(msg)
            return "crashed"
        if st != lldb.eStateStopped:
            msg = f"# STOP: unexpected state {st}"
            print(msg, flush=True)
            _write_log(msg)
            return f"state-{st}"
        thread = proc.GetSelectedThread()
        if thread is None or not thread.IsValid():
            _WO_OTHER_STOPS += 1
            continue
        reason = thread.GetStopReason()
        if reason == lldb.eStopReasonWatchpoint:
            _log_hit(thread)
            _maybe_rearm(target)
        elif reason == lldb.eStopReasonBreakpoint:
            try:
                bid = thread.GetStopReasonDataAtIndex(0)
            except Exception:
                bid = -1
            _WO_OTHER_STOPS += 1
            msg = f"# note: breakpoint {bid} stop (not counted), continuing"
            print(msg, flush=True)
            _write_log(msg)
        else:
            _WO_OTHER_STOPS += 1
            msg = f"# note: stop reason {reason} (not counted), continuing"
            print(msg, flush=True)
            _write_log(msg)


def _summary_line(end):
    return (f"# SUMMARY end={end} hits={_WO_HITS} distinct_ret={len(_WO_LOG)} "
            f"other_stops={_WO_OTHER_STOPS}")


def _finish(end):
    print(f"wo: done {end} hits={_WO_HITS} distinct_ret={len(_WO_LOG)}", flush=True)
    _write_log(_summary_line(end))
    for r in sorted(_WO_LOG):
        _write_log(f"# ret {r:#x}")


def _ensure_stopped(debugger, main_sym="main"):
    """Returns (proc, frame, main_bp_id_or_None). Launches at main if needed."""
    target = debugger.GetSelectedTarget()
    if not target or not target.IsValid():
        print("wo: no target; run `target create <exe>` first")
        return None, None, None
    proc = target.GetProcess()
    if proc and proc.IsValid() and proc.GetState() not in (
        lldb.eStateExited, lldb.eStateCrashed, lldb.eStateInvalid, lldb.eStateUnloaded,
    ):
        if proc.GetState() == lldb.eStateStopped:
            th = proc.GetSelectedThread()
            return proc, th.GetSelectedFrame() if th else None, None
        print(f"wo: process state {proc.GetState()}, expecting stopped; interrupt first")
        return None, None, None
    bp = target.BreakpointCreateByName(main_sym)
    print(f"wo: set {main_sym} bp {bp.GetID()}, launching...")
    debugger.HandleCommand("run")
    proc = target.GetProcess()
    if not proc or not proc.IsValid() or proc.GetState() == lldb.eStateExited:
        print("wo: launch failed or exited immediately")
        return None, None, None
    th = proc.GetSelectedThread()
    return proc, th.GetSelectedFrame() if th else None, bp.GetID()


def _arm(debugger, addr, size):
    """Create+enable write wp, update globals. Returns err string or None."""
    global _WO_WP_ID, _WO_WP_ADDR, _WO_TARGET, _WO_SIZE
    target = debugger.GetSelectedTarget()
    if _WO_WP_ID is not None:
        try:
            target.DeleteWatchpoint(_WO_WP_ID)
        except Exception:
            pass
    wp = _create_write_wp(target, addr, size)
    if wp is None:
        return "watchpoint creation failed (hw limit ~4? bad addr?)"
    wp.SetEnabled(True)
    _WO_WP_ID = wp.GetID()
    _WO_WP_ADDR = addr
    _WO_TARGET = target
    _WO_SIZE = size
    return None


def cmd_wo(debugger, command, result, internal_dict):
    global _WO_LOG, _WO_LOGFILE, _WO_HITS, _WO_ARM_HITS, _WO_BASE, _WO_SIZE
    global _WO_REARM, _WO_REARM_IDX, _WO_MAXHITS, _WO_OTHER_STOPS, _WO_MAIN_BP
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"wo: arg parse: {e}")
        return
    if len(args) < 2:
        result.SetError("usage: wo <addr_expr> <logpath> [size=8] [maxhits_per_arm=0] [rearm_csv] [hit_cap]")
        return
    expr, logpath = args[0], args[1]
    try:
        size = int(args[2], 0) if len(args) > 2 else 8
        maxhits = int(args[3], 0) if len(args) > 3 else 0
        hit_cap = int(args[5], 0) if len(args) > 5 else 100000
    except Exception:
        result.SetError("wo: bad numeric arg")
        return
    if size not in (1, 2, 4, 8):
        result.SetError("wo: size must be 1/2/4/8")
        return
    rearm = []
    if len(args) > 4 and args[4].strip():
        try:
            rearm = [int(x.strip(), 0) for x in args[4].split(",") if x.strip()]
        except Exception:
            result.SetError('wo: bad rearm_csv (want e.g. "4096,32768")')
            return
    proc, frame, main_bp = _ensure_stopped(debugger)
    if proc is None or frame is None:
        result.SetError("wo: no stopped process")
        return
    addr = _resolve_addr(debugger, expr)
    if addr is None or addr == 0:
        result.SetError(f"wo: cannot resolve addr expr: {expr}")
        return
    aligned = _align(addr, size)
    if aligned != addr:
        print(f"wo: aligned {addr:#x} -> {aligned:#x} for size {size}")
        addr = aligned
    _WO_LOG = set()
    _WO_HITS = 0
    _WO_ARM_HITS = 0
    _WO_BASE = addr
    _WO_SIZE = size
    _WO_REARM = list(rearm)
    _WO_REARM_IDX = -1
    _WO_MAXHITS = maxhits
    _WO_LOGFILE = logpath
    _WO_OTHER_STOPS = 0
    _WO_MAIN_BP = main_bp
    try:
        with open(logpath, "w") as f:
            f.write(f"# watch_output base={addr:#x} size={size} maxhits={maxhits} rearm={rearm} cap={hit_cap}\n")
    except Exception as e:
        result.SetError(f"wo: cannot open log: {e}")
        return
    err = _arm(debugger, addr, size)
    if err:
        result.SetError(f"wo: {err}")
        return
    if main_bp is not None:
        try:
            debugger.GetSelectedTarget().FindBreakpointByID(main_bp).SetEnabled(False)
        except Exception:
            pass
    print(f"wo: armed write wp={_WO_WP_ID} @ {addr:#x} sz={size} log={logpath} rearm={rearm}")
    end = _drive_loop(debugger, debugger.GetSelectedTarget(), hit_cap)
    _finish(end)


def cmd_wo_status(debugger, command, result, internal_dict):
    lines = [
        f"hits={_WO_HITS} arm_hits={_WO_ARM_HITS} distinct_ret={len(_WO_LOG)} other={_WO_OTHER_STOPS}",
        f"base={_WO_BASE:#x} size={_WO_SIZE} wp={_WO_WP_ID} waddr={_WO_WP_ADDR:#x} log={_WO_LOGFILE}",
        f"rearm_idx={_WO_REARM_IDX} rearm={_WO_REARM} maxhits={_WO_MAXHITS}",
    ]
    for r in sorted(_WO_LOG):
        lines.append(f"ret {r:#x}")
    result.AppendMessage("\n".join(lines))


def cmd_wo_rearm(debugger, command, result, internal_dict):
    global _WO_ARM_HITS
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"wo_rearm: arg parse: {e}")
        return
    if not args:
        result.SetError("usage: wo_rearm <addr_expr> [size] [hit_cap]")
        return
    addr = _resolve_addr(debugger, args[0])
    if addr is None or addr == 0:
        result.SetError(f"wo_rearm: cannot resolve: {args[0]}")
        return
    try:
        size = int(args[1], 0) if len(args) > 1 else _WO_SIZE
        hit_cap = int(args[2], 0) if len(args) > 2 else 100000
    except Exception:
        result.SetError("wo_rearm: bad numeric arg")
        return
    if size not in (1, 2, 4, 8):
        result.SetError("wo_rearm: size must be 1/2/4/8")
        return
    addr = _align(addr, size)
    err = _arm(debugger, addr, size)
    if err:
        result.SetError(f"wo_rearm: {err}")
        return
    _WO_ARM_HITS = 0
    msg = f"# rearmed to {addr:#x} wp={_WO_WP_ID} (manual)"
    print(msg, flush=True)
    _write_log(msg)
    end = _drive_loop(debugger, debugger.GetSelectedTarget(), hit_cap)
    _finish(end)


def cmd_wo_next(debugger, command, result, internal_dict):
    global _WO_REARM_IDX, _WO_ARM_HITS
    args = command.strip().split()
    try:
        hit_cap = int(args[0], 0) if args else 100000
    except Exception:
        result.SetError("wo_next: bad hit_cap")
        return
    nxt = _WO_REARM_IDX + 1
    if nxt >= len(_WO_REARM):
        result.SetError("wo_next: rearm list exhausted")
        return
    new_addr = _align(_WO_BASE + _WO_REARM[nxt], _WO_SIZE)
    err = _arm(debugger, new_addr, _WO_SIZE)
    if err:
        result.SetError(f"wo_next: {err}")
        return
    _WO_REARM_IDX = nxt
    _WO_ARM_HITS = 0
    msg = f"# rearmed to {new_addr:#x} (off={_WO_REARM[nxt]}) wp={_WO_WP_ID} (manual next)"
    print(msg, flush=True)
    _write_log(msg)
    end = _drive_loop(debugger, debugger.GetSelectedTarget(), hit_cap)
    _finish(end)


def cmd_wo_summary(debugger, command, result, internal_dict):
    args = command.strip().split()
    path = args[0] if args else _WO_LOGFILE
    lines = [f"hits={_WO_HITS} distinct_ret={len(_WO_LOG)} other={_WO_OTHER_STOPS} log={path}"]
    for r in sorted(_WO_LOG):
        lines.append(f"ret {r:#x}")
    if path and os.path.exists(path):
        lines.append(f"log_bytes={os.path.getsize(path)}")
    result.AppendMessage("\n".join(lines))


def __lldb_init_module(debugger, internal_dict):
    for name, fn in [
        ("wo", "watch_output.cmd_wo"),
        ("wo_status", "watch_output.cmd_wo_status"),
        ("wo_rearm", "watch_output.cmd_wo_rearm"),
        ("wo_next", "watch_output.cmd_wo_next"),
        ("wo_summary", "watch_output.cmd_wo_summary"),
    ]:
        debugger.HandleCommand(f"command script add -f {fn} {name}")
    print("watch_output loaded: wo <addr> <log> [size] [maxhits] [rearm_csv] [cap]")
