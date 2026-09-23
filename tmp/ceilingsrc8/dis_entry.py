import lldb
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/ceilingsrc8"
def __lldb_init_module(debugger, internal_dict):
    debugger.HandleCommand("command script add -f dis_entry.dumpdis dumpdis")
def dumpdis(debugger, command, result, internal_dict):
    tgt=debugger.GetSelectedTarget()
    fr=tgt.GetProcess().GetSelectedThread().GetSelectedFrame()
    insns=tgt.ReadInstructions(lldb.SBAddress(fr.GetPC(), tgt), 80)
    for j in range(insns.GetSize()):
        ins=insns.GetInstructionAtIndex(j)
        print("%#x: %s %s"%(ins.GetAddress().GetLoadAddress(tgt),ins.GetMnemonic(tgt),ins.GetOperands(tgt)),flush=True)
