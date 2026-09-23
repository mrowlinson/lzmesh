cells = [
    ('L5last', 5, 16200, [2520, 2536, 1856, 7676, 7740, 7804]),
    ('L5split', 5, 16201, [2520, 2536, 1856, 7676, 7740, 7804]),
    ('L1last', 1, 16402, [7672, 7652, 7676, 7740, 7804]),
    ('L1split', 1, 16403, [7672, 7652, 7676, 7740, 7804]),
]
hdr = """settings set auto-confirm true
target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/t1src/t1src
settings set target.run-args {lv} {n} 64 0xC0FFEE
b main
process launch
script t=lldb.debugger.GetSelectedTarget();B0=t.FindSymbols('msh_encode_buffer')[0].GetSymbol().GetStartAddress().GetLoadAddress(t);[t.BreakpointCreateByAddress(B0+o) for o in ({offs})];print('B0=0x%x'%B0)
"""
entry_cmd = """br command add 2
register read w28 w10 w9 w3
br disable 2
continue
DONE
"""
def gate_cmd(i):
    return """br command add %d
register read w28 w27 w26 w9 w8 w10
p/x *(unsigned *)($sp+0x98)
p/x *(unsigned *)($sp+0x88)
p/x *(unsigned *)($sp+0xa8)
continue
DONE
""" % i
def exit_cmd(i):
    return """br command add %d
register read w28 w10 w9 w3
continue
DONE
""" % i
for name, lv, n, offs in cells:
    isL5 = lv == 5
    s = hdr.format(lv=lv, n=n, offs=','.join(map(str, offs)))
    s += entry_cmd
    if isL5:
        s += exit_cmd(3) + gate_cmd(4)
        cut, split, final = 5, 6, 7
    else:
        s += gate_cmd(3)
        cut, split, final = 4, 5, 6
    s += """br command add %d
register read w9 w3 w28 w8 w10
continue
DONE
""" % cut
    s += """br command add %d
register read w1 w8 w10 w9
continue
DONE
""" % split
    s += """br command add %d
register read x1 x3
continue
DONE
""" % final
    s += "br list\ncontinue\n"
    open('run_%s.txt' % name, 'w').write(s)
print('wrote 4')
