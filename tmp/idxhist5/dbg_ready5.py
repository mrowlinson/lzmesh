#!/usr/bin/env python3
"""dbg_ready5.py — diagnose hist_ready BP miss."""
import sys, os
def main():
    import lldb
    d = os.path.dirname(os.path.abspath(__file__))
    probe = os.path.join(d, "idx5_probe")
    in_path = os.path.join(d, "inputs", "v5_p21_4k_e05.bin")
    enc_out = os.path.join(d, "enc_hist", "dbg2.lzmesh")
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget(probe)
    bp = tgt.BreakpointCreateByName("hist_ready")
    print(f"bp valid={bp.IsValid()} locs={bp.GetNumLocations()} enabled={bp.IsEnabled()}", flush=True)
    for i in range(bp.GetNumLocations()):
        loc = bp.GetLocationAtIndex(i)
        print(f"loc[{i}] addr={loc.GetAddress()} load={loc.GetLoadAddress()} hit={loc.GetHitCount()}", flush=True)
    err = lldb.SBError()
    proc = tgt.Launch(dbg.GetListener(), [probe, in_path, "0xE05", enc_out],
                      None, None, None, None, None, 0, False, err)
    print(f"launch err={err} state={proc.GetState()} exit={proc.GetExitStatus() if proc.GetState()==lldb.eStateExited else '-'}", flush=True)
    print(f"bp hits={bp.GetHitCount()}", flush=True)
    for i in range(bp.GetNumLocations()):
        loc = bp.GetLocationAtIndex(i)
        print(f"post loc[{i}] load={loc.GetLoadAddress()} hit={loc.GetHitCount()}", flush=True)
    if proc.GetState() == lldb.eStateStopped:
        th = proc.GetSelectedThread()
        print(f"stop reason={th.GetStopReason()} ndata={th.GetStopReasonDataCount()}", flush=True)
        try:
            proc.Kill()
        except Exception as e:
            print(f"kill {e}", flush=True)
    lldb.SBDebugger.Destroy(dbg)
    return 0
if __name__ == "__main__":
    sys.exit(main())
