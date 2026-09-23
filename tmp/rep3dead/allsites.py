# allsites.py — count all strb sites in msh_encode. import in lldb.
import lldb
offs=[556,1044,1484,1596,1708,1808,4520,4960,5072,5184,5284,6844,7280,7392,7504,7604,7876,7960]
addrs=[]
hits={}
def cb(frame, bp_loc, d):
  tgt=frame.GetThread().GetProcess().GetTarget()
  a=bp_loc.GetAddress().GetLoadAddress(tgt)
  hits[a]=hits.get(a,0)+1
  return False
def setup(debugger):
  global addrs, hits
  addrs=[]; hits={}
  tgt=debugger.GetSelectedTarget()
  syms=tgt.FindSymbols("msh_encode_buffer")
  base=syms[0].GetSymbol().GetStartAddress().GetLoadAddress(tgt)
  print(f"ALL base={base:#x}")
  for o in offs:
    a=base+o
    addrs.append(a)
    bp=tgt.BreakpointCreateByAddress(a)
    bp.SetScriptCallbackFunction("allsites.cb")
  print("ALL ready")
def report(debugger=None):
  tgt=None
  # map addr->off
  for a in sorted(hits):
    try: idx=addrs.index(a); off=offs[idx]
    except ValueError: off="?"
    print(f"ALL off+{off} addr={a:#x} hits={hits[a]}")
  print(f"ALL total={sum(hits.values())}")
