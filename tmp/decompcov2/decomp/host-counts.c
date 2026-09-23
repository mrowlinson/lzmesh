
void fcn.1917558c0(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4)

{
    uint8_t *puVar1;
    uint64_t uVar2;
    int iVar3;
    int64_t iVar4;
    uint32_t uVar5;
    uint64_t uVar6;
    ulong *puVar7;
    ulong *puVar8;
    uint64_t uVar9;
    uint32_t uVar10;
    ulong uVar11;
    ulong uVar12;
    ulong uVar13;
    
    func_0x0001980ec090(arg1,0x2000);
    uVar10 = arg3;
    if (uVar10 < 8) {
        uVar5 = 0;
    }
    else {
        uVar2 = 0;
        do {
            uVar6 = *(arg2 + uVar2);
            *(arg1 + (uVar6 & 0xff) * 4) = *(arg1 + (uVar6 & 0xff) * 4) + 1;
            uVar9 = uVar6 >> 6 & 0x3fc | 0x400;
            *(arg1 + uVar9) = *(arg1 + uVar9) + 1;
            uVar9 = uVar6 >> 0xe & 0x3fc | 0x800;
            *(arg1 + uVar9) = *(arg1 + uVar9) + 1;
            uVar5 = uVar6 >> 0x18 & 0xff | 0x300;
            *(arg1 + uVar5 * 4) = *(arg1 + uVar5 * 4) + 1;
            uVar9 = uVar6 >> 0x1e & 0x3fc | 0x1000;
            *(arg1 + uVar9) = *(arg1 + uVar9) + 1;
            uVar9 = uVar6 >> 0x26 & 0x3fc | 0x1400;
            *(arg1 + uVar9) = *(arg1 + uVar9) + 1;
            uVar9 = uVar6 >> 0x2e & 0x3fc | 0x1800;
            *(arg1 + uVar9) = *(arg1 + uVar9) + 1;
            uVar6 = uVar6 >> 0x36 & 0x3fc | 0x1c00;
            *(arg1 + uVar6) = *(arg1 + uVar6) + 1;
            iVar3 = uVar2;
            uVar5 = iVar3 + 8;
            uVar2 = uVar5;
        } while (iVar3 + 0x10U <= uVar10);
    }
    if (uVar5 < uVar10) {
        uVar2 = uVar5;
        iVar4 = (arg3 & 0xffffffffU) - uVar5;
        do {
            puVar1 = arg2 + uVar2;
            uVar2 = uVar2 + 1;
            *(arg1 + *puVar1 * 4) = *(arg1 + *puVar1 * 4) + 1;
            iVar4 = iVar4 + -1;
        } while (iVar4 != 0);
    }
    iVar4 = 1;
    do {
        uVar10 = 0;
        puVar7 = arg1;
        puVar8 = arg1 + iVar4 * 0x400;
        do {
            uVar11 = *puVar8;
            uVar13 = puVar8[3];
            uVar12 = puVar8[2];
            puVar7[1] = CONCAT44((puVar7[1] >> 0x20) + (puVar8[1] >> 0x20),puVar7[1] + puVar8[1]);
            *puVar7 = CONCAT44((*puVar7 >> 0x20) + (uVar11 >> 0x20),*puVar7 + uVar11);
            puVar7[3] = CONCAT44((puVar7[3] >> 0x20) + (uVar13 >> 0x20),puVar7[3] + uVar13);
            puVar7[2] = CONCAT44((puVar7[2] >> 0x20) + (uVar12 >> 0x20),puVar7[2] + uVar12);
            uVar10 = uVar10 + 8;
            puVar7 = puVar7 + 4;
            puVar8 = puVar8 + 4;
        } while (uVar10 < arg4);
        iVar4 = iVar4 + 1;
    } while (iVar4 != 8);
    return;
}

