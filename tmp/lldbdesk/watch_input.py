"""watch_input.py — input-cursor read watchpoint + monotonicity driver for 03 §7.5.

Usage inside lldb:
  command script import /Users/mrowlinson/Projects/LZMESH/tmp/re/lldbdesk/watch_input.py
  wi <addr_expr> <logpath> [size=8] [second_off=4096] [hit_cap=100000]
  wi_reg <break_expr> <regname> <logpath> [hit_cap=100000]
  wi_check <logpath>
  wi_status

wi: TWO read watchpoints (addr, addr+second_off). Hit order settles direction:
  low-first => forward reader (Huffman-consistent); high-first => backward (ANS tell).
  Logs hit/pc/ret/wp/waddr per hit + direction verdict summary.
wi_reg: breakpoint at break_expr (symbol name or addr expr), logs $reg per hit:
  wi_reg <inner_load_addr> x9 cursor.log
  Use on inner-loop load addr per §7.5; then wi_check for monotonicity.
wi_check: parses `val=0x...` lines (or bare hex/int lines), reports verdict:
  STRICTLY_INCREASING / STRICTLY_DECREASING(ANS tell) / NON_DECREASING /
  NON_INCREASING / NON_MONOTONIC, with first-violation indices.

Mechanics: synchronous continue-loop (SBWatchpoint has no callback API on
lldb-2103; breakpoints use the same loop for one uniform mechanism).
Resume is SB proc.Continue(), never CLI `continue` (broken after nested run:
'Command requires a current process').
"""
try:
    import lldb
except ImportError:
    lldb = None

import shlex
import os
import re

_WI_LOGFILE = None
_WI_HITS = 0
_WI_WP = {}  # wp_id -> watched addr
_WI_ORDER = []
_WI_OTHER = 0
_WI_A1 = 0
_WI_A2 = 0

_WIR_LOGFILE = None
_WIR_HITS = 0
_WIR_REG = None
_WIR_BP_ID = None
_WIR_OTHER = 0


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


def _create_read_wp(target, addr, size):
    """Plain-read watchpoint (type r: fires on EVERY load).
    MUST use WatchpointCreateByAddress + SBWatchpointOptions. The older
    SBTarget.WatchAddress(read,modify) maps to type m (modify semantics),
    which silently drops value-identical accesses (measured on writes:
    7/8). Never use WatchAddress.
    """
    err = lldb.SBError()
    try:
        opts = lldb.SBWatchpointOptions()
        opts.SetWatchpointTypeRead(True)
        opts.SetWatchpointTypeWrite(False)
        wp = target.WatchpointCreateByAddress(addr, size, opts, err)
        if wp is not None and wp.IsValid() and err.Success():
            return wp
        print(f"wi: WatchpointCreateByAddress failed @ {addr:#x}: {err.GetCString()}")
    except Exception as e:
        print(f"wi: create raised: {e}")
    return None


def _write(line):
    if _WI_LOGFILE:
        with open(_WI_LOGFILE, "a") as f:
            f.write(line + "\n")


def _ensure_stopped(debugger, main_sym="main"):
    target = debugger.GetSelectedTarget()
    if not target or not target.IsValid():
        print("wi: no target; run `target create <exe>` first")
        return None, None, None
    proc = target.GetProcess()
    if proc and proc.IsValid() and proc.GetState() not in (
        lldb.eStateExited, lldb.eStateCrashed, lldb.eStateInvalid, lldb.eStateUnloaded,
    ):
        if proc.GetState() == lldb.eStateStopped:
            th = proc.GetSelectedThread()
            return proc, th.GetSelectedFrame() if th else None, None
        print(f"wi: process state {proc.GetState()}, expecting stopped")
        return None, None, None
    bp = target.BreakpointCreateByName(main_sym)
    print(f"wi: set {main_sym} bp {bp.GetID()}, launching...")
    debugger.HandleCommand("run")
    proc = target.GetProcess()
    if not proc or not proc.IsValid() or proc.GetState() == lldb.eStateExited:
        print("wi: launch failed or exited immediately")
        return None, None, None
    th = proc.GetSelectedThread()
    return proc, th.GetSelectedFrame() if th else None, bp.GetID()


def _fired_wp_ids(thread):
    ids = []
    try:
        n = thread.GetStopReasonDataCount()
        for i in range(n):
            ids.append(thread.GetStopReasonDataAtIndex(i))
    except Exception:
        pass
    return ids


def cmd_wi(debugger, command, result, internal_dict):
    global _WI_LOGFILE, _WI_HITS, _WI_WP, _WI_ORDER, _WI_OTHER, _WI_A1, _WI_A2
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"wi: arg parse: {e}")
        return
    if len(args) < 2:
        result.SetError("usage: wi <addr_expr> <logpath> [size=8] [second_off=4096] [hit_cap]")
        return
    expr, logpath = args[0], args[1]
    try:
        size = int(args[2], 0) if len(args) > 2 else 8
        off2 = int(args[3], 0) if len(args) > 3 else 4096
        hit_cap = int(args[4], 0) if len(args) > 4 else 100000
    except Exception:
        result.SetError("wi: bad numeric arg")
        return
    if size not in (1, 2, 4, 8):
        result.SetError("wi: size must be 1/2/4/8")
        return
    proc, frame, main_bp = _ensure_stopped(debugger)
    if proc is None or frame is None:
        result.SetError("wi: no stopped process")
        return
    addr = _resolve_addr(debugger, expr)
    if addr is None or addr == 0:
        result.SetError(f"wi: cannot resolve: {expr}")
        return
    a1 = _align(addr, size)
    a2 = _align(addr + off2, size)
    if a1 != addr:
        print(f"wi: aligned {addr:#x} -> {a1:#x}")
    target = debugger.GetSelectedTarget()
    _WI_LOGFILE = logpath
    _WI_HITS = 0
    _WI_WP = {}
    _WI_ORDER = []
    _WI_OTHER = 0
    _WI_A1, _WI_A2 = a1, a2
    try:
        with open(logpath, "w") as f:
            f.write(f"# watch_input a1={a1:#x} a2={a2:#x} size={size} off2={off2} cap={hit_cap}\n")
    except Exception as e:
        result.SetError(f"wi: cannot open log: {e}")
        return
    for a in (a1, a2):
        wp = _create_read_wp(target, a, size)
        if wp is None:
            print(f"wi: FAILED read wp @ {a:#x} (hw limit ~4 total?)")
            continue
        wp.SetEnabled(True)
        _WI_WP[wp.GetID()] = a
        print(f"wi: armed read wp={wp.GetID()} @ {a:#x} sz={size}")
    if not _WI_WP:
        result.SetError("wi: no watchpoints armed")
        return
    if main_bp is not None:
        try:
            target.FindBreakpointByID(main_bp).SetEnabled(False)
        except Exception:
            pass
    end = _drive_wi_loop(debugger, target, hit_cap)
    verdict = _direction_verdict(a1, a2, _WI_ORDER)
    print(f"wi: done {end} hits={_WI_HITS} {verdict}", flush=True)
    _write(f"# SUMMARY end={end} hits={_WI_HITS} other={_WI_OTHER} {verdict}")


def _sb_continue(target):
    """Resume via SB API, not HandleCommand('continue') (broken after nested
    run: interpreter has no current process). Returns (proc, errstr|None)."""
    proc = target.GetProcess()
    if proc is None or not proc.IsValid():
        return None, "no-process"
    err = proc.Continue()
    if err.Fail():
        return proc, f"continue-failed: {err.GetCString()}"
    return target.GetProcess(), None


def _drive_wi_loop(debugger, target, hit_cap):
    global _WI_HITS, _WI_OTHER, _WI_ORDER
    old_async = debugger.GetAsync()
    debugger.SetAsync(False)
    try:
        return _drive_wi_loop_inner(debugger, target, hit_cap)
    finally:
        debugger.SetAsync(old_async)


def _drive_wi_loop_inner(debugger, target, hit_cap):
    global _WI_HITS, _WI_OTHER, _WI_ORDER
    stops = 0
    while True:
        stops += 1
        if stops > hit_cap:
            msg = f"# STOP: hit_cap {hit_cap} reached (hits={_WI_HITS})"
            print(msg, flush=True)
            _write(msg)
            return "cap"
        proc, cerr = _sb_continue(target)
        if cerr == "no-process":
            return "no-process"
        if cerr:
            msg = f"# STOP: {cerr}"
            print(msg, flush=True)
            _write(msg)
            return cerr
        if proc is None or not proc.IsValid():
            return "no-process"
        st = proc.GetState()
        if st == lldb.eStateExited:
            return f"exited status={proc.GetExitStatus()}"
        if st == lldb.eStateCrashed:
            msg = "# STOP: process crashed"
            print(msg, flush=True)
            _write(msg)
            return "crashed"
        if st != lldb.eStateStopped:
            msg = f"# STOP: unexpected state {st}"
            print(msg, flush=True)
            _write(msg)
            return f"state-{st}"
        thread = proc.GetSelectedThread()
        if thread is None or not thread.IsValid():
            _WI_OTHER += 1
            continue
        reason = thread.GetStopReason()
        if reason == lldb.eStopReasonWatchpoint:
            _WI_HITS += 1
            try:
                pc = thread.GetFrameAtIndex(0).GetPC()
            except Exception:
                pc = 0
            try:
                ret = thread.GetFrameAtIndex(1).GetPC() if thread.GetNumFrames() > 1 else pc
            except Exception:
                ret = pc
            fired = _fired_wp_ids(thread)
            wid = fired[0] if fired else -1
            waddr = _WI_WP.get(wid, 0)
            _WI_ORDER.append(waddr)
            line = f"hit={_WI_HITS} pc={pc:#x} ret={ret:#x} wp={wid} waddr={waddr:#x}"
            print(line, flush=True)
            _write(line)
        elif reason == lldb.eStopReasonBreakpoint:
            try:
                bid = thread.GetStopReasonDataAtIndex(0)
            except Exception:
                bid = -1
            _WI_OTHER += 1
            msg = f"# note: breakpoint {bid} stop (not counted), continuing"
            print(msg, flush=True)
            _write(msg)
        else:
            _WI_OTHER += 1
            msg = f"# note: stop reason {reason} (not counted), continuing"
            print(msg, flush=True)
            _write(msg)


def _direction_verdict(a1, a2, order):
    if not order:
        return "verdict=NO_HITS"
    try:
        i1 = order.index(a1)
    except ValueError:
        i1 = None
    try:
        i2 = order.index(a2)
    except ValueError:
        i2 = None
    if i1 is not None and i2 is not None:
        d = "FORWARD(low-first)" if i1 < i2 else "BACKWARD(high-first)"
        return f"verdict={d} first_low_idx={i1} first_high_idx={i2}"
    if i1 is not None:
        return "verdict=ONLY_LOW_HIT"
    if i2 is not None:
        return "verdict=ONLY_HIGH_HIT"
    return "verdict=UNKNOWN_ORDER"


def cmd_wi_reg(debugger, command, result, internal_dict):
    global _WIR_LOGFILE, _WIR_HITS, _WIR_REG, _WIR_BP_ID, _WIR_OTHER
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"wi_reg: arg parse: {e}")
        return
    if len(args) < 3:
        result.SetError("usage: wi_reg <break_expr> <regname> <logpath> [hit_cap]")
        return
    bexpr, reg, logpath = args[0], args[1], args[2]
    try:
        hit_cap = int(args[3], 0) if len(args) > 3 else 100000
    except Exception:
        result.SetError("wi_reg: bad hit_cap")
        return
    proc, frame, main_bp = _ensure_stopped(debugger)
    if proc is None or frame is None:
        result.SetError("wi_reg: no stopped process")
        return
    target = debugger.GetSelectedTarget()
    addr = _resolve_addr(debugger, bexpr)
    if addr is not None and addr != 0 and not bexpr.isidentifier():
        bp = target.BreakpointCreateByAddress(addr)
        desc = f"addr {addr:#x}"
    else:
        sym = bexpr.lstrip("&")
        bp = target.BreakpointCreateByName(sym)
        desc = f"symbol {sym}"
    if not bp.IsValid() or bp.GetNumLocations() == 0:
        try:
            target.BreakpointDelete(bp.GetID())
        except Exception:
            pass
        result.SetError(f"wi_reg: breakpoint unresolved: {bexpr}")
        return
    _WIR_LOGFILE = logpath
    _WIR_HITS = 0
    _WIR_REG = reg
    _WIR_BP_ID = bp.GetID()
    _WIR_OTHER = 0
    try:
        with open(logpath, "w") as f:
            f.write(f"# wi_reg break={bexpr} ({desc}) reg={reg} bp={bp.GetID()} cap={hit_cap}\n")
    except Exception as e:
        result.SetError(f"wi_reg: cannot open log: {e}")
        return
    if main_bp is not None:
        try:
            target.FindBreakpointByID(main_bp).SetEnabled(False)
        except Exception:
            pass
    print(f"wi_reg: bp={bp.GetID()} @ {desc}, logging ${reg} -> {logpath}")
    old_async = debugger.GetAsync()
    debugger.SetAsync(False)
    try:
        end = _wir_loop_inner(debugger, target, logpath, hit_cap)
    finally:
        debugger.SetAsync(old_async)
    print(f"wi_reg: done {end} hits={_WIR_HITS} other={_WIR_OTHER}", flush=True)
    with open(logpath, "a") as f:
        f.write(f"# SUMMARY end={end} hits={_WIR_HITS} other={_WIR_OTHER}\n")


def _wir_loop_inner(debugger, target, logpath, hit_cap):
    global _WIR_HITS, _WIR_OTHER, _WIR_BP_ID, _WIR_REG
    stops = 0
    end = ""
    while True:
        stops += 1
        if stops > hit_cap:
            end = "cap"
            msg = f"# STOP: hit_cap {hit_cap} reached (hits={_WIR_HITS})"
            print(msg, flush=True)
            with open(logpath, "a") as f:
                f.write(msg + "\n")
            break
        proc, cerr = _sb_continue(target)
        if cerr == "no-process":
            end = "no-process"
            break
        if cerr:
            end = cerr
            msg = f"# STOP: {cerr}"
            print(msg, flush=True)
            with open(logpath, "a") as f:
                f.write(msg + "\n")
            break
        if proc is None or not proc.IsValid():
            end = "no-process"
            break
        st = proc.GetState()
        if st == lldb.eStateExited:
            end = f"exited status={proc.GetExitStatus()}"
            break
        if st == lldb.eStateCrashed:
            end = "crashed"
            break
        if st != lldb.eStateStopped:
            end = f"state-{st}"
            break
        thread = proc.GetSelectedThread()
        if thread is None or not thread.IsValid():
            _WIR_OTHER += 1
            continue
        if thread.GetStopReason() == lldb.eStopReasonBreakpoint:
            try:
                bid = thread.GetStopReasonDataAtIndex(0)
            except Exception:
                bid = -1
            if bid == _WIR_BP_ID:
                _WIR_HITS += 1
                fr = thread.GetFrameAtIndex(0)
                try:
                    rv = fr.FindRegister(_WIR_REG)
                    val = rv.GetValueAsUnsigned() if rv and rv.IsValid() else None
                except Exception:
                    val = None
                try:
                    pc = fr.GetPC()
                except Exception:
                    pc = 0
                if val is None:
                    line = f"hit={_WIR_HITS} pc={pc:#x} val=ERR reg={_WIR_REG}"
                else:
                    line = f"hit={_WIR_HITS} pc={pc:#x} val={val:#x} val_dec={val} reg={_WIR_REG}"
                print(line, flush=True)
                with open(logpath, "a") as f:
                    f.write(line + "\n")
            else:
                _WIR_OTHER += 1
        else:
            _WIR_OTHER += 1
    return end


_VAL_RE = re.compile(r"val=(0x[0-9a-fA-F]+|\d+)")
_HEXLINE_RE = re.compile(r"^\s*(0x[0-9a-fA-F]+|\d+)\s*$")


def _parse_vals(path):
    vals = []
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                continue
            m = _VAL_RE.search(line)
            if m:
                try:
                    vals.append(int(m.group(1), 0))
                    continue
                except Exception:
                    pass
            m2 = _HEXLINE_RE.match(line)
            if m2:
                try:
                    vals.append(int(m2.group(1), 0))
                except Exception:
                    pass
    return vals


def cmd_wi_check(debugger, command, result, internal_dict):
    args = command.strip().split()
    if not args:
        result.SetError("usage: wi_check <logpath>")
        return
    path = args[0]
    if not os.path.exists(path):
        result.SetError(f"wi_check: no such file: {path}")
        return
    try:
        vals = _parse_vals(path)
    except Exception as e:
        result.SetError(f"wi_check: read error: {e}")
        return
    if not vals:
        result.AppendMessage("wi_check: no values parsed (want `val=0x...` lines)")
        return
    inc = all(vals[i] <= vals[i + 1] for i in range(len(vals) - 1))
    dec = all(vals[i] >= vals[i + 1] for i in range(len(vals) - 1))
    strict_inc = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    strict_dec = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
    viol_inc = next((i for i in range(len(vals) - 1) if vals[i] > vals[i + 1]), None)
    viol_dec = next((i for i in range(len(vals) - 1) if vals[i] < vals[i + 1]), None)
    if strict_inc:
        verdict = "STRICTLY_INCREASING (forward reader)"
    elif strict_dec:
        verdict = "STRICTLY_DECREASING (ANS backward tell)"
    elif inc:
        verdict = "NON_DECREASING (forward-consistent)"
    elif dec:
        verdict = "NON_INCREASING (backward-consistent)"
    else:
        verdict = "NON_MONOTONIC"
    out = [
        f"samples={len(vals)} first={vals[0]:#x} last={vals[-1]:#x}",
        f"min={min(vals):#x} max={max(vals):#x}",
        f"verdict={verdict}",
        f"strict_inc={strict_inc} strict_dec={strict_dec}",
        f"first_inc_violation_idx={viol_inc} first_dec_violation_idx={viol_dec}",
    ]
    result.AppendMessage("\n".join(out))


def cmd_wi_status(debugger, command, result, internal_dict):
    result.AppendMessage(
        f"read_hits={_WI_HITS} wps={_WI_WP} log={_WI_LOGFILE} a1={_WI_A1:#x} a2={_WI_A2:#x}\n"
        f"order_len={len(_WI_ORDER)} reg_hits={_WIR_HITS} reg={_WIR_REG} reglog={_WIR_LOGFILE} bp={_WIR_BP_ID}"
    )


def __lldb_init_module(debugger, internal_dict):
    for name, fn in [
        ("wi", "watch_input.cmd_wi"),
        ("wi_reg", "watch_input.cmd_wi_reg"),
        ("wi_check", "watch_input.cmd_wi_check"),
        ("wi_status", "watch_input.cmd_wi_status"),
    ]:
        debugger.HandleCommand(f"command script add -f {fn} {name}")
    print("watch_input loaded: wi <addr> <log> [size] [off2] [cap]; wi_reg <brk> <reg> <log>; wi_check <log>")
