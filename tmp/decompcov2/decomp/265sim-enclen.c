
ulong sym._HuffmanBufferEncodeWithLenghts
                (int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6,int64_t arg7,
                int64_t arg8)

{
    uint32_t uVar1;
    int64_t iVar2;
    int64_t iVar3;
    int64_t iVar4;
    int64_t iVar5;
    int64_t iVar6;
    int64_t iVar7;
    uint32_t uVar8;
    uint32_t uVar9;
    uint32_t uVar10;
    uint32_t uVar11;
    uint8_t uVar12;
    uint16_t uVar13;
    uint16_t uVar14;
    uint16_t uVar15;
    uint16_t uVar16;
    uint16_t uVar17;
    bool bVar18;
    ulong uVar19;
    uint32_t uVar20;
    uint32_t uVar21;
    uint32_t uVar22;
    uint64_t uVar23;
    int iVar24;
    uint64_t uVar25;
    uint32_t uVar26;
    uint64_t uVar27;
    uint64_t *puVar28;
    int64_t iVar29;
    uint64_t uVar30;
    uint8_t *puVar31;
    int64_t iVar32;
    uint64_t uVar33;
    uint32_t uVar34;
    uint32_t uVar35;
    uint32_t uVar36;
    uint32_t uVar37;
    uint32_t uVar38;
    ulong uStack_80;
    ulong uStack_78;
    ulong uStack_70;
    int64_t iStack_68;
    
    iStack_68 = *_reloc.__stack_chk_guard;
    uVar23 = &uStack_80 | 2;
    uVar25 = arg7 & 0xffffffff;
    uStack_80 = 0;
    uStack_78 = 0;
    uStack_70 = 0;
    uVar27 = 8;
    puVar28 = arg6;
    do {
        uVar30 = *puVar28;
        if (uVar30 != 0) {
            *(uVar23 + (uVar30 & 0xff) * 2) = *(uVar23 + (uVar30 & 0xff) * 2) + 1;
            uVar33 = uVar30 >> 8 & 0xff;
            *(uVar23 + uVar33 * 2) = *(uVar23 + uVar33 * 2) + 1;
            uVar33 = uVar30 >> 0x10 & 0xff;
            *(uVar23 + uVar33 * 2) = *(uVar23 + uVar33 * 2) + 1;
            uVar33 = uVar30 >> 0x18 & 0xff;
            *(uVar23 + uVar33 * 2) = *(uVar23 + uVar33 * 2) + 1;
            uVar33 = uVar30 >> 0x20 & 0xff;
            *(uVar23 + uVar33 * 2) = *(uVar23 + uVar33 * 2) + 1;
            uVar33 = uVar30 >> 0x28 & 0xff;
            *(uVar23 + uVar33 * 2) = *(uVar23 + uVar33 * 2) + 1;
            uVar33 = uVar30 >> 0x30 & 0xff;
            *(uVar23 + uVar33 * 2) = *(uVar23 + uVar33 * 2) + 1;
            uVar30 = uVar30 >> 0x37 & 0x1fe;
            *(uVar23 + uVar30) = *(uVar23 + uVar30) + 1;
        }
        uVar27 = uVar27 + 8;
        puVar28 = puVar28 + 1;
    } while (uVar27 <= uVar25);
    uVar26 = arg7 & 0x1f8;
    if (uVar26 != arg7) {
        iVar29 = uVar25 - uVar26;
        puVar31 = arg6 + uVar26;
        do {
            *(uVar23 + *puVar31 * 2) = *(uVar23 + *puVar31 * 2) + 1;
            iVar29 = iVar29 + -1;
            puVar31 = puVar31 + 1;
        } while (iVar29 != 0);
    }
    iVar29 = arg1 + 0x200;
    uStack_80._4_2_ = 0;
    iVar32 = 6;
    do {
        uStack_80._4_2_ = *(&uStack_80 + iVar32) + uStack_80._4_2_;
        *(&uStack_80 + iVar32) = uStack_80._4_2_;
        iVar32 = iVar32 + 2;
    } while (iVar32 != 0x18);
    uStack_80 = uStack_70._6_2_;
    if (uStack_70._6_2_ != 0) {
        uVar27 = 0;
        do {
            uVar13 = *(&uStack_80 + *(arg6 + uVar27) * 2);
            *(&uStack_80 + *(arg6 + uVar27) * 2) = uVar13 + 1;
            *(arg1 + 0x400 + uVar13) = uVar27;
            uVar27 = uVar27 + 1;
        } while (uVar25 != uVar27);
        uVar27 = *(arg6 + *(arg1 + 0x400 + (uStack_70 >> 0x20 & 0xffff) + -1));
        if (uVar27 != 0) {
            uVar25 = 0;
            uVar26 = 0;
            uVar23 = 1;
            do {
                uVar30 = *(&uStack_80 + uVar23 * 2);
                if (uVar25 < uVar30) {
                    iVar32 = uVar30 - uVar25;
                    puVar31 = arg1 + 0x400 + uVar25;
                    do {
                        uVar21 = (uVar26 & 0xaaaaaaaa) >> 1 | (uVar26 & 0x55555555) << 1;
                        uVar21 = (uVar21 & 0xcccccccc) >> 2 | (uVar21 & 0x33333333) << 2;
                        uVar21 = (uVar21 & 0xf0f0f0f0) >> 4 | (uVar21 & 0xf0f0f0f) << 4;
                        *(iVar29 + *puVar31 * 2) = uVar23 * 0x1000 + (uVar21 >> 8 & 0xff | (uVar21 & 0xff00ff) << 8);
                        uVar26 = uVar26 + (1 << (0x10U - uVar23 & 0x1f));
                        iVar32 = iVar32 + -1;
                        puVar31 = puVar31 + 1;
                    } while (iVar32 != 0);
                    uVar25 = uVar30;
                }
                bVar18 = uVar23 != uVar27;
                uVar23 = uVar23 + 1;
            } while (bVar18);
            if (uVar26 == 0x10000) {
                uVar26 = ((arg5 & 0xffffffffU) / 0x28) * 0x28;
                if (uVar26 == 0) {
                    uVar27 = 0;
                }
                else {
                    uVar27 = 0;
                    iVar32 = arg4 + 1;
                    iVar2 = arg4 + 2;
                    iVar3 = arg4 + 3;
                    uVar21 = *(arg2 + 8);
                    uVar20 = *(arg2 + 0x20);
                    iVar4 = arg4 + 4;
                    iVar5 = arg4 + 5;
                    uVar34 = *(arg2 + 0x38);
                    iVar6 = arg4 + 6;
                    iVar7 = arg4 + 7;
                    uVar35 = *(arg2 + 0x50);
                    uVar38 = *(arg2 + 0x68);
                    uVar37 = *(arg2 + 0x80);
                    uVar36 = *(arg2 + 0x98);
                    uVar22 = *(arg2 + 0xb0);
                    do {
                        uVar13 = *(iVar29 + *(arg4 + uVar27) * 2);
                        uVar14 = *(iVar29 + *(iVar32 + uVar27) * 2);
                        *(arg3 + (uVar21 >> 3)) =
                             (uVar13 << (uVar21 & 7)) + (*(arg3 + (uVar21 >> 3)) & (-1 << (uVar21 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar2 + uVar27);
                        *(arg3 + (uVar20 >> 3)) =
                             (uVar14 << (uVar20 & 7)) + (*(arg3 + (uVar20 >> 3)) & (-1 << (uVar20 & 7) ^ 0xffffffffU));
                        uVar15 = *(iVar29 + uVar12 * 2);
                        uVar16 = *(iVar29 + *(iVar3 + uVar27) * 2);
                        *(arg3 + (uVar34 >> 3)) =
                             (uVar15 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar4 + uVar27);
                        *(arg3 + (uVar35 >> 3)) =
                             (uVar16 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                        uVar17 = *(iVar29 + uVar12 * 2);
                        uVar21 = uVar21 + (uVar13 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar5 + uVar27) * 2);
                        *(arg3 + (uVar38 >> 3)) =
                             (uVar17 << (uVar38 & 7)) + (*(arg3 + (uVar38 >> 3)) & (-1 << (uVar38 & 7) ^ 0xffffffffU));
                        uVar20 = uVar20 + (uVar14 >> 0xc);
                        uVar34 = uVar34 + (uVar15 >> 0xc);
                        uVar35 = uVar35 + (uVar16 >> 0xc);
                        uVar14 = *(iVar29 + *(iVar6 + uVar27) * 2);
                        *(arg3 + (uVar37 >> 3)) =
                             (uVar13 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                        uVar38 = uVar38 + (uVar17 >> 0xc);
                        uVar37 = uVar37 + (uVar13 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar7 + uVar27) * 2);
                        *(arg3 + (uVar36 >> 3)) =
                             (uVar14 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                        uVar36 = uVar36 + (uVar14 >> 0xc);
                        iVar24 = uVar27;
                        uVar1 = iVar24 + 8;
                        *(arg3 + (uVar22 >> 3)) =
                             (uVar13 << (uVar22 & 7)) + (*(arg3 + (uVar22 >> 3)) & (-1 << (uVar22 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + *(arg4 + uVar1) * 2);
                        uVar22 = uVar22 + (uVar13 >> 0xc);
                        uVar8 = uVar21 + (uVar14 >> 0xc);
                        uVar12 = *(iVar32 + uVar1);
                        *(arg3 + (uVar21 >> 3)) =
                             (uVar14 << (uVar21 & 7)) + (*(arg3 + (uVar21 >> 3)) & (-1 << (uVar21 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        *(arg3 + (uVar20 >> 3)) =
                             (uVar13 << (uVar20 & 7)) + (*(arg3 + (uVar20 >> 3)) & (-1 << (uVar20 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + *(iVar2 + uVar1) * 2);
                        uVar20 = uVar20 + (uVar13 >> 0xc);
                        uVar9 = uVar34 + (uVar14 >> 0xc);
                        uVar12 = *(iVar3 + uVar1);
                        *(arg3 + (uVar34 >> 3)) =
                             (uVar14 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        *(arg3 + (uVar35 >> 3)) =
                             (uVar13 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + *(iVar4 + uVar1) * 2);
                        uVar35 = uVar35 + (uVar13 >> 0xc);
                        uVar10 = uVar38 + (uVar14 >> 0xc);
                        uVar12 = *(iVar5 + uVar1);
                        *(arg3 + (uVar38 >> 3)) =
                             (uVar14 << (uVar38 & 7)) + (*(arg3 + (uVar38 >> 3)) & (-1 << (uVar38 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        *(arg3 + (uVar37 >> 3)) =
                             (uVar13 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + *(iVar6 + uVar1) * 2);
                        uVar37 = uVar37 + (uVar13 >> 0xc);
                        uVar11 = uVar36 + (uVar14 >> 0xc);
                        uVar12 = *(iVar7 + uVar1);
                        *(arg3 + (uVar36 >> 3)) =
                             (uVar14 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        uVar1 = uVar22 + (uVar13 >> 0xc);
                        uVar21 = iVar24 + 0x10;
                        uVar14 = *(iVar29 + *(arg4 + uVar21) * 2);
                        *(arg3 + (uVar22 >> 3)) =
                             (uVar13 << (uVar22 & 7)) + (*(arg3 + (uVar22 >> 3)) & (-1 << (uVar22 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar32 + uVar21);
                        *(arg3 + (uVar8 >> 3)) =
                             (uVar14 << (uVar8 & 7)) + (*(arg3 + (uVar8 >> 3)) & (-1 << (uVar8 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        uVar8 = uVar8 + (uVar14 >> 0xc);
                        uVar34 = uVar20 + (uVar13 >> 0xc);
                        uVar14 = *(iVar29 + *(iVar2 + uVar21) * 2);
                        *(arg3 + (uVar20 >> 3)) =
                             (uVar13 << (uVar20 & 7)) + (*(arg3 + (uVar20 >> 3)) & (-1 << (uVar20 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar3 + uVar21);
                        *(arg3 + (uVar9 >> 3)) =
                             (uVar14 << (uVar9 & 7)) + (*(arg3 + (uVar9 >> 3)) & (-1 << (uVar9 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        uVar9 = uVar9 + (uVar14 >> 0xc);
                        uVar36 = uVar35 + (uVar13 >> 0xc);
                        uVar14 = *(iVar29 + *(iVar4 + uVar21) * 2);
                        *(arg3 + (uVar35 >> 3)) =
                             (uVar13 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar5 + uVar21);
                        *(arg3 + (uVar10 >> 3)) =
                             (uVar14 << (uVar10 & 7)) + (*(arg3 + (uVar10 >> 3)) & (-1 << (uVar10 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        uVar10 = uVar10 + (uVar14 >> 0xc);
                        uVar22 = uVar37 + (uVar13 >> 0xc);
                        uVar14 = *(iVar29 + *(iVar6 + uVar21) * 2);
                        *(arg3 + (uVar37 >> 3)) =
                             (uVar13 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar7 + uVar21);
                        *(arg3 + (uVar11 >> 3)) =
                             (uVar14 << (uVar11 & 7)) + (*(arg3 + (uVar11 >> 3)) & (-1 << (uVar11 & 7) ^ 0xffffffffU));
                        uVar13 = *(iVar29 + uVar12 * 2);
                        uVar11 = uVar11 + (uVar14 >> 0xc);
                        uVar21 = iVar24 + 0x18;
                        uVar14 = *(iVar29 + *(arg4 + uVar21) * 2);
                        *(arg3 + (uVar1 >> 3)) =
                             (uVar13 << (uVar1 & 7)) + (*(arg3 + (uVar1 >> 3)) & (-1 << (uVar1 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar32 + uVar21);
                        *(arg3 + (uVar8 >> 3)) =
                             (uVar14 << (uVar8 & 7)) + (*(arg3 + (uVar8 >> 3)) & (-1 << (uVar8 & 7) ^ 0xffffffffU));
                        uVar15 = *(iVar29 + uVar12 * 2);
                        uVar1 = uVar1 + (uVar13 >> 0xc);
                        uVar8 = uVar8 + (uVar14 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar2 + uVar21) * 2);
                        *(arg3 + (uVar34 >> 3)) =
                             (uVar15 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar3 + uVar21);
                        *(arg3 + (uVar9 >> 3)) =
                             (uVar13 << (uVar9 & 7)) + (*(arg3 + (uVar9 >> 3)) & (-1 << (uVar9 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + uVar12 * 2);
                        uVar34 = uVar34 + (uVar15 >> 0xc);
                        uVar9 = uVar9 + (uVar13 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar4 + uVar21) * 2);
                        *(arg3 + (uVar36 >> 3)) =
                             (uVar14 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar5 + uVar21);
                        *(arg3 + (uVar10 >> 3)) =
                             (uVar13 << (uVar10 & 7)) + (*(arg3 + (uVar10 >> 3)) & (-1 << (uVar10 & 7) ^ 0xffffffffU));
                        uVar15 = *(iVar29 + uVar12 * 2);
                        uVar36 = uVar36 + (uVar14 >> 0xc);
                        uVar10 = uVar10 + (uVar13 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar6 + uVar21) * 2);
                        *(arg3 + (uVar22 >> 3)) =
                             (uVar15 << (uVar22 & 7)) + (*(arg3 + (uVar22 >> 3)) & (-1 << (uVar22 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar7 + uVar21);
                        *(arg3 + (uVar11 >> 3)) =
                             (uVar13 << (uVar11 & 7)) + (*(arg3 + (uVar11 >> 3)) & (-1 << (uVar11 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + uVar12 * 2);
                        uVar22 = uVar22 + (uVar15 >> 0xc);
                        uVar38 = iVar24 + 0x20;
                        uVar15 = *(iVar29 + *(arg4 + uVar38) * 2);
                        *(arg3 + (uVar1 >> 3)) =
                             (uVar14 << (uVar1 & 7)) + (*(arg3 + (uVar1 >> 3)) & (-1 << (uVar1 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar32 + uVar38);
                        *(arg3 + (uVar8 >> 3)) =
                             (uVar15 << (uVar8 & 7)) + (*(arg3 + (uVar8 >> 3)) & (-1 << (uVar8 & 7) ^ 0xffffffffU));
                        uVar16 = *(iVar29 + uVar12 * 2);
                        uVar11 = uVar11 + (uVar13 >> 0xc);
                        uVar1 = uVar1 + (uVar14 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar2 + uVar38) * 2);
                        *(arg3 + (uVar34 >> 3)) =
                             (uVar16 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar3 + uVar38);
                        *(arg3 + (uVar9 >> 3)) =
                             (uVar13 << (uVar9 & 7)) + (*(arg3 + (uVar9 >> 3)) & (-1 << (uVar9 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + uVar12 * 2);
                        uVar21 = uVar8 + (uVar15 >> 0xc);
                        uVar20 = uVar34 + (uVar16 >> 0xc);
                        uVar15 = *(iVar29 + *(iVar4 + uVar38) * 2);
                        *(arg3 + (uVar36 >> 3)) =
                             (uVar14 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar5 + uVar38);
                        *(arg3 + (uVar10 >> 3)) =
                             (uVar15 << (uVar10 & 7)) + (*(arg3 + (uVar10 >> 3)) & (-1 << (uVar10 & 7) ^ 0xffffffffU));
                        uVar16 = *(iVar29 + uVar12 * 2);
                        uVar34 = uVar9 + (uVar13 >> 0xc);
                        uVar35 = uVar36 + (uVar14 >> 0xc);
                        uVar13 = *(iVar29 + *(iVar6 + uVar38) * 2);
                        *(arg3 + (uVar22 >> 3)) =
                             (uVar16 << (uVar22 & 7)) + (*(arg3 + (uVar22 >> 3)) & (-1 << (uVar22 & 7) ^ 0xffffffffU));
                        uVar12 = *(iVar7 + uVar38);
                        *(arg3 + (uVar11 >> 3)) =
                             (uVar13 << (uVar11 & 7)) + (*(arg3 + (uVar11 >> 3)) & (-1 << (uVar11 & 7) ^ 0xffffffffU));
                        uVar14 = *(iVar29 + uVar12 * 2);
                        uVar38 = uVar10 + (uVar15 >> 0xc);
                        uVar37 = uVar22 + (uVar16 >> 0xc);
                        uVar36 = uVar11 + (uVar13 >> 0xc);
                        *(arg3 + (uVar1 >> 3)) =
                             (uVar14 << (uVar1 & 7)) + (*(arg3 + (uVar1 >> 3)) & (-1 << (uVar1 & 7) ^ 0xffffffffU));
                        uVar22 = uVar1 + (uVar14 >> 0xc);
                        uVar27 = iVar24 + 0x28U;
                    } while (iVar24 + 0x28U < uVar26);
                    *(arg2 + 8) = uVar21;
                    *(arg2 + 0x20) = uVar20;
                    *(arg2 + 0x38) = uVar34;
                    *(arg2 + 0x50) = uVar35;
                    *(arg2 + 0x68) = uVar38;
                    *(arg2 + 0x80) = uVar37;
                    *(arg2 + 0x98) = uVar36;
                    *(arg2 + 0xb0) = uVar22;
                }
                if (uVar27 < arg5) {
                    do {
                        iVar32 = 8;
                        uVar23 = uVar27;
                        do {
                            if ((arg5 & 0xffffffffU) <= uVar23) break;
                            uVar13 = *(iVar29 + *(arg4 + uVar23) * 2);
                            uVar26 = *(arg2 + iVar32);
                            *(arg3 + (uVar26 >> 3)) =
                                 (uVar13 << (uVar26 & 7)) +
                                 (*(arg3 + (uVar26 >> 3)) & (-1 << (uVar26 & 7) ^ 0xffffffffU));
                            *(arg2 + iVar32) = uVar26 + (uVar13 >> 0xc);
                            uVar23 = uVar23 + 1;
                            iVar32 = iVar32 + 0x18;
                        } while (iVar32 != 200);
                        uVar26 = uVar27 + 8;
                        uVar27 = uVar26;
                    } while (uVar26 < arg5);
                }
                uVar19 = 0;
                goto code_r0x0001f034;
            }
        }
    }
    uVar19 = 0xffffffff;
code_r0x0001f034:
    if (*_reloc.__stack_chk_guard == iStack_68) {
        return uVar19;
    }
    //WARNING: Subroutine does not return
    sym.imp.__stack_chk_fail();
}

