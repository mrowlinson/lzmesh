
void sym._CountsCreateWithBuffer(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4)

{
    ulong *puVar1;
    uint8_t *puVar2;
    int64_t iVar3;
    int64_t iVar4;
    int iVar5;
    uint64_t uVar6;
    ulong *puVar7;
    uint32_t uVar8;
    uint64_t uVar9;
    uint64_t uVar10;
    uint32_t uVar11;
    ulong uVar12;
    ulong uVar13;
    ulong uVar14;
    
    sym.imp.bzero(arg1,0x2000);
    uVar11 = arg3;
    if (uVar11 < 8) {
        uVar8 = 0;
    }
    else {
        uVar6 = 0;
        do {
            uVar9 = *(arg2 + uVar6);
            *(arg1 + (uVar9 & 0xff) * 4) = *(arg1 + (uVar9 & 0xff) * 4) + 1;
            uVar10 = uVar9 >> 8 & 0xff;
            *(arg1 + 0x400 + uVar10 * 4) = *(arg1 + 0x400 + uVar10 * 4) + 1;
            uVar10 = uVar9 >> 0x10 & 0xff;
            *(arg1 + 0x800 + uVar10 * 4) = *(arg1 + 0x800 + uVar10 * 4) + 1;
            uVar10 = uVar9 >> 0x18 & 0xff;
            *(arg1 + 0xc00 + uVar10 * 4) = *(arg1 + 0xc00 + uVar10 * 4) + 1;
            uVar10 = uVar9 >> 0x20 & 0xff;
            *(arg1 + 0x1000 + uVar10 * 4) = *(arg1 + 0x1000 + uVar10 * 4) + 1;
            uVar10 = uVar9 >> 0x28 & 0xff;
            *(sym._lzvn_decode_buffer + uVar10 * 4 + arg1) = *(sym._lzvn_decode_buffer + uVar10 * 4 + arg1) + 1;
            uVar10 = uVar9 >> 0x30 & 0xff;
            *(arg1 + 0x1800 + uVar10 * 4) = *(arg1 + 0x1800 + uVar10 * 4) + 1;
            uVar9 = uVar9 >> 0x36 & 0x3fc;
            *(arg1 + 0x1c00 + uVar9) = *(arg1 + 0x1c00 + uVar9) + 1;
            iVar5 = uVar6;
            uVar8 = iVar5 + 8;
            uVar6 = uVar8;
        } while (iVar5 + 0x10U <= uVar11);
    }
    if (uVar8 < uVar11) {
        iVar3 = (arg3 & 0xffffffffU) - uVar8;
        puVar2 = arg2 + uVar8;
        do {
            *(arg1 + *puVar2 * 4) = *(arg1 + *puVar2 * 4) + 1;
            iVar3 = iVar3 + -1;
            puVar2 = puVar2 + 1;
        } while (iVar3 != 0);
    }
    iVar3 = 1;
    iVar4 = 0x400;
    do {
        uVar11 = 0;
        puVar7 = arg1;
        do {
            puVar1 = puVar7 + iVar4;
            uVar12 = *puVar1;
            uVar14 = puVar1[3];
            uVar13 = puVar1[2];
            puVar7[1] = CONCAT44((puVar7[1] >> 0x20) + (puVar1[1] >> 0x20),puVar7[1] + puVar1[1]);
            *puVar7 = CONCAT44((*puVar7 >> 0x20) + (uVar12 >> 0x20),*puVar7 + uVar12);
            puVar7[3] = CONCAT44((puVar7[3] >> 0x20) + (uVar14 >> 0x20),puVar7[3] + uVar14);
            puVar7[2] = CONCAT44((puVar7[2] >> 0x20) + (uVar13 >> 0x20),puVar7[2] + uVar13);
            uVar11 = uVar11 + 8;
            puVar7 = puVar7 + 4;
        } while (uVar11 < arg4);
        iVar3 = iVar3 + 1;
        iVar4 = iVar4 + 0x400;
    } while (iVar3 != 8);
    return;
}

