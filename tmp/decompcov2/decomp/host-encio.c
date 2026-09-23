
//WARNING: Possible PIC construction at 0x00019175555c: Changing call to branch
//WARNING: Possible PIC construction at 0x0001917556a4: Changing call to branch
//WARNING: Removing unreachable block (ram,0x000191755560)
//WARNING: Removing unreachable block (ram,0x000191755578)
//WARNING: Removing unreachable block (ram,0x000191755588)
//WARNING: Removing unreachable block (ram,0x000191755664)
//WARNING: Removing unreachable block (ram,0x00019175566c)
//WARNING: Removing unreachable block (ram,0x000191755678)
//WARNING: Removing unreachable block (ram,0x00019175568c)
//WARNING: Removing unreachable block (ram,0x000191755690)
//WARNING: Removing unreachable block (ram,0x000191755570)
//WARNING: Removing unreachable block (ram,0x0001917556a8)
//WARNING: Removing unreachable block (ram,0x0001917556dc)
//WARNING: Removing unreachable block (ram,0x0001917556b8)
//WARNING: Removing unreachable block (ram,0x0001917556d0)
//WARNING: Removing unreachable block (ram,0x0001917556f4)
//WARNING: Removing unreachable block (ram,0x000191755708)
//WARNING: Removing unreachable block (ram,0x000191755740)
//WARNING: Removing unreachable block (ram,0x000191755794)
//WARNING: Removing unreachable block (ram,0x0001917557b8)
//WARNING: Removing unreachable block (ram,0x000191755850)
//WARNING: Removing unreachable block (ram,0x000191755880)
//WARNING: Removing unreachable block (ram,0x000191755848)
//WARNING: Removing unreachable block (ram,0x000191755884)
//WARNING: Removing unreachable block (ram,0x0001917558bc)
//WARNING: Removing unreachable block (ram,0x00019175589c)

void fcn.191755500(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5)

{
    uint8_t *puVar1;
    ulong *puVar2;
    uint64_t uVar3;
    int iVar4;
    int64_t iVar5;
    uint32_t uVar6;
    uint64_t uVar7;
    ulong *puVar8;
    ulong *puVar9;
    uint64_t uVar10;
    uint32_t uVar11;
    ulong uVar12;
    ulong uVar13;
    ulong uVar14;
    int32_t var_69h;
    
    puVar2 = arg1 + 0x200;
    func_0x0001980ec090(puVar2,0x2000);
    uVar11 = arg5;
    if (uVar11 < 8) {
        uVar6 = 0;
    }
    else {
        uVar3 = 0;
        do {
            uVar7 = *(arg4 + uVar3);
            *(puVar2 + (uVar7 & 0xff) * 4) = *(puVar2 + (uVar7 & 0xff) * 4) + 1;
            uVar10 = uVar7 >> 6 & 0x3fc | 0x400;
            *(puVar2 + uVar10) = *(puVar2 + uVar10) + 1;
            uVar10 = uVar7 >> 0xe & 0x3fc | 0x800;
            *(puVar2 + uVar10) = *(puVar2 + uVar10) + 1;
            uVar6 = uVar7 >> 0x18 & 0xff | 0x300;
            *(puVar2 + uVar6 * 4) = *(puVar2 + uVar6 * 4) + 1;
            uVar10 = uVar7 >> 0x1e & 0x3fc | 0x1000;
            *(puVar2 + uVar10) = *(puVar2 + uVar10) + 1;
            uVar10 = uVar7 >> 0x26 & 0x3fc | 0x1400;
            *(puVar2 + uVar10) = *(puVar2 + uVar10) + 1;
            uVar10 = uVar7 >> 0x2e & 0x3fc | 0x1800;
            *(puVar2 + uVar10) = *(puVar2 + uVar10) + 1;
            uVar7 = uVar7 >> 0x36 & 0x3fc | 0x1c00;
            *(puVar2 + uVar7) = *(puVar2 + uVar7) + 1;
            iVar4 = uVar3;
            uVar6 = iVar4 + 8;
            uVar3 = uVar6;
        } while (iVar4 + 0x10U <= uVar11);
    }
    if (uVar6 < uVar11) {
        uVar3 = uVar6;
        iVar5 = (arg5 & 0xffffffffU) - uVar6;
        do {
            puVar1 = arg4 + uVar3;
            uVar3 = uVar3 + 1;
            *(puVar2 + *puVar1 * 4) = *(puVar2 + *puVar1 * 4) + 1;
            iVar5 = iVar5 + -1;
        } while (iVar5 != 0);
    }
    iVar5 = 1;
    do {
        uVar11 = 0;
        puVar8 = puVar2;
        puVar9 = puVar2 + iVar5 * 0x80;
        do {
            uVar12 = *puVar9;
            uVar14 = puVar9[3];
            uVar13 = puVar9[2];
            puVar8[1] = CONCAT44((puVar8[1] >> 0x20) + (puVar9[1] >> 0x20),puVar8[1] + puVar9[1]);
            *puVar8 = CONCAT44((*puVar8 >> 0x20) + (uVar12 >> 0x20),*puVar8 + uVar12);
            puVar8[3] = CONCAT44((puVar8[3] >> 0x20) + (uVar14 >> 0x20),puVar8[3] + uVar14);
            puVar8[2] = CONCAT44((puVar8[2] >> 0x20) + (uVar13 >> 0x20),puVar8[2] + uVar13);
            uVar11 = uVar11 + 8;
            puVar8 = puVar8 + 4;
            puVar9 = puVar9 + 4;
        } while (uVar11 < 0x100);
        iVar5 = iVar5 + 1;
    } while (iVar5 != 8);
    return;
}

