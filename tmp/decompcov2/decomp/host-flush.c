
//WARNING: Possible PIC construction at 0x000191754df0: Changing call to branch
//WARNING: Possible PIC construction at 0x000191754e20: Changing call to branch
//WARNING: Removing unreachable block (ram,0x000191754df4)
//WARNING: Removing unreachable block (ram,0x000191754e24)
//WARNING: Removing unreachable block (ram,0x000191755428)
//WARNING: Removing unreachable block (ram,0x000191754e50)
//WARNING: Removing unreachable block (ram,0x000191754e84)
//WARNING: Removing unreachable block (ram,0x00019175507c)
//WARNING: Removing unreachable block (ram,0x000191755084)
//WARNING: Removing unreachable block (ram,0x00019175509c)
//WARNING: Removing unreachable block (ram,0x0001917550ec)
//WARNING: Removing unreachable block (ram,0x000191755180)
//WARNING: Removing unreachable block (ram,0x000191755198)
//WARNING: Removing unreachable block (ram,0x0001917551b4)
//WARNING: Removing unreachable block (ram,0x0001917551c0)
//WARNING: Removing unreachable block (ram,0x0001917551d4)
//WARNING: Removing unreachable block (ram,0x0001917551d8)
//WARNING: Removing unreachable block (ram,0x0001917551f0)
//WARNING: Removing unreachable block (ram,0x00019175521c)
//WARNING: Removing unreachable block (ram,0x000191755204)
//WARNING: Removing unreachable block (ram,0x000191755220)
//WARNING: Removing unreachable block (ram,0x000191755230)
//WARNING: Removing unreachable block (ram,0x000191755254)
//WARNING: Removing unreachable block (ram,0x00019175528c)
//WARNING: Removing unreachable block (ram,0x0001917552a4)
//WARNING: Removing unreachable block (ram,0x0001917552c4)
//WARNING: Removing unreachable block (ram,0x0001917552dc)
//WARNING: Removing unreachable block (ram,0x0001917552e0)
//WARNING: Removing unreachable block (ram,0x0001917552e4)
//WARNING: Removing unreachable block (ram,0x0001917552f8)
//WARNING: Removing unreachable block (ram,0x000191755314)
//WARNING: Removing unreachable block (ram,0x000191755318)
//WARNING: Removing unreachable block (ram,0x000191755324)

ulong fcn.191754a9c(ulong noname_0,uchar noname_1 [16],double arg3,int64_t arg1,int64_t arg2)

{
    uint32_t uVar1;
    uchar uVar2;
    int iVar3;
    int iVar4;
    int iVar5;
    ulong uVar6;
    ulong *puVar7;
    uint64_t uVar8;
    uint32_t uVar9;
    ulong *puVar11;
    ulong *puVar10;
    uint64_t uVar12;
    uchar *in_x2;
    uint64_t uVar13;
    char cVar14;
    uint32_t uVar15;
    int64_t iVar16;
    uint32_t uVar17;
    uint64_t uVar18;
    uint64_t uVar19;
    uchar *puVar20;
    int iVar21;
    int iVar22;
    int iVar23;
    int iVar24;
    uchar auVar25 [16];
    ulong uStack_150;
    int aiStack_148 [54];
    int64_t iStack_70;
    
    iStack_70 = **0x1e02205c0;
    uVar15 = *(arg1 + 0xd8);
    uVar9 = arg2;
    if (uVar15 < uVar9) {
        *(arg1 + 0xa0) = 0;
        noname_1._0_4_ = *(arg1 + 0x80);
        *(arg1 + 0x8c) = *(arg1 + 0x88);
        *(arg1 + 0x84) = *(arg1 + 0x80);
        *(arg1 + 0x90) = *(arg1 + 0x90);
        uVar17 = uVar9 - uVar15;
        puVar20 = uVar17;
        if (uVar17 == 0) {
code_r0x000191754b40:
            *(arg1 + 0xd8) = uVar15 + 2;
            cVar14 = uVar17 * '@';
            puVar20 = in_x2;
        }
        else {
            if (uVar17 == 1) {
                *(arg1 + 0xd8) = uVar15 + 1;
                uVar2 = *(*arg1 + uVar15);
                uVar15 = *(arg1 + 0x40);
                *(arg1 + 0x40) = uVar15 + 1;
                *(*(arg1 + 0x38) + uVar15) = uVar2;
                *(arg1 + 0xcc) = *(arg1 + 0xcc) + -1;
                uVar15 = *(arg1 + 0xd8);
                goto code_r0x000191754b40;
            }
            iVar16 = *arg1;
            if (*(arg1 + 8) < uVar9 + 0xf) {
                noname_1._0_4_ = func_0x0001980ec180();
            }
            else {
                puVar7 = *(arg1 + 0x38) + *(arg1 + 0x40);
                puVar10 = iVar16 + uVar15;
                do {
                    puVar11 = puVar10 + 2;
                    uVar6 = *puVar10;
                    noname_1._0_4_ = uVar6;
                    puVar7[1] = puVar10[1];
                    *puVar7 = uVar6;
                    puVar7 = puVar7 + 2;
                    puVar10 = puVar11;
                    puVar20 = in_x2;
                } while (puVar11 < iVar16 + (arg2 & 0xffffffffU));
            }
            *(arg1 + 0x40) = *(arg1 + 0x40) + uVar17;
            *(arg1 + 0xcc) = *(arg1 + 0xcc) - uVar17;
            *(arg1 + 0xd8) = *(arg1 + 0xd8) + uVar17 + 2;
            uVar15 = uVar17 - 3;
            if (uVar17 < 3) {
                cVar14 = -0x80;
            }
            else {
                uVar17 = uVar15;
                if (0xfe < uVar15) {
                    uVar17 = 0xff;
                }
                uVar1 = *(arg1 + 0x50);
                *(arg1 + 0x50) = uVar1 + 1;
                *(*(arg1 + 0x48) + uVar1) = uVar17;
                *(arg1 + 0xcc) = *(arg1 + 0xcc) + -1;
                if (0xfe < uVar15) {
                    *(*(arg1 + 0x48) + *(arg1 + 0x50)) = uVar15;
                    *(arg1 + 0x50) = *(arg1 + 0x50) + 4;
                    *(arg1 + 0xcc) = *(arg1 + 0xcc) + -4;
                }
                cVar14 = -0x40;
            }
        }
        uVar15 = *(arg1 + 0x60);
        *(arg1 + 0x60) = uVar15 + 1;
        *(*(arg1 + 0x58) + uVar15) = cVar14;
        iVar5 = *(arg1 + 0xcc) + -1;
        *(arg1 + 0xcc) = iVar5;
        uVar15 = *(arg1 + 0x60);
        uVar17 = *(arg1 + 0x50);
        uVar1 = uVar15;
        if (uVar15 <= uVar17) {
            uVar1 = uVar17;
        }
        if (0x3fff < uVar1) {
            iVar5 = 0;
        }
        *(arg1 + 0xd4) = *(arg1 + 0xd8) + iVar5;
        in_x2 = puVar20;
    }
    else {
        uVar17 = *(arg1 + 0x50);
        uVar15 = *(arg1 + 0x60);
    }
    uVar13 = *(arg1 + 0x40);
    if (uVar17 + *(arg1 + 0x40) + uVar15 + *(arg1 + 0x70) * 5 >> 4 < 0xf41) {
        iVar16 = *(arg1 + 0x10);
        uVar15 = *(arg1 + 0x18);
        uVar17 = *(arg1 + 0x1c);
        *(arg1 + 0x18) = uVar15 + 9;
        if (uVar17 < uVar15 + 9 || iVar16 == 0) goto code_r0x000191754c5c;
        puVar20 = iVar16 + uVar15;
        *puVar20 = 1;
        *(puVar20 + 1) = uVar9 - *(arg1 + 0xd0);
        aiStack_148[0x28] = 0;
        aiStack_148[0x29] = 0;
        aiStack_148[0x26] = 0;
        aiStack_148[0x27] = 0;
        aiStack_148[0x2c] = 0;
        aiStack_148[0x2d] = 0;
        aiStack_148[0x2a] = 0;
        aiStack_148[0x2b] = 0;
        aiStack_148[0x20] = 0;
        aiStack_148[0x21] = 0;
        aiStack_148[0x1e] = 0;
        aiStack_148[0x1f] = 0;
        aiStack_148[0x24] = 0;
        aiStack_148[0x25] = 0;
        aiStack_148[0x22] = 0;
        aiStack_148[0x23] = 0;
        aiStack_148[0x18] = 0;
        aiStack_148[0x19] = 0;
        aiStack_148[0x16] = 0;
        aiStack_148[0x17] = 0;
        aiStack_148[0x1c] = 0;
        aiStack_148[0x1d] = 0;
        aiStack_148[0x1a] = 0;
        aiStack_148[0x1b] = 0;
        aiStack_148[0x10] = 0;
        aiStack_148[0x11] = 0;
        aiStack_148[0xe] = 0;
        aiStack_148[0xf] = 0;
        aiStack_148[0x14] = 0;
        aiStack_148[0x15] = 0;
        aiStack_148[0x12] = 0;
        aiStack_148[0x13] = 0;
        aiStack_148[8] = 0;
        aiStack_148[9] = 0;
        aiStack_148[6] = 0;
        aiStack_148[7] = 0;
        aiStack_148[0xc] = 0;
        aiStack_148[0xd] = 0;
        aiStack_148[10] = 0;
        aiStack_148[0xb] = 0;
        aiStack_148[0] = 0;
        aiStack_148[1] = 0;
        uStack_150 = 0;
        aiStack_148[4] = 0;
        aiStack_148[5] = 0;
        aiStack_148[2] = 0;
        aiStack_148[3] = 0;
        if (0xff < *(arg1 + 0x30)) {
            iVar5 = 0;
            uVar18 = 0;
            uVar9 = *(arg1 + 0x30) - 0x20;
            uVar15 = uVar9 >> 3;
            iVar4 = uVar15 - 0x10;
            iVar21 = uVar15 * *0x1917acbf0;
            iVar22 = uVar15 * (*0x1917acbf0 >> 0x20);
            iVar23 = uVar15 * *0x1917acbf8;
            iVar24 = uVar15 * (*0x1917acbf8 >> 0x20);
            iVar3 = uVar15 * 4;
            iVar16 = 8;
            do {
                uVar19 = uVar18 | 1;
                uVar8 = uVar18 | 2;
                uVar12 = uVar18 | 3;
                aiStack_148[uVar18 * 6] = iVar21 << 3;
                aiStack_148[uVar19 * 6] = iVar22 << 3;
                aiStack_148[uVar8 * 6] = iVar23 << 3;
                aiStack_148[uVar12 * 6] = iVar24 << 3;
                aiStack_148[uVar18 * 6 + 1] = iVar5;
                aiStack_148[uVar19 * 6 + 1] = uVar15 + iVar5;
                aiStack_148[uVar8 * 6 + 1] = uVar15 * 2 + iVar5;
                aiStack_148[uVar12 * 6 + 1] = uVar15 * 2 + (uVar9 >> 3) + iVar5;
                aiStack_148[uVar18 * 6 + 2] = iVar21 + iVar4;
                aiStack_148[uVar19 * 6 + 2] = iVar22 + iVar4;
                aiStack_148[uVar8 * 6 + 2] = iVar23 + iVar4;
                aiStack_148[uVar12 * 6 + 2] = iVar24 + iVar4;
                uVar18 = uVar18 + 4;
                iVar21 = iVar21 + iVar3;
                iVar22 = iVar22 + iVar3;
                iVar23 = iVar23 + iVar3;
                iVar24 = iVar24 + iVar3;
                iVar5 = iVar5 + iVar3;
                iVar16 = iVar16 + -4;
            } while (iVar16 != 0);
            in_x2 = *(arg1 + 0x38);
            puVar7 = &uStack_150;
            goto code_r0x000191755440;
        }
        noname_1._0_4_ = *(arg1 + 0xa4);
        *(arg1 + 0x88) = *(arg1 + 0xac);
        *(arg1 + 0x80) = *(arg1 + 0xa4);
        *(arg1 + 0x98) = *(arg1 + 0xbc);
        *(arg1 + 0x90) = *(arg1 + 0xb4);
        *(arg1 + 0xa0) = *(arg1 + 0xc4);
        *puVar20 = 0;
        in_x2 = *(puVar20 + 1);
        uVar1 = *(puVar20 + 1) + uVar15 + 5;
        *(arg1 + 0x18) = uVar1;
        if (uVar17 < uVar1 || iVar16 == 0) goto code_r0x000191754c5c;
        noname_1._0_4_ = func_0x0001980ec180(iVar16 + uVar15 + 5,*arg1 + *(arg1 + 0xd0));
        uVar6 = 0;
        uVar15 = *(arg1 + 200) << 1;
        if (0xf3ef < uVar15) {
            uVar15 = 0xf3f0;
        }
        *(arg1 + 0x60) = 0;
        *(arg1 + 0x50) = 0;
        *(arg1 + 0x70) = 0;
        *(arg1 + 0x40) = 0;
        *(arg1 + 200) = uVar15;
        *(arg1 + 0xcc) = uVar15;
        *(arg1 + 0xd0) = uVar9;
        *(arg1 + 0xd4) = uVar15 + uVar9;
        *(arg1 + 0xd8) = uVar9;
    }
    else {
code_r0x000191754c5c:
        uVar6 = 0xffffffff;
    }
    if (**0x1e02205c0 == iStack_70) {
        return uVar6;
    }
    auVar25 = func_0x0001980ec040(noname_1._0_4_,uVar6);
    puVar7 = auVar25._8_8_;
    arg1 = auVar25._0_8_;
code_r0x000191755440:
    if (uVar13 != 0) {
        iVar5 = func_0x000191755500(*(arg1 + 0x20),puVar7,*(arg1 + 0x28),in_x2,uVar13);
        if (iVar5 < 0) {
            uVar9 = *(arg1 + 0x18);
            uVar15 = uVar9 + uVar13;
            *(arg1 + 0x18) = uVar15;
            if (uVar15 <= *(arg1 + 0x1c) && *(arg1 + 0x10) != 0) {
                func_0x0001980ec180(*(arg1 + 0x10) + uVar9,in_x2,uVar13 & 0xffffffff);
            }
            uVar6 = 0;
        }
        else if (iVar5 == 0) {
            uVar6 = 2;
        }
        else {
            uVar9 = *(arg1 + 0x18);
            uVar15 = uVar9 + 1;
            *(arg1 + 0x18) = uVar15;
            if (uVar15 <= *(arg1 + 0x1c) && *(arg1 + 0x10) != 0) {
                *(*(arg1 + 0x10) + uVar9) = *in_x2;
            }
            uVar6 = 1;
        }
        return uVar6;
    }
    return 0;
}

