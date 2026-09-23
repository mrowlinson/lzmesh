
int sym._pal_encode_scratch_size(int64_t arg1)

{
    int iVar1;
    uint32_t uVar2;
    uint32_t uVar3;
    uint32_t uVar4;
    
    uVar2 = arg1;
    uVar3 = 0x100000;
    if (8 < uVar2) {
        uVar3 = 0x800000;
    }
    uVar4 = 0x4000;
    if (uVar2 < 2) {
        uVar4 = 0;
    }
    iVar1 = 0x4ef8c;
    if (uVar2 != 0) {
        iVar1 = (uVar4 | uVar3) + 0x4ef8c;
    }
    return iVar1;
}

