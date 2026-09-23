# census.py — lldb in-session token-site census. import via `command script import census.py`.
import lldb
counts={"A":0,"B":0,"C":0,"sel_hist":{},"sel3":0,"tok_rep3":0,"total":0}
rep3=set((lit<<6)|0x18|ln for lit in range(4) for ln in range(8))
addrs=[]

def sel_cb(frame, bp_loc, d):
  global counts
  try:
    x8=frame.FindRegister("x8").GetValueAsUnsigned() & 0xFFFFFFFF
    x28=frame.FindRegister("x28").GetValueAsUnsigned() & 0xFFFFFFFF
    x27=frame.FindRegister("x27").GetValueAsUnsigned() & 0xFFFFFFFF
  except Exception:
    return False
  tok=x8 & 0xFF
  tgt=frame.GetThread().GetProcess().GetTarget()
  addr=bp_loc.GetAddress().GetLoadAddress(tgt)
  # site id by offset from addrs[0]? use index
  try:
    idx=addrs.index(addr)
  except ValueError:
    idx=-1
  if idx==0:
    sel=x28; counts["A"]+=1
  elif idx==1:
    sel=x28; counts["B"]+=1
  elif idx==2:
    sel=x27; counts["C"]+=1
  else:
    sel=999
  counts["total"]+=1
  counts["sel_hist"][sel]=counts["sel_hist"].get(sel,0)+1
  if sel==3:
    counts["sel3"]+=1
  if tok in rep3:
    counts["tok_rep3"]+=1
  return False

def setup(debugger):
  global addrs, counts
  counts={"A":0,"B":0,"C":0,"sel_hist":{},"sel3":0,"tok_rep3":0,"total":0}
  addrs=[]
  tgt=debugger.GetSelectedTarget()
  syms=tgt.FindSymbols("msh_encode_buffer")
  if syms.GetSize()==0:
    print("CENSUS no sym"); return
  base=syms[0].GetSymbol().GetStartAddress().GetLoadAddress(tgt)
  print(f"CENSUS msh_encode base={base:#x}")
  offs=[1808,5284,7604]
  for o in offs:
    a=base+o
    addrs.append(a)
    bp=tgt.BreakpointCreateByAddress(a)
    bp.SetScriptCallbackFunction("census.sel_cb")
    # read 4B
    err=lldb.SBError()
    mem=tgt.GetProcess().ReadMemory(a,4,err) if tgt.GetProcess().IsValid() else None
    if err.Success() and mem is not None:
      import binascii
      hx=binascii.hexlify(bytearray(mem)).decode()
    else:
      hx="?"
    print(f"CENSUS site off+{o} addr={a:#x} bytes={hx} bp={bp.GetID()}")
  print(f"CENSUS ready addrs={[hex(a) for a in addrs]}")

def report(debugger=None):
  print(f"CENSUS report total={counts['total']} A={counts['A']} B={counts['B']} C={counts['C']} sel_hist={counts['sel_hist']} sel3={counts['sel3']} tok_rep3={counts['tok_rep3']}")
