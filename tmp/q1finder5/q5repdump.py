import lldb
def run():
    dbg = lldb.SBDebugger.Create(); dbg.SetAsync(False)
    tgt = dbg.CreateTarget("./qh5")
    tgt.BreakpointCreateByName("compression_decode_buffer")
    li = tgt.GetLaunchInfo()
    li.SetArguments(["dec", "out/mb-alpha16-18000-0.lz", "out/rep.dec", "20000"], True)
    li.SetWorkingDirectory("/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder5")
    err = lldb.SBError()
    proc = tgt.Launch(li, err)
    assert err.Success(), err
    out = open("logs/q5-repbytes.log", "w")
    # guess from Pal layout: filter-84
    base = 0x196368b80
    mem = proc.ReadMemory(base, 176, err)
    out.write("read base=0x%x ok=%s\n" % (base, err.Success()))
    if err.Success():
        m = bytes(mem)
        for i in range(0, 176, 16):
            out.write("+%03x: " % i + m[i:i+16].hex(" ") + "\n")
    # uniqueness: memory find rep pattern in const region (2MB around)
    ci = dbg.GetCommandInterpreter(); res = lldb.SBCommandReturnObject()
    ci.HandleCommand("memory find -e '00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e' 0x196300000 0x1963a0000", res)
    out.write("--- find rep ---\n" + res.GetOutput() + res.GetError())
    ci.HandleCommand("memory read -c 48 -f x -s 1 0x%x" % base, res)
    out.write("--- memread ---\n" + res.GetOutput())
    out.close()
    print("REP-DONE")
    proc.Kill()
    lldb.SBDebugger.Destroy(dbg)
