import lldb
t = lldb.debugger.GetSelectedTarget()
p = t.GetProcess()
base, size = 0x1963037c0, 0x653cc
err = lldb.SBError()
buf = p.ReadMemory(base, size, err)
def findAll(pat, name, filt=None):
    offs, i = [], 0
    while True:
        j = buf.find(pat, i)
        if j < 0: break
        offs.append(j); i = j + 1
    print(name, "nhits=", len(offs))
    for j in offs[:16]:
        w = int.from_bytes(buf[j-1:j+3], "little") if j >= 1 else 0
        print("  text+0x%x w=0x%08x" % (j, w))
findAll(bytes([0x7e,0x9e,0x52]), "f3f0-imm16?")
findAll(bytes([0x80,0x88,0x52]), "4000-imm16?")
