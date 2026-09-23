
//WARNING: Control flow encountered bad instruction data
//WARNING: Possible PIC construction at 0x000191755b8c: Changing call to branch
//WARNING: Possible PIC construction at 0x000191755da0: Changing call to branch
//WARNING: Removing unreachable block (ram,0x000191755b90)
//WARNING: Removing unreachable block (ram,0x000191755c30)
//WARNING: Removing unreachable block (ram,0x000191755c40)
//WARNING: Removing unreachable block (ram,0x000191755b94)
//WARNING: Removing unreachable block (ram,0x000191755ba4)
//WARNING: Removing unreachable block (ram,0x000191755bcc)
//WARNING: Removing unreachable block (ram,0x000191755bd4)
//WARNING: Removing unreachable block (ram,0x000191755c04)
//WARNING: Removing unreachable block (ram,0x000191755c2c)
//WARNING: Removing unreachable block (ram,0x000191755c68)
//WARNING: Removing unreachable block (ram,0x000191755c74)
//WARNING: Removing unreachable block (ram,0x000191755c8c)
//WARNING: Removing unreachable block (ram,0x000191755d3c)
//WARNING: Removing unreachable block (ram,0x000191755d48)
//WARNING: Removing unreachable block (ram,0x000191755ca4)
//WARNING: Removing unreachable block (ram,0x000191755cb4)
//WARNING: Removing unreachable block (ram,0x000191755cdc)
//WARNING: Removing unreachable block (ram,0x000191755ce0)
//WARNING: Removing unreachable block (ram,0x000191755d10)
//WARNING: Removing unreachable block (ram,0x000191755d38)
//WARNING: Removing unreachable block (ram,0x000191755d70)
//WARNING: Removing unreachable block (ram,0x000191755d7c)
//WARNING: Removing unreachable block (ram,0x000191755d94)
//WARNING: Removing unreachable block (ram,0x000191755da4)
//WARNING: Removing unreachable block (ram,0x000191755e44)
//WARNING: Removing unreachable block (ram,0x000191755e54)
//WARNING: Removing unreachable block (ram,0x000191755da8)
//WARNING: Removing unreachable block (ram,0x000191755db8)
//WARNING: Removing unreachable block (ram,0x000191755de0)
//WARNING: Removing unreachable block (ram,0x000191755de8)
//WARNING: Removing unreachable block (ram,0x000191755e18)
//WARNING: Removing unreachable block (ram,0x000191755e40)
//WARNING: Removing unreachable block (ram,0x000191755e7c)
//WARNING: Removing unreachable block (ram,0x000191755e88)
//WARNING: Removing unreachable block (ram,0x000191755ea0)
//WARNING: Removing unreachable block (ram,0x000191755ebc)
//WARNING: Removing unreachable block (ram,0x000191755ec4)
//WARNING: Removing unreachable block (ram,0x000191755fbc)

void fcn.191755a50(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5)

{
    int64_t iVar1;
    uint16_t *puVar2;
    uint32_t uVar3;
    uint32_t uVar4;
    uint16_t uVar5;
    uint32_t uVar6;
    code *pcVar7;
    char cVar8;
    uint32_t uVar9;
    int iVar10;
    uint64_t uVar11;
    int64_t iVar12;
    int64_t iVar13;
    int64_t iVar14;
    int64_t iVar15;
    int iVar16;
    int64_t iVar17;
    uint64_t uVar18;
    uint32_t uVar19;
    uint32_t uVar20;
    uint32_t uVar21;
    uint32_t uVar22;
    uint64_t uVar23;
    uint64_t unaff_x30;
    
    uVar11 = 0;
    uVar23 = 0;
    iVar14 = arg1 + 0x200;
    iVar17 = arg1 + 0x1200;
    do {
        *(iVar17 + uVar23 * 2) = uVar11;
        uVar22 = uVar23;
        if (*(iVar14 + uVar11 * 4) != 0) {
            uVar22 = uVar22 + 1;
        }
        uVar23 = uVar22;
        uVar11 = uVar11 + 1;
    } while ((arg3 & 0xffffffffU) != uVar11);
    iVar1 = arg1 + 0x600;
    if (uVar22 != 1) {
        iVar1 = arg1 + 0x1600;
        *(arg1 + 0x16f8) = 0;
        *(arg1 + 0x16f0) = 0;
        *(arg1 + 0x16e8) = 0;
        *(arg1 + 0x16e0) = 0;
        *(arg1 + 0x16d8) = 0;
        *(arg1 + 0x16d0) = 0;
        *(arg1 + 0x16c8) = 0;
        *(arg1 + 0x16c0) = 0;
        *(arg1 + 0x16b8) = 0;
        *(arg1 + 0x16b0) = 0;
        *(arg1 + 0x16a8) = 0;
        *(arg1 + 0x16a0) = 0;
        *(arg1 + 0x1698) = 0;
        *(arg1 + 0x1690) = 0;
        *(arg1 + 0x1688) = 0;
        *(arg1 + 0x1680) = 0;
        *(arg1 + 0x1678) = 0;
        *(arg1 + 0x1670) = 0;
        *(arg1 + 0x1668) = 0;
        *(arg1 + 0x1660) = 0;
        *(arg1 + 0x1658) = 0;
        *(arg1 + 0x1650) = 0;
        *(arg1 + 0x1648) = 0;
        *(arg1 + 0x1640) = 0;
        *(arg1 + 0x1638) = 0;
        *(arg1 + 0x1630) = 0;
        *(arg1 + 0x1628) = 0;
        *(arg1 + 0x1620) = 0;
        *(arg1 + 0x1618) = 0;
        *(arg1 + 0x1610) = 0;
        *(arg1 + 0x1608) = 0;
        *(arg1 + 0x1600) = 0;
        *(arg1 + 0x1700) = 0;
        if (uVar22 != 0) {
            iVar12 = 0;
            do {
                iVar13 = *(iVar14 + *(iVar17 + iVar12 * 2) * 4) + 1;
                *(iVar1 + iVar13) = *(iVar1 + iVar13) + '\x01';
                iVar12 = iVar12 + 1;
                uVar23 = uVar23 - 1;
            } while (uVar23 != 0);
        }
        cVar8 = '\0';
        iVar14 = 0;
        iVar17 = 0x100;
        do {
            iVar14 = iVar14 + 1;
            cVar8 = *(iVar1 + iVar14) + cVar8;
            *(iVar1 + iVar14) = cVar8;
            iVar17 = iVar17 + -1;
        } while (iVar17 != 0);
    //WARNING: Bad instruction - Truncating control flow here
        halt_baddata();
    }
    iVar12 = arg1 + 0xe00;
    *(arg1 + 0x1202) = 0x1ff;
    *(arg1 + 0x9fc) = 0xffffffff;
    uVar22 = 3;
    if (arg4 < 4) {
        uVar22 = arg4;
    }
    uVar21 = (arg5 >> (uVar22 & 0x1f)) + 1;
    do {
        iVar13 = 0;
        iVar15 = 1;
        do {
            uVar11 = *(iVar17 + iVar13 * 2);
            if (uVar21 <= *(iVar14 + uVar11 * 4)) break;
            *(iVar14 + uVar11 * 4) = uVar21;
            iVar13 = iVar13 + 1;
            iVar15 = iVar15 + -1;
        } while (iVar15 != 0);
        uVar18 = 0;
        uVar11 = 0x100;
        uVar23 = 0x100;
        do {
            *(iVar14 + uVar23 * 4) = 0xffffffff;
            uVar5 = *(iVar17 + uVar18 * 2);
            uVar9 = uVar11;
            uVar20 = uVar18;
            if (*(iVar14 + uVar11 * 4) < *(iVar14 + uVar5 * 4)) {
                uVar6 = uVar9 + 1;
                uVar19 = uVar9;
            }
            else {
                uVar19 = uVar5;
                uVar20 = uVar20 + 1;
                uVar6 = uVar9;
            }
            uVar5 = *(iVar17 + uVar20 * 2);
            uVar9 = *(iVar14 + uVar5 * 4);
            uVar4 = *(iVar14 + uVar6 * 4);
            if (uVar4 < uVar9) {
                uVar3 = uVar6 + 1;
            }
            else {
                uVar3 = uVar6;
                uVar6 = uVar5;
            }
            uVar11 = uVar3;
            if (uVar9 <= uVar4) {
                uVar20 = uVar20 + 1;
            }
            uVar18 = uVar20;
            *(iVar14 + uVar23 * 4) = *(iVar14 + uVar6 * 4) + *(iVar14 + uVar19 * 4);
            *(iVar1 + uVar23 * 4) = uVar19 + uVar6 * 0x10000;
            uVar9 = uVar23 + 1;
            uVar23 = uVar9;
        } while (uVar20 == 0);
        if (uVar3 + 2 <= uVar9) {
            iVar16 = uVar3 * 0x10001 + 1;
            do {
                *(iVar1 + uVar23 * 4) = iVar16;
                uVar20 = uVar23 + 1;
                uVar23 = uVar20;
                iVar10 = uVar11;
                uVar11 = iVar10 + 2;
                iVar16 = iVar16 + 0x20002;
            } while (iVar10 + 4U <= uVar20);
        }
        func_0x0001980ec090(iVar12,arg3 & 0xffffffffU);
        *(iVar12 + uVar11) = 0;
        uVar20 = uVar11;
        while( true ) {
            if (uVar20 < 0x100) {
                if (((unaff_x30 ^ unaff_x30 << 1) >> 0x3e & 1) != 0) {
    //WARNING: Does not return
                    pcVar7 = SoftwareBreakpoint(0xc471,0x191756094);
                    (*pcVar7)();
                }
                halt_baddata();
            }
            if (uVar22 <= *(iVar12 + uVar11)) break;
            puVar2 = iVar1 + uVar11 * 4;
            cVar8 = *(iVar12 + uVar11) + 1;
            *(iVar12 + *puVar2) = cVar8;
            *(iVar12 + puVar2[1]) = cVar8;
            uVar20 = uVar11 - 1;
            uVar11 = uVar20;
        }
        uVar21 = uVar21 << 1;
    } while( true );
}

