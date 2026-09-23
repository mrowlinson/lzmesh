import lldb
hits = []
def cb(frame, bp_loc, d):
    w9 = frame.FindRegister('w9').GetValueAsUnsigned()
    w3 = frame.FindRegister('w3').GetValueAsUnsigned()
    hits.append((w9, w3))
    return False
t = lldb.debugger.GetSelectedTarget()
B0 = t.FindSymbols('msh_encode_buffer')[0].GetSymbol().GetStartAddress().GetLoadAddress(t)
b = t.BreakpointCreateByAddress(B0 + 7676)
b.SetAutoContinue(True)
b.SetScriptCallbackFunction('dbg3.cb')
print('bp set at 0x%x' % (B0 + 7676), flush=True)
