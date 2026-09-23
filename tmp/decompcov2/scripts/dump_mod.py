"""dump_mod.py — lldb in-process dumper (own extraction, U-DC2).
usage: lldb -b -o 'command script import dump_mod.py' -o 'dump-apple-text' -- dcprobe2 sizes
writes host-text2.bin + host-const2.bin + host-bounds2.txt into logs/."""
import lldb
D2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov2"

def dump_apple_text(debugger, command, result, internal_dict):
    t = debugger.GetSelectedTarget()
    mod = next((m for m in t.modules if "libcompression" in m.file.basename), None)
    if mod is None:
        result.SetError("no libcompression module"); return
    p = t.process
    err = lldb.SBError()
    out = [f"lib={mod.file.fullpath}"]
    seg = mod.FindSection("__TEXT")
    for i in range(seg.GetNumSubSections()):
        s = seg.GetSubSectionAtIndex(i)
        nm = s.GetName(); la = s.GetLoadAddress(t); sz = s.GetByteSize()
        out.append(f"{nm} load={la:#x} size={sz}")
        if nm in ("__text", "__const", "__stubs", "__cstring"):
            mem = p.ReadMemory(la, sz, err)
            if not err.Success():
                out.append(f"  READFAIL {err}"); continue
            tag = {"__text": "host-text2.bin", "__const": "host-const2.bin",
                   "__stubs": "host-stubs2.bin", "__cstring": "host-cstring2.bin"}[nm]
            open(f"{D2}/logs/{tag}", "wb").write(bytes(mem))
            out.append(f"  wrote {tag} {len(mem)}B")
    open(f"{D2}/logs/host-bounds2.txt", "w").write("\n".join(out) + "\n")
    result.AppendMessage("\n".join(out))

def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f dump_mod.dump_apple_text dump-apple-text")
