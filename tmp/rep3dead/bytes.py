# bytes.py — read token-assembly bytes. import in lldb.
import lldb, binascii
def dump(debugger):
  tgt=debugger.GetSelectedTarget()
  syms=tgt.FindSymbols("msh_encode_buffer")
  base=syms[0].GetSymbol().GetStartAddress().GetLoadAddress(tgt)
  print(f"BASE {base:#x} __text+45952")
  for o in [1776,1780,1784,1808,5252,5256,5260,5284,7572,7576,7580,7604]:
    a=base+o
    err=lldb.SBError()
    m=tgt.GetProcess().ReadMemory(a,4,err)
    hx=binascii.hexlify(bytearray(m)).decode() if err.Success() else "ERR"
    print(f"off+{o} addr={a:#x} bytes={hx}")
