import lldb

dbg = lldb.debugger
t = dbg.GetSelectedTarget()
# anchor: compression_decode_buffer == __TEXT.__text + 24036 (deterministic, ASLR off)
syms = t.FindSymbols('compression_decode_buffer')
addr = None
for sc in syms:
    sym = sc.GetSymbol()
    if sym is None:
        continue
    a = sym.GetStartAddress().GetLoadAddress(t)
    if a and a != 0xFFFFFFFFFFFFFFFF:
        addr = a
        break
assert addr, 'no anchor'
print('ANCHOR compression_decode_buffer=%#x' % addr)
base = addr - 24036
print('HOST TEXT base=%#x' % base)
size = 0xD9000  # __TEXT span upper bound (host map 886880 B)
err = lldb.SBError()
buf = t.process.ReadMemory(base, size, err)
assert err.Success(), 'readmem fail %s' % err
pat = bytes.fromhex('6b4128917f4140f1')  # add x11,x11,#0xa10 ; cmp x11,#0x10,lsl#12
hits = []
i = buf.find(pat)
while i >= 0:
    hits.append(base + i)
    i = buf.find(pat, i + 1)
print('PATTERN HITS:', [hex(h) for h in hits])
assert len(hits) == 1, 'expected unique site'
cmp_addr = hits[0] + 4
print('HOST SITE cmp=%#x bgt=%#x' % (cmp_addr, cmp_addr + 4))
bp = t.BreakpointCreateByAddress(cmp_addr)
print('BP %d @ %#x' % (bp.GetID(), cmp_addr))
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc/siteaddr.txt', 'w').write(hex(cmp_addr))
