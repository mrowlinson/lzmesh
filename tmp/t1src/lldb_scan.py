import lldb
t = lldb.debugger.GetSelectedTarget()
p = t.GetProcess()
base, size = 0x1963037c0, 0x653cc
err = lldb.SBError()
buf = p.ReadMemory(base, size, err)
print("read", len(buf), "err:", err)
def findAll(pat, name):
    offs, i = [], 0
    while True:
        j = buf.find(pat, i)
        if j < 0: break
        offs.append(j); i = j + 1
    print(name, "nhits=", len(offs))
    for j in offs[:12]:
        print("  text+0x%x abs=0x%x" % (j, base + j))
findAll(bytes([0x09,0x7e,0x9e,0x52]), "movW?_0xf3f0")
findAll(bytes.fromhex("e90741b9e81341b929050051ea9b40b9eb8b40b95f010b6b4a818b1a5f1140712a319f1a4a01080be90701b9ea0f01b9"), "recompute48")
findAll(bytes.fromhex("892700119f030a6b2231437a"), "check12")
findAll(bytes.fromhex("1f013d71"), "cmpW8_0xf40")
findAll(bytes.fromhex("5f9d0071"), "cmpW10_39")
findAll(bytes.fromhex("3f01036b"), "cmpW9W3")
