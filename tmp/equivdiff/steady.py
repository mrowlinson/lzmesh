# steady.py — lldb Python: steady-state store-PC inventory + input direction.
# Watches dst+4096 and dst+32768 (write) and src/src+mid (read), logs PCs/order.
import lldb

def steady(debugger, command, result, internal_dict):
    target = debugger.GetSelectedTarget()
    if not target.IsValid():
        target = debugger.CreateTarget("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/equivdiff/lldb_mini")
    br = target.BreakpointCreateByName("compression_decode_buffer")
    process = target.LaunchSimple(None, None, None)
    if not process or process.GetState() != lldb.eStateStopped:
        print("steady: launch did not stop"); return
    th = process.GetSelectedThread(); fr = th.GetSelectedFrame()
    dst = fr.FindRegister("x0").GetValueAsUnsigned()
    dsz = fr.FindRegister("x1").GetValueAsUnsigned()
    src = fr.FindRegister("x2").GetValueAsUnsigned()
    ssz = fr.FindRegister("x3").GetValueAsUnsigned()
    print(f"steady: decode1 dst=0x{dst:x} dsz={dsz} src=0x{src:x} ssz={ssz}")
    # decode1 is 10K run (ssz=27). Let it finish, catch decode2 (50K text, larger ssz).
    br.SetEnabled(True)
    process.Continue()
    # wait for 2nd decode stop
    import time
    for _ in range(200):
        st = process.GetState()
        if st == lldb.eStateStopped: break
        if st == lldb.eStateExited: print("steady: exited before decode2"); return
        time.sleep(0.05)
    th = process.GetSelectedThread(); fr = th.GetSelectedFrame()
    # check we are at decode entry (bp hit) not elsewhere
    dst2 = fr.FindRegister("x0").GetValueAsUnsigned()
    dsz2 = fr.FindRegister("x1").GetValueAsUnsigned()
    src2 = fr.FindRegister("x2").GetValueAsUnsigned()
    ssz2 = fr.FindRegister("x3").GetValueAsUnsigned()
    print(f"steady: decode2 dst=0x{dst2:x} dsz={dsz2} src=0x{src2:x} ssz={ssz2}")
    br.SetEnabled(False)
    err = lldb.SBError()
    # output watches at +4096 and +32768
    w1 = target.WatchAddress(dst2+4096, 8, False, True, err)
    print(f"steady: w1 id={w1.GetID() if w1.IsValid() else -1} err={err}")
    w2 = target.WatchAddress(dst2+32768, 8, False, True, err)
    print(f"steady: w2 id={w2.GetID() if w2.IsValid() else -1} err={err}")
    # input read watches at src and src+40 (text e=79, mid ~40)
    mid = ssz2//2 if ssz2>8 else 4
    r1 = target.WatchAddress(src2, 8, True, False, err)
    print(f"steady: r1 id={r1.GetID() if r1.IsValid() else -1} err={err}")
    r2 = target.WatchAddress(src2+mid, 8, True, False, err)
    print(f"steady: r2 id={r2.GetID() if r2.IsValid() else -1} err={err}")
    stores = {}
    reads = []  # (order, addr, pc)
    hits = 0; MAXHITS = 600
    process.Continue()
    order = 0
    while hits < MAXHITS:
        st = process.GetState()
        if st == lldb.eStateExited: print("steady: exited"); break
        if st != lldb.eStateStopped: time.sleep(0.05); continue
        th = process.GetSelectedThread()
        reason = th.GetStopReason()
        if reason == lldb.eStopReasonWatchpoint:
            nwp = th.GetStopReasonDataCount()
            wp_ids = [th.GetStopReasonDataAtIndex(i) for i in range(nwp)]
            pc0 = th.GetFrameAtIndex(0).GetPC()
            if th.GetNumFrames() >= 2:
                caller = th.GetFrameAtIndex(1).GetPC()
            else: caller = pc0
            hits += 1; order += 1
            # classify by watch id: need ids
            is_read = any(w.IsValid() and w.GetID() in wp_ids for w in (r1, r2))
            if is_read:
                reads.append((order, wp_ids, pc0))
                if len(reads) <= 30:
                    print(f"steady: read-hit {order} pc=0x{pc0:x} wp={wp_ids}")
            else:
                stores[pc0] = stores.get(pc0, 0) + 1
                if hits <= 40 or hits % 100 == 0:
                    print(f"steady: store-hit {hits} pc=0x{pc0:x} caller=0x{caller:x} wp={wp_ids}")
            process.Continue()
        else:
            print(f"steady: stop reason {reason}, break"); break
    print(f"steady: store_hits={sum(stores.values())} distinct_store_pc={len(stores)} read_hits={len(reads)}")
    for pc, c in sorted(stores.items(), key=lambda kv: -kv[1])[:40]:
        print(f"steady: storepc 0x{pc:x} x{c}")
    # input direction: first read at src vs src+mid?
    if reads:
        print(f"steady: first 10 reads (order,pc): {[(o,hex(p)) for o,_,p in reads[:10]]}")
    if process.GetState() != lldb.eStateExited:
        process.Kill()
    print("steady: done")

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f steady.steady steady")
    print("steady: command installed")
