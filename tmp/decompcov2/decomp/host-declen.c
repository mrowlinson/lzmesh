
int64_t fcn.191756e00(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6,int64_t arg7,
                     int64_t arg8)

{
    uint *puVar1;
    uint32_t *puVar2;
    uint8_t uVar3;
    uint16_t uVar4;
    uint16_t uVar5;
    uint16_t uVar6;
    uint16_t uVar7;
    uint16_t uVar8;
    uint16_t uVar9;
    uint16_t uVar10;
    uint16_t uVar11;
    uint32_t uVar12;
    uint64_t uVar13;
    uint64_t uVar14;
    int16_t iVar15;
    uint64_t uVar16;
    uint64_t uVar17;
    uint64_t uVar18;
    int64_t iVar19;
    int64_t iVar20;
    int64_t iVar21;
    uint64_t unaff_x19;
    uint *puVar22;
    uchar *unaff_x20;
    uchar *puVar23;
    uint64_t uVar24;
    uint32_t uVar25;
    uint64_t unaff_x24;
    uint32_t uVar26;
    uchar *unaff_x26;
    uint64_t unaff_x27;
    uint64_t unaff_x28;
    uint64_t uVar27;
    uchar auVar28 [16];
    uint *puStack_1c0;
    uint64_t uStack_1b8;
    uint64_t uStack_1b0;
    uint64_t uStack_1a8;
    uchar *puStack_1a0;
    uint64_t uStack_198;
    uint64_t uStack_190;
    int64_t iStack_188;
    int64_t iStack_180;
    uint64_t uStack_178;
    uchar *puStack_170;
    uint64_t uStack_168;
    uchar *puStack_160;
    ulong uStack_158;
    int64_t iStack_148;
    uint32_t uStack_13c;
    int64_t iStack_138;
    uint32_t uStack_12c;
    uint64_t uStack_128;
    uint64_t uStack_120;
    uchar *puStack_118;
    uint64_t uStack_110;
    ulong uStack_108;
    uint64_t uStack_100;
    ulong uStack_f8;
    uint64_t uStack_f0;
    ulong uStack_e8;
    uint64_t uStack_e0;
    ulong uStack_d8;
    uint64_t uStack_d0;
    ulong uStack_c8;
    uint64_t uStack_c0;
    uint64_t uStack_b8;
    uint64_t uStack_b0;
    uint64_t uStack_a8;
    uchar *puStack_a0;
    ulong uStack_98;
    uint uStack_88;
    int16_t iStack_84;
    int16_t aiStack_82 [5];
    int64_t var_78h;
    int64_t iStack_70;
    int64_t var_68h;
    
    uVar16 = 0;
    iStack_70 = **0x1e02205c0;
    uStack_c8 = *(arg2 + 0x48);
    uStack_d0 = *(arg2 + 0x40);
    uStack_b8 = *(arg2 + 0x58);
    uStack_c0 = *(arg2 + 0x50);
    uStack_a8 = *(arg2 + 0x68);
    uStack_b0 = *(arg2 + 0x60);
    uStack_98 = *(arg2 + 0x78);
    puStack_a0 = *(arg2 + 0x70);
    uStack_108 = *(arg2 + 8);
    uStack_110 = *arg2;
    uStack_f8 = *(arg2 + 0x18);
    uStack_100 = *(arg2 + 0x10);
    uStack_e8 = *(arg2 + 0x28);
    uStack_f0 = *(arg2 + 0x20);
    uStack_d8 = *(arg2 + 0x38);
    uStack_e0 = *(arg2 + 0x30);
    uVar14 = arg8 & 0xffffffff;
    _uStack_88 = 0;
    aiStack_82[1] = 0;
    aiStack_82[2] = 0;
    aiStack_82[3] = 0;
    aiStack_82[4] = 0;
    var_78h = 0;
    uVar18 = 8;
    do {
        if (*(arg7 + uVar16) != 0) {
            iVar21 = (*(arg7 + uVar16) & 0xff) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 1)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 2)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 3)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 4)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 5)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 6)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
            iVar21 = *(arg7 + (uVar16 | 7)) * 2;
            *(&stack0xffffffffffffff7a + iVar21) = *(&stack0xffffffffffffff7a + iVar21) + 1;
        }
        uVar18 = uVar18 + 8;
        uVar16 = uVar16 + 8;
    } while (uVar18 <= uVar14);
    uVar18 = arg1 + 0x910;
    iVar21 = ((arg8 & 0x1f8) - 8) + 8;
    if (iVar21 < arg8) {
        iVar19 = uVar14 - iVar21;
        do {
            iVar20 = *(arg7 + iVar21) * 2;
            *(&stack0xffffffffffffff7a + iVar20) = *(&stack0xffffffffffffff7a + iVar20) + 1;
            iVar21 = iVar21 + 1;
            iVar19 = iVar19 + -1;
        } while (iVar19 != 0);
    }
    iVar21 = 2;
    iVar19 = 9;
    iVar15 = iStack_84;
    do {
        iVar21 = iVar21 + 1;
        iVar15 = *(&stack0xffffffffffffff78 + iVar21 * 2) + iVar15;
        *(&stack0xffffffffffffff78 + iVar21 * 2) = iVar15;
        iVar19 = iVar19 + -1;
    } while (iVar19 != 0);
    uStack_88 = var_78h._6_2_;
    uVar16 = arg5;
    uStack_128 = arg3;
    uVar24 = arg2;
    if (var_78h._6_2_ != 0) {
        uVar17 = 0;
        do {
            uVar4 = *(&stack0xffffffffffffff78 + *(arg7 + uVar17) * 2);
            *(&stack0xffffffffffffff78 + *(arg7 + uVar17) * 2) = uVar4 + 1;
            *(uVar18 + uVar4) = uVar17;
            uVar17 = uVar17 + 1;
        } while (uVar14 != uVar17);
        uVar3 = *(arg7 + *(uVar18 + ((var_78h >> 0x20 & 0xffff) - 1)));
        unaff_x27 = uVar3;
        if (0xfffffff5 < uVar3 - 0xb) {
            puStack_118 = CONCAT44(puStack_118._4_4_,arg6);
            uStack_13c = arg4;
            unaff_x26 = NULL;
            unaff_x19 = 0;
            unaff_x28 = 1;
            unaff_x20 = &stack0xffffffffffffff78;
            unaff_x24 = 1;
            do {
                uVar4 = *(unaff_x20 + unaff_x24 * 2);
                uVar25 = unaff_x24;
                if (uVar4 != 0) {
                    if (unaff_x19 < uVar4) {
                        iVar21 = uVar4 - unaff_x19;
                        do {
                            uVar26 = unaff_x26;
                            uVar12 = (uVar26 & 0xaaaaaaaa) >> 1 | (uVar26 & 0x55555555) << 1;
                            uVar12 = (uVar12 & 0xcccccccc) >> 2 | (uVar12 & 0x33333333) << 2;
                            uVar12 = (uVar12 & 0xf0f0f0f0) >> 4 | (uVar12 & 0xf0f0f0f) << 4;
                            *(arg1 + (((uVar12 & 0xff00ff00) >> 8 | (uVar12 & 0xff00ff) << 8) & 0xffff) * 2) =
                                 unaff_x24 + *(uVar18 + unaff_x19) * 0x100;
                            unaff_x26 = uVar26 + (1 << (0x10 - uVar25 & 0x1f));
                            unaff_x19 = unaff_x19 + 1;
                            iVar21 = iVar21 + -1;
                        } while (iVar21 != 0);
                        unaff_x19 = uVar4;
                    }
                    if (uVar25 == uVar3) goto code_r0x0001917570d0;
                    arg3 = 2L << (unaff_x24 & 0x3f);
                    func_0x0001980ec180(arg1 + (1 << (uVar25 & 0x1f)) * 2,arg1);
                }
                unaff_x24 = uVar25 + 1;
            } while( true );
        }
    }
code_r0x000191757570:
    iVar21 = 0xffffffff;
code_r0x000191757574:
    if (**0x1e02205c0 == iStack_70) {
        return iVar21;
    }
    auVar28 = func_0x0001980ec040(iVar21);
    iVar21 = auVar28._0_8_;
    uStack_158 = 0x1917576e4;
    uStack_1b8 = arg3;
    uStack_1b0 = unaff_x28;
    uStack_1a8 = unaff_x27;
    puStack_1a0 = unaff_x26;
    uStack_198 = uVar18;
    uStack_190 = unaff_x24;
    iStack_188 = arg5;
    iStack_180 = arg1;
    uStack_178 = uVar24;
    puStack_170 = unaff_x20;
    uStack_168 = unaff_x19;
    puStack_160 = &stack0xfffffffffffffff0;
    func_0x0001980ec1b0(uVar16,0x1917acdc0,0x8000);
    if (arg4 != 0) {
        uVar18 = arg3;
        do {
            uVar14 = auVar28._8_8_;
            puVar22 = auVar28._0_8_;
            if (uVar14 < 0xc) goto code_r0x000191757870;
            uVar24 = arg4;
            if (0xffff < arg4) {
                uVar24 = 0x10000;
            }
            puVar1 = puVar22 + 3;
            puStack_1c0 = puVar1;
            func_0x000191750640(&stack0xfffffffffffffe40,uVar14 - 0xc,&stack0xfffffffffffffe48,arg3,uVar24,uVar16,
                                0);
            if (uStack_1b8 - uVar18 < uVar24) {
                uStack_1b8 = uVar18 + uVar24;
                puStack_1c0 = puVar1;
code_r0x0001917577b8:
                uVar18 = uStack_1b8;
                *puVar22 = 0x2d347662;
                puVar22[1] = uVar24;
                iVar19 = (uVar14 - 8) - uVar24;
                if (uVar14 - 8 < uVar24) goto code_r0x000191757870;
                func_0x0001980ec180(puVar22 + 2,uStack_1b8 - uVar24,uVar24);
                puStack_1c0 = puVar22 + 2 + uVar24;
            }
            else {
                uVar18 = (puStack_1c0 - puVar1) + 0xc;
                if (puStack_1c0 == puVar1 || uVar24 + 8 <= uVar18) goto code_r0x0001917577b8;
                *puVar22 = 0x31347662;
                puVar22[1] = uVar24;
                puVar22[2] = puStack_1c0 - puVar1;
                iVar19 = uVar14 - uVar18;
                uVar18 = uStack_1b8;
            }
            auVar28._8_8_ = iVar19;
            auVar28._0_8_ = puStack_1c0;
            if (0x5fffffff < uVar18 - arg3) {
                iVar19 = 0;
                iVar20 = 0x1000;
                do {
                    puVar2 = uVar16 + iVar19 * 8;
                    uVar25 = *puVar2;
                    if (uVar25 != 0x80000000) {
                        uVar12 = 0x80000000;
                        if (uVar25 >> 0x1e != 0) {
                            uVar12 = uVar25 + 0xc0000000;
                        }
                        *puVar2 = uVar12;
                    }
                    iVar19 = iVar19 + 1;
                    iVar20 = iVar20 + -1;
                } while (iVar20 != 0);
                arg3 = arg3 + 0x40000000;
            }
            arg4 = arg4 - uVar24;
        } while (arg4 != 0);
    }
    if (auVar28._8_8_ < 4) {
code_r0x000191757870:
        iVar21 = 0;
    }
    else {
        *auVar28._0_8_ = 0x24347662;
        iVar21 = auVar28._0_8_ + (4 - iVar21);
    }
    return iVar21;
code_r0x0001917570d0:
    if ((unaff_x26 == 0x10000) && (uVar3 != 0)) {
        puVar23 = uStack_b8 & 0xffffffff;
        uVar14 = uStack_a8 & 0xffffffff;
        if (uStack_108 <= puStack_118 * 8) {
            uVar25 = 0;
            uVar12 = puStack_118 * 8;
            uStack_12c = (uStack_13c / 0x28) * 0x28;
            uVar17 = ~(-1L << (unaff_x27 & 0x3f));
code_r0x000191757168:
            uStack_a8._0_4_ = uVar14;
            uStack_108._0_4_ = uStack_108 + LZCOUNT(uStack_110);
            unaff_x24 = *(arg5 + (uStack_108 >> 3)) >> (uStack_108 & 7);
            uStack_110 = unaff_x24 | 0x8000000000000000;
            arg4 = uStack_100;
            uVar16 = uStack_f0;
            iStack_148 = arg2;
            iStack_138 = arg5;
            if (uStack_f8 <= uVar12) {
                uStack_f8._0_4_ = uStack_f8 + LZCOUNT(uStack_100);
                unaff_x27 = *(arg5 + (uStack_f8 >> 3)) >> (uStack_f8 & 7);
                arg4 = unaff_x27 | 0x8000000000000000;
                if (uStack_e8 <= uVar12) {
                    uStack_e8._0_4_ = uStack_e8 + LZCOUNT(uStack_f0);
                    unaff_x28 = *(arg5 + (uStack_e8 >> 3)) >> (uStack_e8 & 7);
                    uVar16 = unaff_x28 | 0x8000000000000000;
                    if (uStack_d8 <= uVar12) {
                        uStack_d8._0_4_ = uStack_d8 + LZCOUNT(uStack_e0);
                        unaff_x19 = *(arg5 + (uStack_d8 >> 3)) >> (uStack_d8 & 7);
                        uStack_e0 = unaff_x19 | 0x8000000000000000;
                        if (uStack_c8 <= uVar12) {
                            uStack_c8._0_4_ = uStack_c8 + LZCOUNT(uStack_d0);
                            uVar27 = *(arg5 + (uStack_c8 >> 3)) >> (uStack_c8 & 7);
                            uStack_d0 = uVar27 | 0x8000000000000000;
                            if (puVar23 <= uVar12) {
                                uVar26 = puVar23 + LZCOUNT(uStack_c0);
                                puVar23 = uVar26;
                                uVar13 = *(arg5 + (uVar26 >> 3)) >> (uVar26 & 7);
                                uStack_c0 = uVar13 | 0x8000000000000000;
                                if (uStack_a8 <= uVar12) {
                                    uStack_a8._0_4_ = uStack_a8 + LZCOUNT(uStack_b0);
                                    uVar14 = uStack_a8;
                                    uVar24 = *(arg5 + (uStack_a8 >> 3)) >> (uStack_a8 & 7);
                                    uVar18 = uVar24 | 0x8000000000000000;
                                    puStack_118 = puVar23;
                                    if (uStack_98 <= uVar12) {
                                        uStack_98._0_4_ = uStack_98 + LZCOUNT(puStack_a0);
                                        unaff_x26 = *(arg5 + (uStack_98 >> 3)) >> (uStack_98 & 7);
                                        unaff_x20 = unaff_x26 | 0x8000000000000000;
                                        if (uVar25 < uStack_12c) goto code_r0x000191757290;
                                        uStack_100 = arg4;
                                        uStack_f0 = uVar16;
                                        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar26);
                                        uStack_b0 = uVar18;
                                        puStack_a0 = unaff_x20;
                                        arg4 = uStack_13c;
                                        if (uVar25 < uStack_13c) {
                                            do {
                                                uVar16 = 0;
                                                iVar21 = 8;
                                                uVar14 = uVar25;
                                                do {
                                                    if (uStack_13c <= uVar14) break;
                                                    uVar27 = *(&stack0xfffffffffffffef0 + uVar16 * 0x10);
                                                    uVar4 = *(arg1 + (uVar27 & uVar17) * 2);
                                                    *(uStack_128 + (uVar16 | uVar25)) = uVar4 >> 8;
                                                    *(&stack0xfffffffffffffef0 + uVar16 * 0x10) =
                                                         uVar27 >> (uVar4 & 0x3f);
                                                    uVar16 = uVar16 + 1;
                                                    uVar14 = uVar14 + 1;
                                                    iVar21 = iVar21 + -1;
                                                } while (iVar21 != 0);
                                                uVar25 = uVar25 + 8;
                                                uVar16 = uStack_128;
                                            } while (uVar25 < uStack_13c);
                                        }
                                        iVar21 = 0;
                                        *(arg2 + 0x48) = uStack_c8;
                                        *(arg2 + 0x40) = uStack_d0;
                                        *(arg2 + 0x58) = uStack_b8;
                                        *(arg2 + 0x50) = uStack_c0;
                                        *(arg2 + 0x68) = uStack_a8;
                                        *(arg2 + 0x60) = uStack_b0;
                                        *(arg2 + 0x78) = uStack_98;
                                        *(arg2 + 0x70) = puStack_a0;
                                        *(arg2 + 8) = uStack_108;
                                        *arg2 = uStack_110;
                                        *(arg2 + 0x18) = uStack_f8;
                                        *(arg2 + 0x10) = uStack_100;
                                        *(arg2 + 0x28) = uStack_e8;
                                        *(arg2 + 0x20) = uStack_f0;
                                        *(arg2 + 0x38) = uStack_d8;
                                        *(arg2 + 0x30) = uStack_e0;
                                        arg3 = arg2;
                                        goto code_r0x000191757574;
                                    }
                                    uStack_b0 = uVar18;
                                }
                            }
                        }
                    }
                }
            }
            goto code_r0x0001917575b0;
        }
        arg4 = uStack_100;
        uVar16 = uStack_f0;
code_r0x0001917575b0:
        uStack_b8 = CONCAT44(uStack_b8._4_4_,puVar23);
        iVar21 = 0xffffffff;
        arg3 = uStack_110;
        unaff_x20 = puVar23;
        uVar18 = uStack_b0;
        unaff_x26 = puStack_a0;
        uStack_100 = arg4;
        uStack_f0 = uVar16;
        goto code_r0x000191757574;
    }
    goto code_r0x000191757570;
code_r0x000191757290:
    uVar4 = *(arg1 + (unaff_x24 & uVar17) * 2);
    uStack_110 = uStack_110 >> (uVar4 & 0x3f);
    uVar5 = *(arg1 + (unaff_x27 & uVar17) * 2);
    uStack_100 = arg4 >> (uVar5 & 0x3f);
    uVar6 = *(arg1 + (unaff_x28 & uVar17) * 2);
    uVar16 = uVar16 >> (uVar6 & 0x3f);
    uVar7 = *(arg1 + (unaff_x19 & uVar17) * 2);
    uStack_e0 = uStack_e0 >> (uVar7 & 0x3f);
    uVar8 = *(arg1 + (uVar27 & uVar17) * 2);
    uStack_d0 = uStack_d0 >> (uVar8 & 0x3f);
    uVar9 = *(arg1 + (uVar13 & uVar17) * 2);
    uStack_c0 = uStack_c0 >> (uVar9 & 0x3f);
    uVar10 = *(arg1 + (uVar24 & uVar17) * 2);
    uVar11 = *(arg1 + (unaff_x26 & uVar17) * 2);
    uVar18 = uVar18 >> (uVar10 & 0x3f);
    *(uStack_128 + uVar25) =
         CONCAT17(uVar11 >> 8,
                  CONCAT16(uVar10 >> 8,
                           CONCAT15(uVar9 >> 8,
                                    CONCAT14(uVar8 >> 8,
                                             CONCAT13(uVar7 >> 8,CONCAT12(uVar6 >> 8,CONCAT11(uVar5 >> 8,uVar4 >> 8))
                                                     )))));
    uVar27 = unaff_x20 >> (uVar11 & 0x3f);
    uVar4 = *(arg1 + (uStack_110 & uVar17) * 2);
    uStack_110 = uStack_110 >> (uVar4 & 0x3f);
    uVar5 = *(arg1 + (uStack_100 & uVar17) * 2);
    uStack_100 = uStack_100 >> (uVar5 & 0x3f);
    uVar6 = *(arg1 + (uVar16 & uVar17) * 2);
    uVar16 = uVar16 >> (uVar6 & 0x3f);
    uVar7 = *(arg1 + (uStack_e0 & uVar17) * 2);
    uStack_e0 = uStack_e0 >> (uVar7 & 0x3f);
    uVar8 = *(arg1 + (uStack_d0 & uVar17) * 2);
    uStack_d0 = uStack_d0 >> (uVar8 & 0x3f);
    uVar9 = *(arg1 + (uStack_c0 & uVar17) * 2);
    uStack_c0 = uStack_c0 >> (uVar9 & 0x3f);
    uVar10 = *(arg1 + (uVar18 & uVar17) * 2);
    uVar11 = *(arg1 + (uVar27 & uVar17) * 2);
    uVar18 = uVar18 >> (uVar10 & 0x3f);
    *(uStack_128 + (uVar25 + 8)) =
         CONCAT17(uVar11 >> 8,
                  CONCAT16(uVar10 >> 8,
                           CONCAT15(uVar9 >> 8,
                                    CONCAT14(uVar8 >> 8,
                                             CONCAT13(uVar7 >> 8,CONCAT12(uVar6 >> 8,CONCAT11(uVar5 >> 8,uVar4 >> 8))
                                                     )))));
    uVar27 = uVar27 >> (uVar11 & 0x3f);
    uVar4 = *(arg1 + (uStack_110 & uVar17) * 2);
    uStack_110 = uStack_110 >> (uVar4 & 0x3f);
    uVar5 = *(arg1 + (uStack_100 & uVar17) * 2);
    uStack_100 = uStack_100 >> (uVar5 & 0x3f);
    uVar6 = *(arg1 + (uVar16 & uVar17) * 2);
    uVar16 = uVar16 >> (uVar6 & 0x3f);
    uVar7 = *(arg1 + (uStack_e0 & uVar17) * 2);
    uStack_e0 = uStack_e0 >> (uVar7 & 0x3f);
    uVar8 = *(arg1 + (uStack_d0 & uVar17) * 2);
    uStack_d0 = uStack_d0 >> (uVar8 & 0x3f);
    uVar9 = *(arg1 + (uStack_c0 & uVar17) * 2);
    uStack_c0 = uStack_c0 >> (uVar9 & 0x3f);
    uVar10 = *(arg1 + (uVar18 & uVar17) * 2);
    uVar11 = *(arg1 + (uVar27 & uVar17) * 2);
    uVar18 = uVar18 >> (uVar10 & 0x3f);
    *(uStack_128 + (uVar25 + 0x10)) =
         CONCAT17(uVar11 >> 8,
                  CONCAT16(uVar10 >> 8,
                           CONCAT15(uVar9 >> 8,
                                    CONCAT14(uVar8 >> 8,
                                             CONCAT13(uVar7 >> 8,CONCAT12(uVar6 >> 8,CONCAT11(uVar5 >> 8,uVar4 >> 8))
                                                     )))));
    uVar27 = uVar27 >> (uVar11 & 0x3f);
    uVar4 = *(arg1 + (uStack_110 & uVar17) * 2);
    uStack_110 = uStack_110 >> (uVar4 & 0x3f);
    uVar5 = *(arg1 + (uStack_100 & uVar17) * 2);
    uStack_100 = uStack_100 >> (uVar5 & 0x3f);
    uVar6 = *(arg1 + (uVar16 & uVar17) * 2);
    uVar16 = uVar16 >> (uVar6 & 0x3f);
    uVar7 = *(arg1 + (uStack_e0 & uVar17) * 2);
    uStack_e0 = uStack_e0 >> (uVar7 & 0x3f);
    uVar8 = *(arg1 + (uStack_d0 & uVar17) * 2);
    uStack_d0 = uStack_d0 >> (uVar8 & 0x3f);
    uVar9 = *(arg1 + (uStack_c0 & uVar17) * 2);
    uStack_c0 = uStack_c0 >> (uVar9 & 0x3f);
    uVar10 = *(arg1 + (uVar18 & uVar17) * 2);
    uVar11 = *(arg1 + (uVar27 & uVar17) * 2);
    unaff_x19 = uVar18 >> (uVar10 & 0x3f);
    *(uStack_128 + (uVar25 + 0x18)) =
         CONCAT17(uVar11 >> 8,
                  CONCAT16(uVar10 >> 8,
                           CONCAT15(uVar9 >> 8,
                                    CONCAT14(uVar8 >> 8,
                                             CONCAT13(uVar7 >> 8,CONCAT12(uVar6 >> 8,CONCAT11(uVar5 >> 8,uVar4 >> 8))
                                                     )))));
    uVar27 = uVar27 >> (uVar11 & 0x3f);
    unaff_x24 = uVar25 + 0x20;
    uVar4 = *(arg1 + (uStack_110 & uVar17) * 2);
    uStack_110 = uStack_110 >> (uVar4 & 0x3f);
    uVar5 = *(arg1 + (uStack_100 & uVar17) * 2);
    uVar24 = uVar5;
    uStack_100 = uStack_100 >> (uVar24 & 0x3f);
    uVar6 = *(arg1 + (uVar16 & uVar17) * 2);
    uStack_f0 = uVar16 >> (uVar6 & 0x3f);
    uVar7 = *(arg1 + (uStack_e0 & uVar17) * 2);
    uStack_e0 = uStack_e0 >> (uVar7 & 0x3f);
    uVar8 = *(arg1 + (uStack_d0 & uVar17) * 2);
    uStack_d0 = uStack_d0 >> (uVar8 & 0x3f);
    uVar9 = *(arg1 + (uStack_c0 & uVar17) * 2);
    unaff_x27 = uVar9;
    uStack_c0 = uStack_c0 >> (unaff_x27 & 0x3f);
    uVar10 = *(arg1 + (unaff_x19 & uVar17) * 2);
    unaff_x28 = uVar10;
    uVar11 = *(arg1 + (uVar27 & uVar17) * 2);
    uStack_b0 = unaff_x19 >> (unaff_x28 & 0x3f);
    *(uStack_128 + unaff_x24) =
         CONCAT17(uVar11 >> 8,
                  CONCAT16(uVar10 >> 8,
                           CONCAT15(uVar9 >> 8,
                                    CONCAT14(uVar8 >> 8,
                                             CONCAT13(uVar7 >> 8,CONCAT12(uVar6 >> 8,CONCAT11(uVar5 >> 8,uVar4 >> 8))
                                                     )))));
    puStack_a0 = uVar27 >> (uVar11 & 0x3f);
    uVar25 = uVar25 + 0x28;
    arg4 = uStack_100;
    uVar16 = uStack_f0;
    uStack_120 = uVar14;
    if (uVar12 < uStack_108) goto code_r0x0001917575b0;
    goto code_r0x000191757168;
}

