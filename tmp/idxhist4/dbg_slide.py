# dbg_slide.py — one-shot addr diagnostics. Bound.
import sys, os
sys.path.insert(0, "/Applications/Xcode.app/Contents/SharedFrameworks/LLDB.framework/Resources/Python")
import lldb
FILE_PC = 0x1917527d4  # B_c15
def main():
    probe = sys.argv[1]
    lldb.SBDebugger.Initialize()
    dbg = lldb.SBDebugger.Create()
    dbg.SetAsync(False)
    try:
        tgt = dbg.CreateTarget(probe)
        print("tgt ok", tgt.IsValid())
        bp = tgt.BreakpointCreateByName("main")
        li = lldb.SBLaunchInfo(["round", "0xE05", sys.argv[2]])
        li.SetWorkingDirectory(os.path.dirname(os.path.abspath(probe)))
        err = lldb.SBError()
        proc = tgt.Launch(li, err)
        print("launch", err.Success(), proc.IsValid(), proc.GetState())
        for mi in range(tgt.GetNumModules()):
            if mi > 60: break
            m = tgt.GetModuleAtIndex(mi)
            fs = m.GetFileSpec().GetFilename()
            if fs and "compression" in fs:
                print("mod", fs, m.GetFileSpec().GetDirectory())
                print("  numsec", m.GetNumSections())
                for i in range(min(m.GetNumSections(), 12)):
                    s = m.GetSectionAtIndex(i)
                    print("  sec", s.GetName(), "file=%x" % s.GetFileAddress(),
                          "load=%x" % s.GetLoadAddress(tgt))
                try:
                    ha = m.GetObjectFileHeaderAddress()
                    print("  hdr file=%x load=%x" % (ha.GetFileAddress(), ha.GetLoadAddress(tgt)))
                except Exception as e:
                    print("  hdr fail", e)
        sa = tgt.ResolveFileAddress(FILE_PC)
        print("resolve valid", sa.IsValid())
        if sa.IsValid():
            print("  file=%x load=%x" % (sa.GetFileAddress(), sa.GetLoadAddress(tgt)))
            print("  mod", sa.GetModule().GetFileSpec().GetFilename() if sa.GetModule().IsValid() else "?")
            print("  sec", sa.GetSection().GetName() if sa.GetSection().IsValid() else "?")
        # also try ResolveLoadAddress on expected rt
        rt_exp = 0x19630e7d4
        sb = tgt.ResolveLoadAddress(rt_exp)
        print("rt-resolve valid", sb.IsValid())
        if sb.IsValid():
            print("  sym", sb.GetSymbol().GetName() if sb.GetSymbol().IsValid() else "?",
                  "sec", sb.GetSection().GetName() if sb.GetSection().IsValid() else "?")
    finally:
        try: proc.Kill()
        except Exception: pass
        try: dbg.DeleteTarget(tgt)
        except Exception: pass
        lldb.SBDebugger.Destroy(dbg)
        lldb.SBDebugger.Terminate()
if __name__ == "__main__":
    main()
