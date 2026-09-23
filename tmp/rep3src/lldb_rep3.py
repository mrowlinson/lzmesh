"""rep3src lldb driver: map host addrs, watch encoder slot3, log update regs."""
import struct
import lldb

# signatures within __TEXT.__text (level-agnostic discovery; host layout differs)
SIG16 = bytes.fromhex("e8cb40b98803084be9031c2a8a4a7cb8")  # rep0-check head (L5+L9)
SIG16_L1 = bytes.fromhex("e8cb40b98903084be8031c2a8a4a7c78")  # L1 rep0 head (sub w9, ldrh)
FRAME_SUB = 0x180  # msh_encode_buffer frame (verify vs prologue bytes)
UPD_L5 = bytes.fromhex("1ac5955af5db00b9")  # csneg w26,w8,w21,gt; str w21,[sp,#0xd8]
UPD_L1 = bytes.fromhex("16c5955af5db00b9")  # csneg w22,w8,w21,gt; str w21,[sp,#0xd8]
UPD_L9 = bytes.fromhex("16c5935af3db00b9")  # csneg w22,w8,w19,gt; str w19,[sp,#0xd8]

state = {"s3r": 0, "s3w": 0, "s2r": 0, "upd": 0, "armed": False,
         "slot3": 0, "slot2": 0, "x6": 0, "mode": "w", "csn": 0, "cmp": 0, "s2pcs": {}}


def caller_info(frame, depth=3):
    th = frame.thread
    out = []
    for i in range(1, depth + 1):
        try:
            f = th.GetFrameAtIndex(i)
            mod = f.module.file.basename if hasattr(f.module.file, "basename") else str(f.module.file)
            sym = f.symbol.name if f.symbol else "?"
            out.append(f"{f.pc:#x} {mod}`{sym}")
        except Exception as e:
            out.append(f"? ({e})")
            break
    return out


def u32(b, i):
    return struct.unpack_from("<I", b, i * 4)[0]


def read_mem(process, addr, n):
    err = lldb.SBError()
    sbd = process.ReadMemory(addr, n, err)
    if isinstance(sbd, (bytes, bytearray)):
        b = bytes(sbd)
        return b[:n] if len(b) >= n else None
    if not err.Success():
        return None
    try:
        if sbd.GetByteSize() < n:
            return None
    except Exception:
        pass
    try:
        b = bytes(sbd)
        if len(b) >= n:
            return b[:n]
    except Exception:
        pass
    return bytes(bytearray(sbd.GetUnsignedInt8(i) for i in range(n)))


def as_list(obj, n_meth, i_meth):
    try:
        return [getattr(obj, i_meth)(i) for i in range(getattr(obj, n_meth)())]
    except AttributeError:
        return list(obj)


def find_text_section(module):
    out = []
    for seg in as_list(module.sections, "GetNumSections", "GetSectionAtIndex"):
        cands = [seg]
        try:
            cands += as_list(seg, "GetNumSubSections", "GetSubSectionAtIndex")
        except Exception:
            pass
        for s in cands:
            try:
                if s.name == "__text":
                    out.append(s)
            except Exception:
                pass
    return out


def rep3setup(debugger, command, result, internal_dict):
    mode = (command or "").strip() or "w"
    assert mode in ("r", "w"), "mode must be r or w"
    state["mode"] = mode
    for k in ("s3r", "s3w", "s2r", "upd", "csn", "cmp"):
        state[k] = 0
    state["s2pcs"] = {}
    state["armed"] = False
    print(f"REP3SETUP: mode={mode}")
    target = debugger.GetSelectedTarget()
    process = target.process
    mod = None
    for m in as_list(target.modules, "GetNumModules", "GetModuleAtIndex"):
        if "libcompression" in str(m.file):
            mod = m
            break
    if mod is None:
        print("REP3SETUP: libcompression module NOT FOUND")
        return
    secs = find_text_section(mod)
    if not secs:
        print("REP3SETUP: __text section NOT FOUND")
        return
    sec = secs[0]
    base = sec.GetLoadAddress(target)
    size = sec.GetByteSize()
    print(f"REP3SETUP: __text base={base:#x} size={size} ({size:#x})")
    full = read_mem(process, base, size)
    if full is None or len(full) != size:
        print("REP3SETUP: text dump FAILED")
        return

    def scan(sig):
        hits, idx = [], 0
        while True:
            idx = full.find(sig, idx)
            if idx < 0:
                break
            hits.append(idx)
            idx += 1
        return hits

    try:
        open("host-text.bin", "wb").write(full)
        print(f"REP3SETUP: saved host-text.bin ({len(full)}B)")
    except Exception as e:
        print(f"REP3SETUP: save failed: {e}")
    rep0_hits = scan(SIG16)
    print(f"REP3SETUP: rep0-check hits (off): {[hex(h) for h in rep0_hits]}")
    l1_hits = scan(SIG16_L1)
    print(f"REP3SETUP: L1-rep0 hits (off): {[hex(h) for h in l1_hits]}")
    for h in rep0_hits:
        print(f"REP3SETUP: rep0 @{base + h:#x} +32B: {full[h:h + 32].hex()}")
        print(f"REP3SETUP: rep0 @{base + h:#x} +0x130: {full[h + 0x130:h + 0x130 + 8].hex()}")
    for name, sig in (("L5", UPD_L5), ("L1", UPD_L1), ("L9", UPD_L9)):
        uh = scan(sig)
        print(f"REP3SETUP: upd-{name} hits (off): {[hex(h) for h in uh]}")
        for h in uh:
            bp = target.BreakpointCreateByAddress(base + h + 4)
            print(f"REP3SETUP: bp_upd-{name} id={bp.GetID()} @ {base + h + 4:#x}")
            debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.upd_cb {bp.GetID()}")
    # fuzzy: any csneg-*-gt (mask 0xFFE0F400 == 0x5A80C400) near rep0 hits
    import struct as _st
    words = _st.unpack(f"<{len(full) // 4}I", full[: len(full) // 4 * 4])
    cands = [i * 4 for i, w in enumerate(words) if (w & 0xFFE0F400) == 0x5A80C400]
    print(f"REP3SETUP: csneg-gt candidates: {len(cands)}")
    for c in cands:
        near = [h for h in rep0_hits if abs(c - h) < 0x3000]
        if near:
            nxt = words[(c // 4) + 1] if (c // 4) + 1 < len(words) else 0
            print(f"REP3SETUP: csneg @{base + c:#x} (off {c:#x}) w={words[c // 4]:#010x} "
                  f"next={nxt:#010x} near_rep0={[hex(h) for h in near]}")
            bp = target.BreakpointCreateByAddress(base + c + 4)
            print(f"REP3SETUP: bp_upd-fuzzy id={bp.GetID()} @ {base + c + 4:#x}")
            debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.upd_cb {bp.GetID()}")
            bpe = target.BreakpointCreateByAddress(base + c)
            print(f"REP3SETUP: bp_csneg-entry id={bpe.GetID()} @ {base + c:#x}")
            debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.csneg_cb {bpe.GetID()}")
            bpc = target.BreakpointCreateByAddress(base + c - 8)
            print(f"REP3SETUP: bp_cmp-entry id={bpc.GetID()} @ {base + c - 8:#x}")
            debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.cmp_cb {bpc.GetID()}")
    for h in rep0_hits:
        bp = target.BreakpointCreateByAddress(base + h)
        print(f"REP3SETUP: bp_rep0 id={bp.GetID()} @ {base + h:#x}")
        debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.rep0_cb {bp.GetID()}")
    for h in l1_hits:
        bp = target.BreakpointCreateByAddress(base + h)
        print(f"REP3SETUP: bp_rep0L1 id={bp.GetID()} @ {base + h:#x}")
        debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.rep0_cb {bp.GetID()}")
    # entry arming (robust across levels): msh_encode_buffer @ __text+0xB380, verified
    entry = base + 0xB380
    prologue = read_mem(process, entry, 8)
    ok = prologue == bytes.fromhex("68fc5fd3680000b4")
    print(f"REP3SETUP: entry@{entry:#x} prologue={prologue.hex() if prologue else None} "
          f"{'VERIFIED' if ok else 'MISMATCH-NO-ENTRY-BP'}")
    if ok:
        bpe0 = target.BreakpointCreateByAddress(entry)
        print(f"REP3SETUP: bp_entry id={bpe0.GetID()} @ {entry:#x}")
        debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.entry_cb {bpe0.GetID()}")
    # one-shot at encode return (lr at entry) to disarm watchpoints
    th = process.selected_thread
    fr = th.GetSelectedFrame()
    lr = fr.FindRegister("lr").GetValueAsUnsigned()
    bp3 = target.BreakpointCreateByAddress(lr)
    bp3.SetOneShot(True)
    print(f"REP3SETUP: bp_ret one-shot id={bp3.GetID()} @ {lr:#x}")
    debugger.HandleCommand(f"breakpoint command add -F lldb_rep3.ret_cb {bp3.GetID()}")
    # stop at exit for final report
    debugger.HandleCommand("breakpoint set --name exit")


def signed32(v):
    v &= 0xFFFFFFFF
    return v - 0x100000000 if v >= 0x80000000 else v


def arm_at_fsp(frame, fsp, tag):
    target = frame.thread.process.target
    process = target.process
    debugger = target.debugger
    x6 = fsp + 0xB8
    slot3 = fsp + 0xD4
    slot2 = fsp + 0xD0
    state["armed"] = True
    state["slot3"] = slot3
    state["slot2"] = slot2
    state["x6"] = x6
    werr = lldb.SBError()
    if state["mode"] == "r":
        w_s3r = target.WatchAddress(slot3, 4, True, False, werr)
        print(f"{tag}: wp s3r={w_s3r.GetID()} err={werr}")
        debugger.HandleCommand(f"watchpoint command add -F lldb_rep3.s3r_cb {w_s3r.GetID()}")
    else:
        w_s3w = target.WatchAddress(slot3, 4, False, True, werr)
        print(f"{tag}: wp s3w={w_s3w.GetID()} err={werr}")
        debugger.HandleCommand(f"watchpoint command add -F lldb_rep3.s3w_cb {w_s3w.GetID()}")
    w_s2r = target.WatchAddress(slot2, 4, True, False, werr)
    print(f"{tag}: wp s2r={w_s2r.GetID()} err={werr}")
    debugger.HandleCommand(f"watchpoint command add -F lldb_rep3.s2r_cb {w_s2r.GetID()}")


def entry_cb(frame, bp_loc, internal_dict):
    if state["armed"]:
        return False
    sp0 = frame.FindRegister("sp").GetValueAsUnsigned()
    fsp = sp0 - FRAME_SUB
    print(f"ENTRY_HIT: sp0={sp0:#x} fsp~={fsp:#x} slot3={fsp + 0xD4:#x}")
    arm_at_fsp(frame, fsp, "ENTRY_HIT")
    bp_loc.GetBreakpoint().SetEnabled(False)
    return False


def rep0_cb(frame, bp_loc, internal_dict):
    if state["armed"]:
        return False
    target = frame.thread.process.target
    process = target.process
    sp = frame.FindRegister("sp").GetValueAsUnsigned()
    print(f"REP0_FIRST_HIT: sp={sp:#x} (fallback arm; entry missed)")
    arm_at_fsp(frame, sp, "REP0_FIRST_HIT")
    bp_loc.GetBreakpoint().SetEnabled(False)
    return False


def dump_recent(frame):
    proc = frame.thread.process
    b = read_mem(proc, state["x6"] + 16, 20)
    if b is not None:
        return [u32(b, i) for i in range(5)]
    return []


def s3r_cb(frame, wp, internal_dict):
    state["s3r"] += 1
    pc = frame.FindRegister("pc").GetValueAsUnsigned()
    mod = str(frame.module.file)
    sym = frame.symbol.name if frame.symbol else "?"
    print(f"S3R#{state['s3r']}: pc={pc:#x} {mod}`{sym} recent+temp={dump_recent(frame)} callers={caller_info(frame)}")
    return False


def s3w_cb(frame, wp, internal_dict):
    state["s3w"] += 1
    pc = frame.FindRegister("pc").GetValueAsUnsigned()
    mod = str(frame.module.file)
    sym = frame.symbol.name if frame.symbol else "?"
    print(f"S3W#{state['s3w']}: pc={pc:#x} {mod}`{sym} recent+temp={dump_recent(frame)} callers={caller_info(frame)}")
    return False


def s2r_cb(frame, wp, internal_dict):
    state["s2r"] += 1
    pc = frame.FindRegister("pc").GetValueAsUnsigned()
    d = state["s2pcs"]
    d[pc] = d.get(pc, 0) + 1
    return False


def nzcv_str(frame):
    try:
        v = frame.FindRegister("cpsr").GetValueAsUnsigned()
        return f"N{(v >> 31) & 1}Z{(v >> 30) & 1}C{(v >> 29) & 1}V{(v >> 28) & 1}"
    except Exception as e:
        return f"cpsr-err:{e}"


def csneg_cb(frame, bp_loc, internal_dict):
    state["csn"] += 1
    if state["csn"] <= 60:
        r = lambda n: frame.FindRegister(n).GetValueAsUnsigned()
        print(f"CSN#{state['csn']}: pc={r('pc'):#x} w21pre={signed32(r('x21'))} w8pre={signed32(r('x8'))} "
              f"nzcv={nzcv_str(frame)}")
    return False


def cmp_cb(frame, bp_loc, internal_dict):
    state["cmp"] += 1
    if state["cmp"] <= 20:
        r = lambda n: frame.FindRegister(n).GetValueAsUnsigned()
        print(f"CMP#{state['cmp']}: pc={r('pc'):#x} w21={signed32(r('x21'))} nzcv={nzcv_str(frame)}")
    return False


def upd_cb(frame, bp_loc, internal_dict):
    state["upd"] += 1
    if state["upd"] <= 150:
        r = lambda n: frame.FindRegister(n).GetValueAsUnsigned()
        pc = r("pc")
        x2 = r("x2")
        x19, x21, x22 = r("x19"), r("x21"), r("x22")
        x26, x27, x28 = r("x26"), r("x27"), r("x28")
        x6 = r("x6")
        print(f"UPD#{state['upd']}: pc={pc:#x} w2={signed32(x2)} w19={signed32(x19)} w21={signed32(x21)} "
              f"w22={signed32(x22)} w26={signed32(x26)} w27={signed32(x27)} w28={signed32(x28)} "
              f"x6={x6:#x} recent+temp={dump_recent(frame)}")
    return False


def ret_cb(frame, bp_loc, internal_dict):
    target = frame.thread.process.target
    for wp in as_list(target.watchpoints, "GetNumWatchpoints", "GetWatchpointAtIndex"):
        wp.SetEnabled(False)
    top = sorted(state["s2pcs"].items(), key=lambda kv: -kv[1])[:8]
    print(f"RET: disarmed. counts s3r={state['s3r']} s3w={state['s3w']} s2r={state['s2r']} "
          f"upd={state['upd']} csn={state['csn']} cmp={state['cmp']} s2pcs={[(hex(p), c) for p, c in top]}")
    return False


def rep3report(debugger, command, result, internal_dict):
    print(f"REPORT: s3r={state['s3r']} s3w={state['s3w']} s2r={state['s2r']} upd={state['upd']} armed={state['armed']}")
    debugger.HandleCommand("watchpoint list")


def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f lldb_rep3.rep3setup rep3setup")
    debugger.HandleCommand("command script add -f lldb_rep3.rep3report rep3report")
    print("lldb_rep3 loaded")
