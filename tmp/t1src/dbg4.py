import lldb
def cb(frame, bp_loc, d):
    print('CB-FIRED w9=0x%x' % frame.FindRegister('w9').GetValueAsUnsigned(), flush=True)
    return True
t = lldb.debugger.GetSelectedTarget()
B0 = t.FindSymbols('msh_encode_buffer')[0].GetSymbol().GetStartAddress().GetLoadAddress(t)
b = t.BreakpointCreateByAddress(B0 + 7676)
b.SetScriptCallbackFunction('dbg4.cb')
print('bp set', flush=True)
