"""hist_mod.py own — embedded lldb: 10-BP triple hist over batch manifest. Python counters, no per-hit I/O."""
import lldb
from collections import Counter
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/idxhist3"
# runtime PCs (slide 0x4bbc000; file = rt - slide)
PCS = {
    "A_c15": 0x19630e688, "A_T3": 0x19630e698, "A_T1": 0x19630e6a4,
    "A_c7": 0x19630e6b8, "A_T2": 0x19630e6c8,
    "B_c15": 0x19630e7d4, "B_T3": 0x19630e7e4, "B_T1": 0x19630e7f0,
    "B_c7": 0x19630e804, "B_T2": 0x19630e814,
}
def run(manifest, sel, outfile, cap=500000, only=None):
    pcs = {k: v for k, v in PCS.items() if only is None or k.startswith(only + "_")}
    dbg = lldb.debugger
    dbg.SetAsync(False)
    P = D + "/idx3_probe"
    tgt = dbg.CreateTarget(P)
    if not tgt.IsValid():
        print("target invalid"); return
    entry_bp = tgt.BreakpointCreateByName("compression_encode_buffer")
    entry_bid = entry_bp.GetID()
    counts = {n: Counter() for n in pcs}
    totals = Counter()
    bpmap = {}  # bp_id -> name
    bps_set = False
    li = tgt.GetLaunchInfo()
    li.SetArguments(["batch", manifest, D + "/encX", sel], True)
    li.SetWorkingDirectory(D)
    err = lldb.SBError()
    proc = tgt.Launch(li, err)
    if not err.Success():
        print(f"launch fail: {err}"); return
    iters = 0
    while True:
        iters += 1
        if iters > cap + 1000:
            print("iter cap"); proc.Kill(); break
        st = proc.GetState()
        if st == lldb.eStateExited:
            break
        if st != lldb.eStateStopped:
            print(f"unexpected state {st}"); break
        th = proc.GetSelectedThread()
        reason = th.GetStopReason()
        if reason == lldb.eStopReasonBreakpoint:
            bid = int(th.GetStopReasonDataAtIndex(0))
            if bid == entry_bid and not bps_set:
                for name, addr in pcs.items():
                    bp = tgt.BreakpointCreateByAddress(addr)
                    bpmap[bp.GetID()] = name
                bps_set = True
                # disable entry bp to avoid re-hits per file
                entry_bp.SetEnabled(False)
                proc.Continue(); continue
            name = bpmap.get(bid, None)
            if name is None:
                proc.Continue(); continue
            fr = th.GetFrameAtIndex(0)
            x23 = fr.FindRegister("x23").GetValueAsUnsigned()
            counts[name][int(x23)] += 1
            totals[name] += 1
            if sum(totals.values()) >= cap:
                print(f"hit cap {cap}"); proc.Kill(); break
            proc.Continue()
            continue
        else:
            print(f"stop reason {reason}; break"); break
    with open(outfile, "w") as f:
        f.write(f"manifest={manifest} sel={sel} only={only} totals=" + " ".join(f"{k}={totals[k]}" for k in pcs) + "\n")
        for n in pcs:
            items = " ".join(f"{k}:{v}" for k, v in sorted(counts[n].items()))
            f.write(f"{n} n={totals[n]} {items}\n")
    print("totals " + " ".join(f"{k}={totals[k]}" for k in pcs))
    for n in [k for k in ("A_T3", "A_T1", "A_T2", "B_T3", "B_T1", "B_T2") if k in pcs]:
        items = " ".join(f"{k}:{v}" for k, v in sorted(counts[n].items()))
        print(f"  {n} {items}")
