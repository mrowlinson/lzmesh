
ulong sym._PalEncoderAppendStream(int64_t arg1,uchar noname_1 [16],int64_t arg2,int64_t arg3)

{
    uint32_t uVar1;
    uint32_t uVar2;
    int iVar3;
    ulong uVar4;
    ulong in_x1;
    
    if (arg3 != 0) {
        iVar3 = sym._HuffmanBufferEncodeIO(*(arg1 + 0x20),in_x1,*(arg1 + 0x28),arg2,arg3);
        if (iVar3 < 0) {
            uVar2 = *(arg1 + 0x18);
            uVar1 = uVar2 + arg3;
            *(arg1 + 0x18) = uVar1;
            if (uVar1 <= *(arg1 + 0x1c) && *(arg1 + 0x10) != 0) {
                sym.imp.memcpy(*(arg1 + 0x10) + uVar2,arg2,arg3 & 0xffffffff);
            }
            uVar4 = 0;
        }
        else if (iVar3 == 0) {
            uVar4 = 2;
        }
        else {
            uVar2 = *(arg1 + 0x18);
            uVar1 = uVar2 + 1;
            *(arg1 + 0x18) = uVar1;
            if (uVar1 <= *(arg1 + 0x1c) && *(arg1 + 0x10) != 0) {
                *(*(arg1 + 0x10) + uVar2) = *arg2;
            }
            uVar4 = 1;
        }
        return uVar4;
    }
    return 0;
}

