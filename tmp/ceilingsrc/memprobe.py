import lldb
t = lldb.debugger.GetSelectedTarget()
p = t.process
err = lldb.SBError()
d = p.ReadMemory(0x1963037c0, 64, err)
print(type(d), repr(d)[:120])
print('err', err)
try:
    print('bytes-len', len(bytes(d)))
except Exception as e:
    print('bytes() fail', e)
