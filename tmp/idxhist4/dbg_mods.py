# dbg_mods.py — list modules after do_round stop. Bound.
import sys, os
sys.path.insert(0, "/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python")
import lldb
def main():
    probe = sys.argv[1]
    lldb.SBDebugger.Initialize()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    try:
        tgt = dbg.CreateTarget(probe)
        bp = tgt.BreakpointCreateByName("do_round")
        print("bp do_round valid", bp.IsValid(), "locs", bp.GetNumLocations())
        li = lldb.SBLaunchInfo(["round", "0xE05", sys.argv[2]])
        li.SetWorkingDirectory(os.path.dirname(os.path.abspath(probe)))
        err = lldb.SBError()
        proc = tgt.Launch(li, err)
        print("launch", err.Success(), "state", proc.GetState())
        n = tgt.GetNumModules()
        print("nmods", n)
        for mi in range(min(n, 200)):
            m = tgt.GetModuleAtIndex(mi)
            fs = m.GetFileSpec()
            print(mi, fs.GetFilename(), fs.GetDirectory())
    finally:
        try: proc.Kill()
        except Exception: pass
        try: dbg.DeleteTarget(tgt)
        except Exception: pass
        lldb.SBDebugger.Destroy(dbg)
        lldb.SBDebugger.Terminate()
if __name__ == "__main__":
    main()
