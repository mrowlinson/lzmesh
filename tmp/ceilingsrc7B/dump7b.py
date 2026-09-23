import lldb, sys, struct
dbg = lldb.SBDebugger.Create()
dbg.SetAsync(False)
tgt = dbg.CreateTarget(sys.argv[1])
li = lldb.SBLaunchInfo([sys.argv[2]])
err = lldb.SBError()
proc = tgt.Launch(li, err)
assert err.Success(), err
# find __TEXT.__text bounds
text_start = text_size = 0
for m in tgt.modules:
    if 'libcompression' in m.file.basename:
        for s in m.sections:
            if s.name == '__TEXT':
                for i in range(s.num_sub_sections):
                    ss = s.GetSubSectionAtIndex(i)
                    if ss.name == '__text':
                        text_start, text_size = ss.load_addr, ss.size
print(f"TEXT start={text_start:#x} size={text_size} ({text_size:#x})")
for m in tgt.modules:
    if 'libcompression' in m.file.basename:
        print("Msh syms:")
        for name in ['msh_encode_buffer','MshEncoderFlush','msh_encode_scratch_size']:
            for sym in m.symbols:
                if sym.name == name:
                    print(f"  {name} file={sym.addr.file_addr:#x} load={sym.addr.load_addr:#x}")
                    break
mem = lldb.SBError()
buf = proc.ReadMemory(text_start, text_size, mem)
assert mem.Success(), mem
open(sys.argv[3],'wb').write(bytes(buf))
print("wrote", sys.argv[3], len(buf))
# pattern hits (own bytes from own sim disasm)
def find_all(needle):
    out=[]; i=-1
    while True:
        i = buf.find(needle, i+1)
        if i<0: break
        out.append(text_start+i)
    return out
p_b2 = bytes([0x08,0x7e,0x9e,0x52])
p_b2full = bytes([0x08,0x7e,0x9e,0x52,0x69,0xca,0x40,0xb9,0x29,0x79,0x1f,0x53])
p_b0pair = bytes([0x09,0x00,0x80,0x52,0xe9,0x0f,0x01,0xb9])
p_movi = bytes([0x00,0x24,0x02,0x0f])
print("P-B2 mov-only hits:", [f"{a:#x}" for a in find_all(p_b2)])
print("P-B2 full12 hits:", [f"{a:#x}" for a in find_all(p_b2full)])
print("P-B0 pair hits:", [f"{a:#x}" for a in find_all(p_b0pair)])
print("P-movi count:", len(find_all(p_movi)), [f"{a:#x}" for a in find_all(p_movi)][:12])
proc.Kill()
