# findT2.py — OWN lldb helper. locates L5 loop-back + shared exit in LIVE Apple TEXT only.
# no __const access. run inside lldb: command script import ./findT2.py  ;  findt2
import lldb

PATS = {
    "L5loop16": bytes([0x89, 0x27, 0x00, 0x11, 0x9F, 0x03, 0x0A, 0x6B,
                       0x22, 0x31, 0x43, 0x7A, 0x69, 0xC5, 0xFF, 0x54]),
    "triple12": bytes([0x89, 0x27, 0x00, 0x11, 0x9F, 0x03, 0x0A, 0x6B,
                       0x22, 0x31, 0x43, 0x7A]),
    "shared8": bytes([0x3F, 0x01, 0x03, 0x6B, 0xA8, 0x03, 0x00, 0x54]),
    "capgate4": bytes([0x5F, 0x9D, 0x00, 0x71]),
}

def findt2(debugger, command, result, d):
    t = debugger.GetSelectedTarget()
    p = t.GetProcess()
    if not p or not p.is_alive if hasattr(p, "is_alive") else False:
        pass
    mod = None
    for m in t.modules:
        if "libcompression" in m.file.basename:
            mod = m
            break
    if mod is None:
        result.AppendMessage("FIND no libcompression module")
        return
    sec = None
    names = []
    for seg in mod.sections:
        for k in range(seg.GetNumSubSections()):
            s = seg.GetSubSectionAtIndex(k)
            names.append("%s.%s" % (seg.name, s.name))
            if seg.name == "__TEXT" and s.name == "__text":
                sec = s
    if sec is None:
        result.AppendMessage("FIND no __text; sections: %s" % names[:40])
        return
    base = sec.GetLoadAddress(t)
    size = sec.size
    result.AppendMessage("FIND text base=%#x size=%d" % (base, size))
    err = lldb.SBError()
    buf = p.ReadMemory(base, size, err)
    if not err.Success():
        result.AppendMessage("FIND ReadMemory fail: %s" % err.GetCString())
        return
    b = bytes(buf)
    for name, pat in PATS.items():
        hits = []
        i = b.find(pat)
        while i >= 0:
            hits.append(base + i)
            i = b.find(pat, i + 1)
        result.AppendMessage("FIND %s nhit=%d %s" % (
            name, len(hits), " ".join("%#x" % h for h in hits[:12])))
    # neighbor check: capgate should sit at shared+24 (host layout per T2SRC)
    i = b.find(PATS["shared8"])
    if i >= 0:
        tail = b[i:i + 64]
        j = tail.find(PATS["capgate4"])
        result.AppendMessage("FIND shared->capgate delta=%s (expect 24)" % (j if j >= 0 else "none"))

def __lldb_init_module(debugger, d):
    debugger.HandleCommand("command script add -f findT2.findt2 findt2")
