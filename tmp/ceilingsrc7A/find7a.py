import lldb
t = lldb.debugger.GetSelectedTarget()
mod = None
for m in t.modules:
    if 'libcompression' in m.file.basename:
        mod = m; break
print("module:", mod.file.fullpath if mod else None)
sec = None
for s in mod.sections:
    if s.name == '__TEXT':
        for sub in s:
            if sub.name == '__text':
                sec = sub; break
base, size = sec.addr.load_addr, sec.size
print(f"__text base=0x{base:x} size=0x{size:x}")
err = lldb.SBError()
buf = t.process.ReadMemory(base, size, err)
print("read ok:", err.Success(), len(buf))
import re
hits = []
i = 0
while True:
    i = buf.find(b'\x7e\x9e\x52', i)
    if i < 0: break
    b0 = buf[i-1] if i >= 1 else 0xff
    if b0 <= 0x1f:
        hits.append(base + i - 1)
    i += 1
print("movz-f3f0 candidates:", [hex(h) for h in hits])
for h in hits:
    print(f"--- dis around 0x{h:x} ---")
    for a in range(h - 8, h + 24, 4):
        ins = t.ReadInstructions(lldb.SBAddress(a, t), 1)
        print(f"0x{a:x}: {ins[0].mnemonic} {ins[0].operands}" if ins.GetSize() else f"0x{a:x}: ???")
