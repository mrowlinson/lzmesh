"""scan3.py — movn/movk gap check: any synthesized 1/9/255/256/257/258 in encoder span?"""
import lldb
TEXT_START = 0x1963037C0; TEXT_SIZE = 0x653CC
LO, HI = 0x19630EB40, 0x196311500
t = lldb.debugger.GetSelectedTarget(); p = t.GetProcess()
err = lldb.SBError(); mem = p.ReadMemory(TEXT_START, TEXT_SIZE, err)
assert err.Success()
n = len(mem)//4; found = 0
for i in range(n):
    w = int.from_bytes(mem[i*4:i*4+4], "little"); a = TEXT_START + i*4
    if not (LO <= a < HI): continue
    if (w & 0xFFE00000) == 0x12800000:  # movn 32
        hw = (w>>21)&3; imm = (w>>5)&0xFFFF
        v = (~(imm << (hw*16))) & 0xFFFFFFFF
        if v in (1,9,255,256,257,258):
            print("0x%x movn val=%d"%(a,v), flush=True); found += 1
    if (w & 0xFFE00000) == 0x72800000:  # movk 32 (report pairs building small vals: skip unless imm small+hw0)
        pass
print("movn-hits=%d done"%found, flush=True)
