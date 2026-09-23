import lldb
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc8"
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f dis_at.dumpat dumpat")
    debugger.HandleCommand("command script add -f dis_at.dumpfile dumpfile")
def dumpat(debugger, command, result, internal_dict):
    tgt=debugger.GetSelectedTarget()
    a=int(command.strip(),16)
    insns=tgt.ReadInstructions(lldb.SBAddress(a, tgt), 120)
    for j in range(insns.GetSize()):
        ins=insns.GetInstructionAtIndex(j)
        print("%#x: %s %s"%(ins.GetAddress().GetLoadAddress(tgt),ins.GetMnemonic(tgt),ins.GetOperands(tgt)),flush=True)
def dumpfile(debugger, command, result, internal_dict):
    tgt=debugger.GetSelectedTarget()
    parts=command.split()
    a,n=int(parts[0],16),int(parts[1],16)
    out=open(D+"/"+parts[2],"w")
    end=a+n
    while a<end:
        insns=tgt.ReadInstructions(lldb.SBAddress(a, tgt), 256)
        if insns.GetSize()==0:
            out.write("%#x: <unreadable>\n"%a); a+=4; continue
        for j in range(insns.GetSize()):
            ins=insns.GetInstructionAtIndex(j)
            la=ins.GetAddress().GetLoadAddress(tgt)
            out.write("%#x: %s %s\n"%(la,ins.GetMnemonic(tgt),ins.GetOperands(tgt)))
            a+=ins.GetByteSize()
    out.close()
    print("wrote "+parts[2],flush=True)
