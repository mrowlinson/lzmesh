import lldb
t = lldb.debugger.GetSelectedTarget()
for m in t.module_iter():
    print('MOD', m.GetFileSpec().GetFilename())
    if 'libcompression' in (m.GetFileSpec().GetFilename() or ''):
        for i in range(m.GetNumSections()):
            s = m.GetSectionAtIndex(i)
            print('  SEC', repr(s.GetName()), 'load=%#x size=%#x' % (s.GetLoadAddress(t), s.GetByteSize()))
