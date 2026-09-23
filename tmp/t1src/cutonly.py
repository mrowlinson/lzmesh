import sys
seed, n = sys.argv[1], sys.argv[2]
s = """settings set auto-confirm true
target create /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/t1src/t1src
settings set target.run-args 5 %s 64 %s
b main
process launch
script t=lldb.debugger.GetSelectedTarget();B0=t.FindSymbols('msh_encode_buffer')[0].GetSymbol().GetStartAddress().GetLoadAddress(t);[t.BreakpointCreateByAddress(B0+o) for o in (7676,7740)]
br command add 2
register read w9 w3 w28 w8 w10
continue
DONE
br command add 3
register read w1 w8 w10 w9
continue
DONE
continue
""" % (n, seed)
open('run_cut_%s.txt' % seed, 'w').write(s)
