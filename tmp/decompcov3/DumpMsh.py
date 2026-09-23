# DumpMsh.py — Ghidra headless post-script. own file.
# lists recovered functions, Msh subset with body sizes.
fm = currentProgram.getFunctionManager()
out = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/decompcov3/ghidra-msh.txt', 'w')
total = 0
msh = []
for f in fm.getFunctions(True):
    total += 1
    name = f.getName()
    if 'Msh' in name or 'msh_' in name:
        msh.append((str(f.getEntryPoint()), name, f.getBody().getNumAddresses()))
for (addr, name, size) in sorted(msh):
    out.write('%s %s size=%d\n' % (addr, name, size))
out.write('GHIDRA_TOTAL_FUNCS=%d MSH_FUNCS=%d\n' % (total, len(msh)))
out.close()
print('DumpMsh done total=%d msh=%d' % (total, len(msh)))
