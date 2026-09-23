# bp_one.py — lldb SB: count token-store sel at 3 sites for one cell. terse.
import lldb, sys, os
cell=sys.argv[1] if len(sys.argv)>1 else "cells/R3D-056.bin"
algo=sys.argv[2] if len(sys.argv)>2 else "e05"
enc="/tmp/rep3-tmp.enc"
dec="/tmp/rep3-tmp.dec"
# use WRITE-ALLOW tmp, not /tmp (rule). override:
enc="cells/lldb-tmp.enc"; dec="cells/lldb-tmp.dec"

dbg=lldb.SBDebugger.Create()
dbg.SetAsync(False)
tgt=dbg.CreateTarget("harness")
if not tgt.IsValid():
  print("target fail"); sys.exit(2)
# bp at harness.c:51 (after dlopen)
bp_main=tgt.BreakpointCreateByLocation("harness.c",51)
err=lldb.SBError()
args=["harness",cell,enc,dec,algo]
# launch, stop at main bp
proc=tgt.LaunchSimple(args,None,os.getcwd())
if proc.GetState()!=lldb.eStateStopped:
  print(f"launch state {proc.GetState()}"); sys.exit(3)
# find msh_encode
syms=tgt.FindSymbols("msh_encode_buffer")
if syms.GetSize()==0:
  print("no msh sym"); sys.exit(4)
sym=syms[0].GetSymbol()
base=sym.GetStartAddress().GetLoadAddress(tgt)
print(f"msh_encode base={base:#x} off __text+45952")
offs=[1808,5284,7604]
addrs=[base+o for o in offs]
print(f"sites: {['%#x'%a for a in addrs]}")
# read bytes at sites (4B each)
for a,o in zip(addrs,offs):
  e=lldb.SBError(); b=proc.ReadMemory(a,4,e)
  import binascii
  hx=binascii.hexlify(bytes(b)).decode() if e.Success() else f"ERR {e}"
  print(f"off+{o} addr={a:#x} bytes={hx}")

counts={"A_tot":0,"B_tot":0,"C_tot":0,"sel3":0,"sel_hist":{0:0,1:0,2:0,3:0,4:0},"tok_rep3":0}
# rep3 set
rep3=set()
for lit in range(4):
  for ln in range(8):
    rep3.add((lit<<6)|0x18|ln)

def cb(frame, bp_loc, internal):
  bpid=bp_loc.GetBreakpoint().GetID()
  # regs
  x8=frame.FindRegister("x8").GetValueAsUnsigned()
  x28=frame.FindRegister("x28").GetValueAsUnsigned()
  x27=frame.FindRegister("x27").GetValueAsUnsigned()
  tok=x8 & 0xFF
  # site?
  addr=bp_loc.GetAddress().GetLoadAddress(tgt)
  if addr==addrs[0]:
    sel=x28 & 0xFFFFFFFF; counts["A_tot"]+=1
  elif addr==addrs[1]:
    sel=x28 & 0xFFFFFFFF; counts["B_tot"]+=1
  elif addr==addrs[2]:
    sel=x27 & 0xFFFFFFFF; counts["C_tot"]+=1
  else:
    sel=99
  if sel in counts["sel_hist"]:
    counts["sel_hist"][sel]+=1
  else:
    counts["sel_hist"][sel]=1
  if sel==3:
    counts["sel3"]+=1
  if tok in rep3:
    counts["tok_rep3"]+=1
    print(f"REP3_HIT site={addr-base} tok={tok:#x} sel={sel}")
  return False  # continue

bps=[]
for a in addrs:
  bp=tgt.BreakpointCreateByAddress(a)
  bp.SetScriptCallbackFunction("bp_one.cb")
  # need module name? use __main__? lldb needs function path. use f"{__name__}.cb"
  bps.append(bp)
# fix callback name (lldb needs module.function)
for bp in bps:
  bp.SetScriptCallbackFunction(f"{__name__}.cb")

# continue to exit
proc.Continue()
# wait until exited
while True:
  st=proc.GetState()
  if st==lldb.eStateExited or st==lldb.eStateCrashed:
    break
  # if stopped (not via our bp? e.g., main bp again for second encode? No, main bp only once? Actually harness.c:51 hits once (first encode call line, not per encode). After continue, it runs to exit, hitting token bps (auto-continue). Should not stop elsewhere.
  # but our token bps auto-continue (return False), so state stays running? Actually with async=False, Continue() blocks until stop that requires interaction (i.e., callback returns True, or no callback). Since our callbacks return False, Continue() should run to exit.
  # if we get here stopped, continue again.
  if st==lldb.eStateStopped:
    # check stop reason? if bp without callback? continue.
    proc.Continue()
  else:
    break

print(f"CELL {cell} algo={algo} A={counts['A_tot']} B={counts['B_tot']} C={counts['C_tot']} sel_hist={counts['sel_hist']} sel3={counts['sel3']} tok_rep3={counts['tok_rep3']}")
ex=proc.GetExitStatus()
print(f"exit={ex}")
lldb.SBDebugger.Destroy(dbg)
sys.exit(0 if (counts['sel3']==0 and counts['tok_rep3']==0) else 5)
