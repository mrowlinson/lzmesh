
ulong sym._PalEncoderFlush(int64_t arg1,int64_t arg2)

{
    uint16_t *puVar1;
    int iVar2;
    uchar *puVar3;
    uchar uVar4;
    uint16_t uVar5;
    int16_t iVar6;
    int16_t iVar7;
    int16_t iVar8;
    ulong uVar9;
    ulong *puVar10;
    uint32_t uVar11;
    uint32_t uVar12;
    ulong *puVar14;
    ulong *puVar13;
    uint32_t uVar15;
    uint32_t uVar16;
    uint32_t uVar17;
    uint32_t uVar18;
    char cVar19;
    uint32_t uVar20;
    int iVar21;
    int64_t iVar22;
    uint32_t *puVar23;
    uint32_t uVar24;
    int *piVar25;
    int64_t iVar26;
    int iVar27;
    uint64_t uVar28;
    uint32_t *puVar29;
    uint32_t uVar30;
    uint32_t uVar31;
    uint32_t uVar32;
    uint32_t uVar33;
    ulong uStack_150;
    uint32_t auStack_148 [54];
    int64_t iStack_70;
    
    uVar11 = arg2;
    iStack_70 = *_reloc.__stack_chk_guard;
    uVar20 = *(arg1 + 0xd8);
    if (uVar20 < uVar11) {
        *(arg1 + 0xa0) = 0;
        *(arg1 + 0x8c) = *(arg1 + 0x88);
        *(arg1 + 0x84) = *(arg1 + 0x80);
        *(arg1 + 0x90) = *(arg1 + 0x90);
        uVar24 = uVar11 - uVar20;
        if (uVar24 == 0) {
code_r0x0001dae0:
            *(arg1 + 0xd8) = uVar20 + 2;
            cVar19 = uVar24 * '@';
        }
        else {
            if (uVar24 == 1) {
                *(arg1 + 0xd8) = uVar20 + 1;
                uVar4 = *(*arg1 + uVar20);
                uVar20 = *(arg1 + 0x40);
                *(arg1 + 0x40) = uVar20 + 1;
                *(*(arg1 + 0x38) + uVar20) = uVar4;
                *(arg1 + 0xcc) = *(arg1 + 0xcc) + -1;
                uVar20 = *(arg1 + 0xd8);
                goto code_r0x0001dae0;
            }
            iVar22 = *arg1;
            puVar13 = iVar22 + uVar20;
            puVar10 = *(arg1 + 0x38) + *(arg1 + 0x40);
            if (*(arg1 + 8) < uVar11 + 0xf) {
                sym.imp.memcpy(puVar10,puVar13,uVar24);
            }
            else {
                do {
                    puVar14 = puVar13 + 2;
                    uVar9 = *puVar13;
                    puVar10[1] = puVar13[1];
                    *puVar10 = uVar9;
                    puVar10 = puVar10 + 2;
                    puVar13 = puVar14;
                } while (puVar14 < iVar22 + (arg2 & 0xffffffffU));
            }
            *(arg1 + 0x40) = *(arg1 + 0x40) + uVar24;
            *(arg1 + 0xcc) = *(arg1 + 0xcc) - uVar24;
            *(arg1 + 0xd8) = *(arg1 + 0xd8) + uVar24 + 2;
            uVar20 = uVar24 - 3;
            if (uVar24 < 3) {
                cVar19 = -0x80;
            }
            else {
                uVar24 = uVar20;
                if (0xfe < uVar20) {
                    uVar24 = 0xff;
                }
                uVar31 = *(arg1 + 0x50);
                *(arg1 + 0x50) = uVar31 + 1;
                *(*(arg1 + 0x48) + uVar31) = uVar24;
                *(arg1 + 0xcc) = *(arg1 + 0xcc) + -1;
                if (0xfe < uVar20) {
                    *(*(arg1 + 0x48) + *(arg1 + 0x50)) = uVar20;
                    *(arg1 + 0x50) = *(arg1 + 0x50) + 4;
                    *(arg1 + 0xcc) = *(arg1 + 0xcc) + -4;
                }
                cVar19 = -0x40;
            }
        }
        uVar20 = *(arg1 + 0x60);
        *(arg1 + 0x60) = uVar20 + 1;
        *(*(arg1 + 0x58) + uVar20) = cVar19;
        iVar27 = *(arg1 + 0xcc) + -1;
        *(arg1 + 0xcc) = iVar27;
        uVar20 = *(arg1 + 0x60);
        uVar24 = *(arg1 + 0x50);
        uVar31 = uVar20;
        if (uVar20 <= uVar24) {
            uVar31 = uVar24;
        }
        if (0x3fff < uVar31) {
            iVar27 = 0;
        }
        *(arg1 + 0xd4) = *(arg1 + 0xd8) + iVar27;
    }
    else {
        uVar24 = *(arg1 + 0x50);
        uVar20 = *(arg1 + 0x60);
    }
    if (uVar24 + *(arg1 + 0x40) + uVar20 + *(arg1 + 0x70) * 5 >> 4 < 0xf41) {
        iVar22 = *(arg1 + 0x10);
        uVar20 = *(arg1 + 0x18);
        uVar24 = *(arg1 + 0x1c);
        *(arg1 + 0x18) = uVar20 + 9;
        if (uVar20 + 9 <= uVar24 && iVar22 != 0) {
            puVar3 = iVar22 + uVar20;
            *puVar3 = 1;
            *(puVar3 + 1) = uVar11 - *(arg1 + 0xd0);
            auStack_148[0x28] = 0;
            auStack_148[0x29] = 0;
            auStack_148[0x26] = 0;
            auStack_148[0x27] = 0;
            auStack_148[0x2c] = 0;
            auStack_148[0x2d] = 0;
            auStack_148[0x2a] = 0;
            auStack_148[0x2b] = 0;
            auStack_148[0x20] = 0;
            auStack_148[0x21] = 0;
            auStack_148[0x1e] = 0;
            auStack_148[0x1f] = 0;
            auStack_148[0x24] = 0;
            auStack_148[0x25] = 0;
            auStack_148[0x22] = 0;
            auStack_148[0x23] = 0;
            auStack_148[0x18] = 0;
            auStack_148[0x19] = 0;
            auStack_148[0x16] = 0;
            auStack_148[0x17] = 0;
            auStack_148[0x1c] = 0;
            auStack_148[0x1d] = 0;
            auStack_148[0x1a] = 0;
            auStack_148[0x1b] = 0;
            auStack_148[0x10] = 0;
            auStack_148[0x11] = 0;
            auStack_148[0xe] = 0;
            auStack_148[0xf] = 0;
            auStack_148[0x14] = 0;
            auStack_148[0x15] = 0;
            auStack_148[0x12] = 0;
            auStack_148[0x13] = 0;
            auStack_148[8] = 0;
            auStack_148[9] = 0;
            auStack_148[6] = 0;
            auStack_148[7] = 0;
            auStack_148[0xc] = 0;
            auStack_148[0xd] = 0;
            auStack_148[10] = 0;
            auStack_148[0xb] = 0;
            auStack_148[0] = 0;
            auStack_148[1] = 0;
            uStack_150 = 0;
            auStack_148[4] = 0;
            auStack_148[5] = 0;
            auStack_148[2] = 0;
            auStack_148[3] = 0;
            if (*(arg1 + 0x30) < 0x100) {
code_r0x0001dbf8:
                *(arg1 + 0x88) = *(arg1 + 0xac);
                *(arg1 + 0x80) = *(arg1 + 0xa4);
                *(arg1 + 0x98) = *(arg1 + 0xbc);
                *(arg1 + 0x90) = *(arg1 + 0xb4);
                *(arg1 + 0xa0) = *(arg1 + 0xc4);
                *puVar3 = 0;
                uVar31 = *(puVar3 + 1) + uVar20 + 5;
                *(arg1 + 0x18) = uVar31;
                uVar9 = 0xffffffff;
                if ((uVar24 < uVar31) || (iVar22 == 0)) goto code_r0x0001db80;
                sym.imp.memcpy(iVar22 + uVar20 + 5,*arg1 + *(arg1 + 0xd0));
            }
            else {
                iVar21 = 0;
                iVar22 = 0;
                iVar27 = 0;
                uVar24 = *(arg1 + 0x30) - 0x20 >> 3;
                do {
                    *(auStack_148 + iVar22) = iVar21;
                    *(auStack_148 + iVar22 + 4) = iVar27;
                    iVar2 = (uVar24 - 0x10) + iVar27;
                    iVar27 = iVar27 + uVar24;
                    *(auStack_148 + iVar22 + 8) = iVar2;
                    iVar22 = iVar22 + 0x18;
                    iVar21 = iVar21 + uVar24 * 8;
                } while (iVar22 != 0xc0);
                uVar5 = sym._PalEncoderAppendStream(arg1,&uStack_150,*(arg1 + 0x38));
                iVar6 = sym._PalEncoderAppendStream(arg1,&uStack_150,*(arg1 + 0x58),*(arg1 + 0x60));
                iVar7 = sym._PalEncoderAppendStream(arg1,&uStack_150,*(arg1 + 0x48),*(arg1 + 0x50));
                iVar8 = sym._PalEncoderAppendStream(arg1,&uStack_150,*(arg1 + 0x68),*(arg1 + 0x70));
                iVar22 = *(arg1 + 0x78);
                uVar24 = *(arg1 + 0x70);
                if (uVar24 < 8) {
                    uVar31 = 0;
                }
                else {
                    uVar28 = 0;
                    iVar26 = *(arg1 + 0x28);
                    uVar30 = auStack_148[0];
                    uVar12 = auStack_148[6];
                    uVar15 = auStack_148[0xc];
                    uVar16 = auStack_148[0x12];
                    uVar17 = auStack_148[0x18];
                    uVar18 = auStack_148[0x1e];
                    uVar32 = auStack_148[0x24];
                    uVar33 = auStack_148[0x2a];
                    do {
                        uVar31 = *(iVar22 + uVar28 * 4);
                        *(iVar26 + (uVar30 >> 3)) =
                             (uVar31 << (uVar30 & 7)) + (*(iVar26 + (uVar30 >> 3)) & (-1 << (uVar30 & 7) ^ 0xffffffffU))
                        ;
                        uVar30 = uVar30 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0] = uVar30;
                        uVar31 = *(iVar22 + 4 + uVar28 * 4);
                        *(iVar26 + (uVar12 >> 3)) =
                             (uVar31 << (uVar12 & 7)) + (*(iVar26 + (uVar12 >> 3)) & (-1 << (uVar12 & 7) ^ 0xffffffffU))
                        ;
                        uVar12 = uVar12 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[6] = uVar12;
                        uVar31 = *(iVar22 + 8 + uVar28 * 4);
                        *(iVar26 + (uVar15 >> 3)) =
                             (uVar31 << (uVar15 & 7)) + (*(iVar26 + (uVar15 >> 3)) & (-1 << (uVar15 & 7) ^ 0xffffffffU))
                        ;
                        uVar15 = uVar15 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0xc] = uVar15;
                        uVar31 = *(iVar22 + 0xc + uVar28 * 4);
                        *(iVar26 + (uVar16 >> 3)) =
                             (uVar31 << (uVar16 & 7)) + (*(iVar26 + (uVar16 >> 3)) & (-1 << (uVar16 & 7) ^ 0xffffffffU))
                        ;
                        uVar16 = uVar16 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0x12] = uVar16;
                        uVar31 = *(iVar22 + 0x10 + uVar28 * 4);
                        *(iVar26 + (uVar17 >> 3)) =
                             (uVar31 << (uVar17 & 7)) + (*(iVar26 + (uVar17 >> 3)) & (-1 << (uVar17 & 7) ^ 0xffffffffU))
                        ;
                        uVar17 = uVar17 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0x18] = uVar17;
                        uVar31 = *(iVar22 + 0x14 + uVar28 * 4);
                        *(iVar26 + (uVar18 >> 3)) =
                             (uVar31 << (uVar18 & 7)) + (*(iVar26 + (uVar18 >> 3)) & (-1 << (uVar18 & 7) ^ 0xffffffffU))
                        ;
                        uVar18 = uVar18 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0x1e] = uVar18;
                        uVar31 = *(iVar22 + 0x18 + uVar28 * 4);
                        *(iVar26 + (uVar32 >> 3)) =
                             (uVar31 << (uVar32 & 7)) + (*(iVar26 + (uVar32 >> 3)) & (-1 << (uVar32 & 7) ^ 0xffffffffU))
                        ;
                        uVar32 = uVar32 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0x24] = uVar32;
                        uVar31 = *(iVar22 + 0x1c + uVar28 * 4);
                        *(iVar26 + (uVar33 >> 3)) =
                             (uVar31 << (uVar33 & 7)) + (*(iVar26 + (uVar33 >> 3)) & (-1 << (uVar33 & 7) ^ 0xffffffffU))
                        ;
                        uVar33 = uVar33 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        auStack_148[0x2a] = uVar33;
                        iVar27 = uVar28;
                        uVar31 = iVar27 + 8;
                        uVar28 = uVar31;
                    } while (iVar27 + 0x10U <= uVar24);
                }
                uVar28 = uVar24 - uVar31;
                if (uVar31 <= uVar24 && uVar24 - uVar31 != 0) {
                    iVar26 = *(arg1 + 0x28);
                    puVar23 = iVar22 + uVar31 * 4;
                    puVar29 = &uStack_150 | 8;
                    do {
                        uVar31 = *puVar23;
                        uVar24 = *puVar29;
                        *(iVar26 + (uVar24 >> 3)) =
                             (uVar31 << (uVar24 & 7)) + (*(iVar26 + (uVar24 >> 3)) & (-1 << (uVar24 & 7) ^ 0xffffffffU))
                        ;
                        *puVar29 = uVar24 + (0x1fU - LZCOUNT(uVar31) & 0xff);
                        uVar28 = uVar28 - 1;
                        puVar23 = puVar23 + 1;
                        puVar29 = puVar29 + 6;
                    } while (uVar28 != 0);
                }
                iVar27 = 0;
                uVar31 = *(arg1 + 0x18);
                uVar30 = uVar31 - uVar20;
                *(puVar3 + 5) = uVar30;
                piVar25 = &uStack_150 | 0xc;
                iVar22 = 8;
                do {
                    iVar27 = piVar25[-1] + iVar27 + *piVar25 * -8;
                    piVar25 = piVar25 + 6;
                    iVar22 = iVar22 + -1;
                } while (iVar22 != 0);
                if (iVar27 != 0) {
                    iVar22 = 0;
                    uVar24 = 0;
                    iVar26 = *(arg1 + 0x28);
                    puVar23 = auStack_148 + 2;
                    do {
                        uVar31 = puVar23[-2] + 7 >> 3;
                        uVar30 = uVar31 - puVar23[-1];
                        if ((uVar31 < puVar23[-1]) || (*puVar23 < uVar31)) goto code_r0x0001db7c;
                        *(auStack_148 + iVar22 + 0xb8) = uVar30;
                        uVar24 = uVar30 | uVar24;
                        puVar23 = puVar23 + 6;
                        iVar22 = iVar22 + 4;
                    } while (iVar22 != 0x20);
                    if (uVar24 != 0) {
                        iVar22 = 0;
                        uVar31 = 0;
                        puVar23 = &uStack_150 | 0xc;
                        do {
                            if (uVar31 < *puVar23) {
                                iVar27 = *(auStack_148 + iVar22 + 0xb8);
                                sym.imp.memmove(iVar26 + uVar31,iVar26 + *puVar23,iVar27);
                            }
                            else {
                                iVar27 = *(auStack_148 + iVar22 + 0xb8);
                            }
                            uVar31 = iVar27 + uVar31;
                            iVar22 = iVar22 + 4;
                            puVar23 = puVar23 + 6;
                        } while (iVar22 != 0x20);
                        iVar22 = 0;
                        iVar27 = 0x20 - LZCOUNT(uVar24);
                        uVar24 = uVar31 * 8;
                        do {
                            *(iVar26 + (uVar24 >> 3)) =
                                 (*(iVar26 + (uVar24 >> 3)) & (-1 << (uVar24 & 7) ^ 0xffffffffU)) +
                                 (*(auStack_148 + iVar22 + 0xb8) << (uVar24 & 7));
                            uVar24 = uVar24 + iVar27;
                            iVar22 = iVar22 + 4;
                        } while (iVar22 != 0x1c);
                        uVar24 = iVar27 * 7 + 0xcU >> 3;
                        if (uVar24 < 5) {
                            uVar24 = 4;
                        }
                        iVar21 = uVar31 + uVar24;
                        *(iVar26 + (iVar21 - 1U)) = *(iVar26 + (iVar21 - 1U)) | iVar27 * '\b';
                        if (iVar21 != 0) {
                            iVar22 = *(arg1 + 0x10);
                            uVar30 = *(arg1 + 0x18);
                            uVar24 = *(arg1 + 0x1c);
                            uVar31 = uVar30 + iVar21;
                            *(arg1 + 0x18) = uVar31;
                            if ((uVar24 < uVar31) || (iVar22 == 0)) goto code_r0x0001dbf8;
                            sym.imp.memcpy(iVar22 + uVar30,*(arg1 + 0x28));
                            uVar31 = *(arg1 + 0x18);
                            uVar30 = uVar31 - uVar20;
                            goto code_r0x0001e1e0;
                        }
                    }
                    goto code_r0x0001db7c;
                }
code_r0x0001e1e0:
                *(puVar3 + 7) = uVar30;
                iVar22 = *(arg1 + 0x10);
                *(arg1 + 0x18) = uVar31 + 10;
                uVar24 = *(arg1 + 0x1c);
                if ((uVar24 < uVar31 + 10 || iVar22 == 0) || (*(puVar3 + 1) <= (uVar30 & 0xffff)))
                goto code_r0x0001dbf8;
                puVar1 = iVar22 + uVar31;
                *puVar1 = uVar5 | iVar6 << 3 | iVar7 << 6 | iVar8 << 9;
                puVar1[1] = *(arg1 + 0x60);
                puVar1[2] = *(arg1 + 0x50);
                puVar1[3] = *(arg1 + 0x40);
                puVar1[4] = *(arg1 + 0x70);
                *(arg1 + 0xbc) = *(arg1 + 0x98);
                *(arg1 + 0xb4) = *(arg1 + 0x90);
                *(arg1 + 0xc4) = *(arg1 + 0xa0);
                *(arg1 + 0xac) = *(arg1 + 0x88);
                *(arg1 + 0xa4) = *(arg1 + 0x80);
            }
            uVar9 = 0;
            uVar20 = *(arg1 + 200) << 1;
            if (0xf3ef < uVar20) {
                uVar20 = 0xf3f0;
            }
            *(arg1 + 0x60) = 0;
            *(arg1 + 0x50) = 0;
            *(arg1 + 0x70) = 0;
            *(arg1 + 0x40) = 0;
            *(arg1 + 200) = uVar20;
            *(arg1 + 0xcc) = uVar20;
            *(arg1 + 0xd0) = uVar11;
            *(arg1 + 0xd4) = uVar20 + uVar11;
            *(arg1 + 0xd8) = uVar11;
            goto code_r0x0001db80;
        }
    }
code_r0x0001db7c:
    uVar9 = 0xffffffff;
code_r0x0001db80:
    if (*_reloc.__stack_chk_guard == iStack_70) {
        return uVar9;
    }
    //WARNING: Subroutine does not return
    sym.imp.__stack_chk_fail();
}

