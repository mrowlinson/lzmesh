#!/usr/bin/env python3
"""dbg_mods5.py — list modules at main stop. lldb own harness only."""
import sys, os
def main():
    import lldb
    d = os.path.dirname(os.path.abspath(__file__))
    probe = os.path.join(d, "idx5_probe")
    in_path = os.path.join(d, "inputs", "v5_p21_4k_e05.bin")
    enc_out = os.path.join(d, "enc_hist", "dbg.lzmesh")
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    tgt = dbg.CreateTarget(probe)
    bp_main = tgt.BreakpointCreateByName("main")
    err = lldb.SBError()
    proc = tgt.Launch(dbg.GetListener(), [probe, in_path, "0xE05", enc_out],
                      None, None, None, None, None, 0, False, err)
    print(f"launch err={err} state={proc.GetState()}", flush=True)
    print(f"num_modules={tgt.GetNumModules()}", flush=True)
    for i in range(min(tgt.GetNumModules(), 60)):
        m = tgt.GetModuleAtIndex(i)
        fs = m.GetFileSpec()
        print(f"mod[{i}] file={fs.GetFilename()} dir={fs.GetDirectory()} valid={m.IsValid()}", flush=True)
    # try find variants
    for nm in ["libcompression.dylib", "/usr/lib/libcompression.dylib"]:
        mm = tgt.FindModule(lldb.SBFileSpec(nm))
        print(f"FindModule({nm}) valid={mm.IsValid()}", flush=True)
    try:
        proc.Kill()
    except Exception as e:
        print(f"kill {e}", flush=True)
    lldb.SBDebugger.Destroy(dbg)
    return 0
if __name__ == "__main__":
    sys.exit(main())
