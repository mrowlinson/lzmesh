import lldb

def find_pat(process, start, size, pat, label):
    err = lldb.SBError()
    mem = process.ReadMemory(start, size, err)
    if not err.Success():
        print(f"{label}: read fail {err}")
        return []
    out = []
    i = 0
    while True:
        j = mem.find(pat, i)
        if j < 0:
            break
        out.append(start + j)
        i = j + 1
    print(f"{label}: {len(out)} hits")
    for a in out[:20]:
        print(f"  {a:#x}")
    return out

def main():
    tgt = lldb.debugger.GetSelectedTarget()
    proc = tgt.GetProcess()
    mod = None
    for m in tgt.modules:
        if "libcompression" in m.GetFileSpec().GetFilename():
            mod = m
            break
    if mod is None:
        print("no libcompression module")
        return
    print(f"mod: {mod.GetFileSpec().GetFilename()} uuid={mod.GetUUIDString()}")
    text = None
    for s in mod.sections:
        if s.GetName() == "__TEXT":
            for sub in s:
                if sub.GetName() == "__text":
                    text = sub
    if text is None:
        print("no __text")
        return
    start = text.GetLoadAddress(tgt)
    size = text.GetByteSize()
    print(f"__text load={start:#x} size={size:#x} end={(start+size):#x}")
    # chooser core: ldur w12,[x21,#1]; cmp w12,w11,uxth
    find_pat(proc, start, size, bytes.fromhex("ac1240b8 9f212b6b".replace(" ", "")), "chooser-ldur-cmp")
    # level cmp cluster pieces
    find_pat(proc, start, size, bytes.fromhex("bf100071"), "cmp-w5-4")
    find_pat(proc, start, size, bytes.fromhex("bf040071"), "cmp-w5-1")
    find_pat(proc, start, size, bytes.fromhex("bf140071"), "cmp-w5-5")

main()
