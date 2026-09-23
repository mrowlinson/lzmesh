import lldb
dbg = lldb.debugger
t = dbg.GetSelectedTarget()
mod = [m for m in t.modules if 'libcompression' in m.file.basename][0]
sec = [s for s in mod.sections if s.name == '__TEXT'][0]
txt = [s for s in sec if s.name == '__text'][0]
base, size = txt.addr.load_addr, txt.size
err = lldb.SBError()
buf = t.process.ReadMemory(base, size, err)
i = buf.find(b'\x08\x7e\x9e\x52')
site = base + i
print(f"SITE mov-f3f0 = 0x{site:x}")
print("next4:", buf[i+4:i+8].hex(), "(expect 69ca40b9)")
bp = t.BreakpointCreateByAddress(site + 16)
bp.SetAutoContinue(True)
cmds = lldb.SBStringList()
for c in ['register read x19 w8 w9', 'x/wx $x19+0xc8', 'bt 2']:
    cmds.AppendString(c)
bp.SetCommandLineCommands(cmds)
print("bp:", bp.GetID(), "at", hex(site+16))
dbg.SetAsync(False)
t.process.Continue()
print("resumed-and-exited rc=", t.process.exit_state if hasattr(t.process,'exit_state') else '?')
