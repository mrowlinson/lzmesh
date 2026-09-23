"""scratch_dump.py — scratch-buffer pre/post dump + diff driver for 03 §7.6.

Usage inside lldb:
  command script import /Users/mrowlinson/Projects/LZMESH/tmp/re/lldbdesk/scratch_dump.py
  sd_dump <addr_expr> <count> <outpath>     # dump count bytes at addr to file
  sd_diff <prepath> <postpath> [max_runs=20] # changed-byte extent report
  sd_view <addr_expr> <count> <width>        # hex preview (width 1/2/4) without file

Typical §7.6 flow:
  br set -n compression_decode_buffer; run
  sd_dump $x4 65536 scratch-pre.bin          # tables not yet built
  <continue to first output byte>
  sd_dump $x4 65536 scratch-post.bin
  sd_diff scratch-pre.bin scratch-post.bin   # changed extent = built tables
"""
try:
    import lldb
except ImportError:
    lldb = None

import shlex
import os
import hashlib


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


def cmd_sd_dump(debugger, command, result, internal_dict):
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"sd_dump: arg parse: {e}")
        return
    if len(args) < 3:
        result.SetError("usage: sd_dump <addr_expr> <count> <outpath>")
        return
    expr, count_s, outpath = args[0], args[1], args[2]
    try:
        count = int(count_s, 0)
    except Exception:
        result.SetError("sd_dump: bad count")
        return
    if count <= 0 or count > (1 << 26):
        result.SetError("sd_dump: count out of range (1..64M)")
        return
    target = debugger.GetSelectedTarget()
    if not target or not target.IsValid():
        result.SetError("sd_dump: no target")
        return
    proc = target.GetProcess()
    if not proc or not proc.IsValid():
        result.SetError("sd_dump: no live process (run first, stop at breakpoint)")
        return
    addr = _resolve_addr(debugger, expr)
    if addr is None or addr == 0:
        result.SetError(f"sd_dump: cannot resolve: {expr}")
        return
    err = lldb.SBError()
    data = proc.ReadMemory(addr, count, err)
    if err.Fail():
        result.SetError(f"sd_dump: ReadMemory failed @ {addr:#x} n={count}: {err.GetCString()}")
        return
    if data is None:
        result.SetError("sd_dump: ReadMemory returned None")
        return
    got = len(data)
    try:
        with open(outpath, "wb") as f:
            f.write(bytes(data))
    except Exception as e:
        result.SetError(f"sd_dump: write failed: {e}")
        return
    h = hashlib.sha256(bytes(data)).hexdigest()[:16]
    # region info for provenance
    region_info = ""
    try:
        rinfo = lldb.SBMemoryRegionInfo()
        rerr = proc.GetMemoryRegionInfo(addr, rinfo)
        if rerr.Success() and rinfo.IsMapped():
            region_info = f" region=[{rinfo.GetRegionBase():#x},{rinfo.GetRegionEnd():#x}) r={rinfo.IsReadable()} w={rinfo.IsWritable()} x={rinfo.IsExecutable()}"
    except Exception:
        pass
    msg = f"sd_dump: {got}/{count} bytes @ {addr:#x} -> {outpath} sha256[:16]={h}{region_info}"
    if got != count:
        msg += " (SHORT READ)"
    result.AppendMessage(msg)
    print(msg, flush=True)


def cmd_sd_diff(debugger, command, result, internal_dict):
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"sd_diff: arg parse: {e}")
        return
    if len(args) < 2:
        result.SetError("usage: sd_diff <prepath> <postpath> [max_runs=20]")
        return
    pre_p, post_p = args[0], args[1]
    try:
        max_runs = int(args[2], 0) if len(args) > 2 else 20
    except Exception:
        result.SetError("sd_diff: bad max_runs")
        return
    for p in (pre_p, post_p):
        if not os.path.exists(p):
            result.SetError(f"sd_diff: missing: {p}")
            return
    with open(pre_p, "rb") as f:
        a = f.read()
    with open(post_p, "rb") as f:
        b = f.read()
    n = min(len(a), len(b))
    diffs = [i for i in range(n) if a[i] != b[i]]
    # length tail counts as changed too
    tail = abs(len(a) - len(b))
    lines = [
        f"pre={pre_p} ({len(a)} B) post={post_p} ({len(b)} B)",
        f"compared={n} changed={len(diffs)} tail_extra={tail}",
    ]
    if not diffs and tail == 0:
        lines.append("verdict=IDENTICAL")
        result.AppendMessage("\n".join(lines))
        print("\n".join(lines), flush=True)
        return
    if diffs:
        lines.append(f"first_diff={diffs[0]:#x} ({diffs[0]}) last_diff={diffs[-1]:#x} ({diffs[-1]})")
        lines.append(f"extent={diffs[-1] - diffs[0] + 1} bytes")
        # runs of consecutive diffs
        runs = []
        s = p0 = diffs[0]
        for i in diffs[1:]:
            if i == p0 + 1:
                p0 = i
            else:
                runs.append((s, p0))
                s = p0 = i
        runs.append((s, p0))
        lines.append(f"runs={len(runs)}")
        for s, e in runs[:max_runs]:
            # sample: first 8 post bytes of run
            sample = " ".join(f"{bb:02x}" for bb in b[s:s + 8])
            lines.append(f"  run {s:#x}..{e:#x} len={e - s + 1} post_head=[{sample}]")
        if len(runs) > max_runs:
            lines.append(f"  ... +{len(runs) - max_runs} more runs")
        lines.append("verdict=DIFFERENT")
    else:
        lines.append("verdict=LENGTH_ONLY_DIFF")
    # hashes
    ha = hashlib.sha256(a).hexdigest()[:16]
    hb = hashlib.sha256(b).hexdigest()[:16]
    lines.append(f"sha pre={ha} post={hb}")
    result.AppendMessage("\n".join(lines))
    print("\n".join(lines), flush=True)


def cmd_sd_view(debugger, command, result, internal_dict):
    try:
        args = shlex.split(command)
    except Exception as e:
        result.SetError(f"sd_view: arg parse: {e}")
        return
    if len(args) < 3:
        result.SetError("usage: sd_view <addr_expr> <count> <width:1|2|4>")
        return
    expr, count_s, width_s = args[0], args[1], args[2]
    try:
        count = int(count_s, 0)
        width = int(width_s, 0)
    except Exception:
        result.SetError("sd_view: bad count/width")
        return
    if width not in (1, 2, 4):
        result.SetError("sd_view: width must be 1, 2 or 4")
        return
    if count <= 0 or count * width > (1 << 20):
        result.SetError("sd_view: too much (limit 1MB)")
        return
    target = debugger.GetSelectedTarget()
    proc = target.GetProcess() if target else None
    if not proc or not proc.IsValid():
        result.SetError("sd_view: no live process")
        return
    addr = _resolve_addr(debugger, expr)
    if addr is None or addr == 0:
        result.SetError(f"sd_view: cannot resolve: {expr}")
        return
    err = lldb.SBError()
    data = proc.ReadMemory(addr, count * width, err)
    if err.Fail() or data is None:
        result.SetError(f"sd_view: ReadMemory failed: {err.GetCString() if err else '?'}")
        return
    import struct
    fmt = {1: "<B", 2: "<H", 4: "<I"}[width]
    per = {1: 16, 2: 8, 4: 8}[width]
    out = [f"# sd_view {addr:#x} n={count} w={width}"]
    raw = bytes(data)
    for i in range(0, count, per):
        chunk = raw[i * width:(i + per) * width]
        vals = struct.unpack(f"<{len(chunk) // width}{fmt[1]}", chunk)
        wfmt = {1: "{:02x}", 2: "{:04x}", 4: "{:08x}"}[width]
        out.append(f"{addr + i * width:#x}: " + " ".join(wfmt.format(v) for v in vals))
    result.AppendMessage("\n".join(out))


def __lldb_init_module(debugger, internal_dict):
    for name, fn in [
        ("sd_dump", "scratch_dump.cmd_sd_dump"),
        ("sd_diff", "scratch_dump.cmd_sd_diff"),
        ("sd_view", "scratch_dump.cmd_sd_view"),
    ]:
        debugger.HandleCommand(f"command script add -f {fn} {name}")
    print("scratch_dump loaded: sd_dump <addr> <n> <file>; sd_diff <pre> <post>; sd_view <addr> <n> <w>")
