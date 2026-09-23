
//WARNING: Possible PIC construction at 0x000191756d0c: Changing call to branch
//WARNING: Possible PIC construction at 0x000191756db4: Changing call to branch
//WARNING: Removing unreachable block (ram,0x000191756d10)
//WARNING: Removing unreachable block (ram,0x000191756d18)
//WARNING: Removing unreachable block (ram,0x000191756d90)
//WARNING: Removing unreachable block (ram,0x000191756d1c)
//WARNING: Removing unreachable block (ram,0x000191756d4c)
//WARNING: Removing unreachable block (ram,0x000191756d88)
//WARNING: Removing unreachable block (ram,0x000191756d94)
//WARNING: Removing unreachable block (ram,0x000191756db8)

int64_t fcn.191756bf4(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6)

{
    uint *puVar1;
    uint8_t uVar2;
    uint16_t uVar3;
    uint16_t uVar4;
    uint16_t uVar5;
    uint16_t uVar6;
    uint16_t uVar7;
    uint16_t uVar8;
    uint16_t uVar9;
    uint16_t uVar10;
    uint32_t uVar11;
    uint64_t *puVar12;
    uint64_t uVar13;
    uint64_t uVar14;
    uint64_t uVar15;
    uint64_t *puVar16;
    uint64_t uVar17;
    int64_t in_x6;
    uint64_t in_x7;
    uint64_t uVar18;
    int16_t iVar19;
    uint64_t uVar20;
    int64_t iVar21;
    uint64_t uVar22;
    int64_t iVar23;
    uint64_t uVar24;
    int64_t iVar25;
    int64_t iVar26;
    uint *puVar27;
    uchar *unaff_x20;
    uchar *puVar28;
    uint64_t *puVar29;
    uint32_t uVar30;
    uint64_t unaff_x24;
    uint32_t uVar31;
    uchar *unaff_x26;
    uint64_t *unaff_x27;
    uint64_t unaff_x28;
    ulong uVar32;
    uint64_t uVar33;
    char cVar34;
    char cVar35;
    char cVar36;
    uchar auVar37 [16];
    uchar auVar38 [16];
    uint *puStack_250;
    uint64_t *puStack_248;
    uint64_t uStack_240;
    uint64_t *puStack_238;
    uchar *puStack_230;
    uint64_t uStack_228;
    uint64_t uStack_220;
    uint64_t *puStack_218;
    int64_t iStack_210;
    uint64_t *puStack_208;
    uchar *puStack_200;
    uint64_t uStack_1f8;
    uchar *puStack_1f0;
    ulong uStack_1e8;
    uint64_t *puStack_1d8;
    uint32_t uStack_1cc;
    uint64_t *puStack_1c8;
    uint32_t uStack_1bc;
    uint64_t *puStack_1b8;
    uint64_t uStack_1b0;
    uchar *puStack_1a8;
    uint64_t *puStack_1a0;
    uint64_t uStack_198;
    uint64_t uStack_190;
    uint64_t uStack_188;
    uint64_t *puStack_180;
    uint64_t uStack_178;
    uint64_t uStack_170;
    uint64_t uStack_168;
    uint64_t uStack_160;
    uint64_t uStack_158;
    uint64_t uStack_150;
    uint64_t uStack_148;
    uint64_t uStack_140;
    uint64_t uStack_138;
    uchar *puStack_130;
    uint64_t uStack_128;
    uint uStack_118;
    int16_t iStack_114;
    int16_t aiStack_112 [5];
    ulong uStack_108;
    int64_t iStack_100;
    uchar *puStack_a0;
    ulong uStack_98;
    int64_t var_78h;
    int64_t iStack_68;
    
    auVar37._8_8_ = arg2;
    auVar37._0_8_ = arg1;
    iStack_68 = **0x1e02205c0;
    if (arg6 * 8 < *(arg2 + 8)) {
code_r0x000191756dbc:
        uVar24 = 0;
        if (**0x1e02205c0 == iStack_68) {
            return 0;
        }
        uVar32 = 0x191756e00;
        auVar37 = func_0x0001980ec040();
        uVar15 = arg4;
    }
    else {
        iVar21 = 0;
        uVar30 = *(arg2 + 8) + LZCOUNT(*arg2);
        *(arg2 + 8) = uVar30;
        uVar24 = *(arg5 + (uVar30 >> 3)) >> (uVar30 & 7) | 0x8000000000000000;
        iVar25 = 0xb;
        do {
            uVar2 = uVar24;
            uVar24 = uVar24 >> 3;
            *(&fcn.191756bf4::var_78h + iVar21 + 5) = uVar2 & 7;
            iVar21 = iVar21 + 1;
            iVar25 = iVar25 + -1;
        } while (iVar25 != 0);
        *arg2 = uVar24;
        unaff_x20 = arg6;
        unaff_x24 = arg1;
        if (arg6 * 8 < uVar30) goto code_r0x000191756dbc;
        uVar30 = uVar30 + LZCOUNT(uVar24);
        *(arg2 + 8) = uVar30;
        unaff_x26 = *(arg5 + (uVar30 >> 3)) >> (uVar30 & 7);
        *arg2 = unaff_x26 >> 0x20 | 0x80000000;
        if (unaff_x26 == 0) goto code_r0x000191756dbc;
        cVar34 = POPCOUNT(unaff_x26 >> 8);
        cVar35 = POPCOUNT(unaff_x26 >> 0x10);
        cVar36 = POPCOUNT(unaff_x26 >> 0x18);
        unaff_x27 = arg1 + 0x910;
        arg3 = arg1 + 0x810;
        if (unaff_x26 != -1) {
            arg3 = unaff_x27;
        }
        in_x6 = &fcn.191756bf4::var_78h + 5;
        in_x7 = 0xb;
        uVar32 = 0x191756d10;
        uVar15 = CONCAT41(CONCAT13(cVar36,CONCAT12(cVar35,CONCAT11(cVar34,POPCOUNT(unaff_x26)))) >> 8,
                          POPCOUNT(unaff_x26) + cVar34 + cVar35 + cVar36) << 3;
        uVar24 = arg4;
    }
    puVar12 = auVar37._8_8_;
    iVar21 = auVar37._0_8_;
    puStack_a0 = &stack0xfffffffffffffff0;
    uStack_98 = uVar32;
    uVar20 = 0;
    iStack_100 = **0x1e02205c0;
    uStack_158 = puVar12[9];
    uStack_160 = puVar12[8];
    uStack_148 = puVar12[0xb];
    uStack_150 = puVar12[10];
    uStack_138 = puVar12[0xd];
    uStack_140 = puVar12[0xc];
    uStack_128 = puVar12[0xf];
    puStack_130 = puVar12[0xe];
    uStack_198 = puVar12[1];
    puStack_1a0 = *puVar12;
    uStack_188 = puVar12[3];
    uStack_190 = puVar12[2];
    uStack_178 = puVar12[5];
    puStack_180 = puVar12[4];
    uStack_168 = puVar12[7];
    uStack_170 = puVar12[6];
    uVar18 = in_x7 & 0xffffffff;
    _uStack_118 = 0;
    aiStack_112[1] = 0;
    aiStack_112[2] = 0;
    aiStack_112[3] = 0;
    aiStack_112[4] = 0;
    uStack_108 = 0;
    uVar22 = 8;
    do {
        if (*(in_x6 + uVar20) != 0) {
            iVar25 = (*(in_x6 + uVar20) & 0xff) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 1)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 2)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 3)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 4)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 5)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 6)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
            iVar25 = *(in_x6 + (uVar20 | 7)) * 2;
            *(&stack0xfffffffffffffeea + iVar25) = *(&stack0xfffffffffffffeea + iVar25) + 1;
        }
        uVar22 = uVar22 + 8;
        uVar20 = uVar20 + 8;
    } while (uVar22 <= uVar18);
    uVar22 = iVar21 + 0x910;
    iVar25 = ((in_x7 & 0x1f8) - 8) + 8;
    if (iVar25 < in_x7) {
        iVar23 = uVar18 - iVar25;
        do {
            iVar26 = *(in_x6 + iVar25) * 2;
            *(&stack0xfffffffffffffeea + iVar26) = *(&stack0xfffffffffffffeea + iVar26) + 1;
            iVar25 = iVar25 + 1;
            iVar23 = iVar23 + -1;
        } while (iVar23 != 0);
    }
    iVar25 = 2;
    iVar23 = 9;
    iVar19 = iStack_114;
    do {
        iVar25 = iVar25 + 1;
        iVar19 = *(&stack0xfffffffffffffee8 + iVar25 * 2) + iVar19;
        *(&stack0xfffffffffffffee8 + iVar25 * 2) = iVar19;
        iVar23 = iVar23 + -1;
    } while (iVar23 != 0);
    uStack_118 = uStack_108._6_2_;
    puVar16 = arg5;
    puStack_1b8 = arg3;
    puVar29 = puVar12;
    if (uStack_108._6_2_ != 0) {
        uVar20 = 0;
        do {
            uVar3 = *(&stack0xfffffffffffffee8 + *(in_x6 + uVar20) * 2);
            *(&stack0xfffffffffffffee8 + *(in_x6 + uVar20) * 2) = uVar3 + 1;
            *(uVar22 + uVar3) = uVar20;
            uVar20 = uVar20 + 1;
        } while (uVar18 != uVar20);
        uVar2 = *(in_x6 + *(uVar22 + ((uStack_108 >> 0x20 & 0xffff) - 1)));
        unaff_x27 = uVar2;
        if (0xfffffff5 < uVar2 - 0xb) {
            puStack_1a8 = CONCAT44(puStack_1a8._4_4_,arg6);
            uStack_1cc = uVar15;
            unaff_x26 = NULL;
            uVar24 = 0;
            unaff_x28 = 1;
            unaff_x20 = &stack0xfffffffffffffee8;
            unaff_x24 = 1;
            do {
                uVar3 = *(unaff_x20 + unaff_x24 * 2);
                uVar30 = unaff_x24;
                if (uVar3 != 0) {
                    if (uVar24 < uVar3) {
                        iVar25 = uVar3 - uVar24;
                        do {
                            uVar31 = unaff_x26;
                            uVar11 = (uVar31 & 0xaaaaaaaa) >> 1 | (uVar31 & 0x55555555) << 1;
                            uVar11 = (uVar11 & 0xcccccccc) >> 2 | (uVar11 & 0x33333333) << 2;
                            uVar11 = (uVar11 & 0xf0f0f0f0) >> 4 | (uVar11 & 0xf0f0f0f) << 4;
                            *(iVar21 + (((uVar11 & 0xff00ff00) >> 8 | (uVar11 & 0xff00ff) << 8) & 0xffff) * 2) =
                                 unaff_x24 + *(uVar22 + uVar24) * 0x100;
                            unaff_x26 = uVar31 + (1 << (0x10 - uVar30 & 0x1f));
                            uVar24 = uVar24 + 1;
                            iVar25 = iVar25 + -1;
                        } while (iVar25 != 0);
                        uVar24 = uVar3;
                    }
                    if (uVar30 == uVar2) goto code_r0x0001917570d0;
                    arg3 = 2L << (unaff_x24 & 0x3f);
                    func_0x0001980ec180(iVar21 + (1 << (uVar30 & 0x1f)) * 2,iVar21);
                }
                unaff_x24 = uVar30 + 1;
            } while( true );
        }
    }
    goto code_r0x000191757570;
code_r0x000191757290:
    uVar3 = *(iVar21 + (unaff_x24 & uVar18) * 2);
    uVar14 = puStack_1a0 >> (uVar3 & 0x3f);
    uVar4 = *(iVar21 + (unaff_x27 & uVar18) * 2);
    uVar15 = uVar15 >> (uVar4 & 0x3f);
    uVar5 = *(iVar21 + (unaff_x28 & uVar18) * 2);
    uVar17 = puVar16 >> (uVar5 & 0x3f);
    uVar6 = *(iVar21 + (uVar24 & uVar18) * 2);
    uStack_170 = uStack_170 >> (uVar6 & 0x3f);
    uVar7 = *(iVar21 + (uVar33 & uVar18) * 2);
    uStack_160 = uStack_160 >> (uVar7 & 0x3f);
    uVar8 = *(iVar21 + (uVar13 & uVar18) * 2);
    uStack_150 = uStack_150 >> (uVar8 & 0x3f);
    uVar9 = *(iVar21 + (puVar29 & uVar18) * 2);
    uVar10 = *(iVar21 + (unaff_x26 & uVar18) * 2);
    uVar22 = uVar22 >> (uVar9 & 0x3f);
    *(puStack_1b8 + uVar30) =
         CONCAT17(uVar10 >> 8,
                  CONCAT16(uVar9 >> 8,
                           CONCAT15(uVar8 >> 8,
                                    CONCAT14(uVar7 >> 8,
                                             CONCAT13(uVar6 >> 8,CONCAT12(uVar5 >> 8,CONCAT11(uVar4 >> 8,uVar3 >> 8))
                                                     )))));
    uVar33 = unaff_x20 >> (uVar10 & 0x3f);
    uVar3 = *(iVar21 + (uVar14 & uVar18) * 2);
    uVar14 = uVar14 >> (uVar3 & 0x3f);
    uVar4 = *(iVar21 + (uVar15 & uVar18) * 2);
    uVar15 = uVar15 >> (uVar4 & 0x3f);
    uVar5 = *(iVar21 + (uVar17 & uVar18) * 2);
    uVar17 = uVar17 >> (uVar5 & 0x3f);
    uVar6 = *(iVar21 + (uStack_170 & uVar18) * 2);
    uStack_170 = uStack_170 >> (uVar6 & 0x3f);
    uVar7 = *(iVar21 + (uStack_160 & uVar18) * 2);
    uStack_160 = uStack_160 >> (uVar7 & 0x3f);
    uVar8 = *(iVar21 + (uStack_150 & uVar18) * 2);
    uStack_150 = uStack_150 >> (uVar8 & 0x3f);
    uVar9 = *(iVar21 + (uVar22 & uVar18) * 2);
    uVar10 = *(iVar21 + (uVar33 & uVar18) * 2);
    uVar22 = uVar22 >> (uVar9 & 0x3f);
    *(puStack_1b8 + uVar30 + 8) =
         CONCAT17(uVar10 >> 8,
                  CONCAT16(uVar9 >> 8,
                           CONCAT15(uVar8 >> 8,
                                    CONCAT14(uVar7 >> 8,
                                             CONCAT13(uVar6 >> 8,CONCAT12(uVar5 >> 8,CONCAT11(uVar4 >> 8,uVar3 >> 8))
                                                     )))));
    uVar33 = uVar33 >> (uVar10 & 0x3f);
    uVar3 = *(iVar21 + (uVar14 & uVar18) * 2);
    uVar14 = uVar14 >> (uVar3 & 0x3f);
    uVar4 = *(iVar21 + (uVar15 & uVar18) * 2);
    uVar15 = uVar15 >> (uVar4 & 0x3f);
    uVar5 = *(iVar21 + (uVar17 & uVar18) * 2);
    uVar17 = uVar17 >> (uVar5 & 0x3f);
    uVar6 = *(iVar21 + (uStack_170 & uVar18) * 2);
    uStack_170 = uStack_170 >> (uVar6 & 0x3f);
    uVar7 = *(iVar21 + (uStack_160 & uVar18) * 2);
    uStack_160 = uStack_160 >> (uVar7 & 0x3f);
    uVar8 = *(iVar21 + (uStack_150 & uVar18) * 2);
    uStack_150 = uStack_150 >> (uVar8 & 0x3f);
    uVar9 = *(iVar21 + (uVar22 & uVar18) * 2);
    uVar10 = *(iVar21 + (uVar33 & uVar18) * 2);
    uVar22 = uVar22 >> (uVar9 & 0x3f);
    *(puStack_1b8 + uVar30 + 0x10) =
         CONCAT17(uVar10 >> 8,
                  CONCAT16(uVar9 >> 8,
                           CONCAT15(uVar8 >> 8,
                                    CONCAT14(uVar7 >> 8,
                                             CONCAT13(uVar6 >> 8,CONCAT12(uVar5 >> 8,CONCAT11(uVar4 >> 8,uVar3 >> 8))
                                                     )))));
    uVar33 = uVar33 >> (uVar10 & 0x3f);
    uVar3 = *(iVar21 + (uVar14 & uVar18) * 2);
    uVar14 = uVar14 >> (uVar3 & 0x3f);
    uVar4 = *(iVar21 + (uVar15 & uVar18) * 2);
    uVar15 = uVar15 >> (uVar4 & 0x3f);
    uVar5 = *(iVar21 + (uVar17 & uVar18) * 2);
    uVar17 = uVar17 >> (uVar5 & 0x3f);
    uVar6 = *(iVar21 + (uStack_170 & uVar18) * 2);
    uStack_170 = uStack_170 >> (uVar6 & 0x3f);
    uVar7 = *(iVar21 + (uStack_160 & uVar18) * 2);
    uStack_160 = uStack_160 >> (uVar7 & 0x3f);
    uVar8 = *(iVar21 + (uStack_150 & uVar18) * 2);
    uStack_150 = uStack_150 >> (uVar8 & 0x3f);
    uVar9 = *(iVar21 + (uVar22 & uVar18) * 2);
    uVar10 = *(iVar21 + (uVar33 & uVar18) * 2);
    uVar24 = uVar22 >> (uVar9 & 0x3f);
    *(puStack_1b8 + uVar30 + 0x18) =
         CONCAT17(uVar10 >> 8,
                  CONCAT16(uVar9 >> 8,
                           CONCAT15(uVar8 >> 8,
                                    CONCAT14(uVar7 >> 8,
                                             CONCAT13(uVar6 >> 8,CONCAT12(uVar5 >> 8,CONCAT11(uVar4 >> 8,uVar3 >> 8))
                                                     )))));
    uVar33 = uVar33 >> (uVar10 & 0x3f);
    unaff_x24 = uVar30 + 0x20;
    uVar3 = *(iVar21 + (uVar14 & uVar18) * 2);
    puStack_1a0 = uVar14 >> (uVar3 & 0x3f);
    uVar4 = *(iVar21 + (uVar15 & uVar18) * 2);
    puVar29 = uVar4;
    uStack_190 = uVar15 >> (puVar29 & 0x3f);
    uVar5 = *(iVar21 + (uVar17 & uVar18) * 2);
    puStack_180 = uVar17 >> (uVar5 & 0x3f);
    uVar6 = *(iVar21 + (uStack_170 & uVar18) * 2);
    uStack_170 = uStack_170 >> (uVar6 & 0x3f);
    uVar7 = *(iVar21 + (uStack_160 & uVar18) * 2);
    uStack_160 = uStack_160 >> (uVar7 & 0x3f);
    uVar8 = *(iVar21 + (uStack_150 & uVar18) * 2);
    unaff_x27 = uVar8;
    uStack_150 = uStack_150 >> (unaff_x27 & 0x3f);
    uVar9 = *(iVar21 + (uVar24 & uVar18) * 2);
    unaff_x28 = uVar9;
    uVar10 = *(iVar21 + (uVar33 & uVar18) * 2);
    uStack_140 = uVar24 >> (unaff_x28 & 0x3f);
    *(puStack_1b8 + unaff_x24) =
         CONCAT17(uVar10 >> 8,
                  CONCAT16(uVar9 >> 8,
                           CONCAT15(uVar8 >> 8,
                                    CONCAT14(uVar7 >> 8,
                                             CONCAT13(uVar6 >> 8,CONCAT12(uVar5 >> 8,CONCAT11(uVar4 >> 8,uVar3 >> 8))
                                                     )))));
    puStack_130 = uVar33 >> (uVar10 & 0x3f);
    uVar30 = uVar30 + 0x28;
    uVar15 = uStack_190;
    puVar16 = puStack_180;
    uStack_1b0 = uVar20;
    if (uVar11 < uStack_198) goto code_r0x0001917575b0;
    goto code_r0x000191757168;
code_r0x0001917570d0:
    if ((unaff_x26 == 0x10000) && (uVar2 != 0)) {
        puVar28 = uStack_148 & 0xffffffff;
        uVar20 = uStack_138 & 0xffffffff;
        if (uStack_198 <= puStack_1a8 * 8) {
            uVar30 = 0;
            uVar11 = puStack_1a8 * 8;
            uStack_1bc = (uStack_1cc / 0x28) * 0x28;
            uVar18 = ~(-1L << (unaff_x27 & 0x3f));
code_r0x000191757168:
            uStack_138._0_4_ = uVar20;
            uStack_198._0_4_ = uStack_198 + LZCOUNT(puStack_1a0);
            unaff_x24 = *(arg5 + (uStack_198 >> 3)) >> (uStack_198 & 7);
            puStack_1a0 = unaff_x24 | 0x8000000000000000;
            uVar15 = uStack_190;
            puVar16 = puStack_180;
            puStack_1d8 = puVar12;
            puStack_1c8 = arg5;
            if (uStack_188 <= uVar11) {
                uStack_188._0_4_ = uStack_188 + LZCOUNT(uStack_190);
                unaff_x27 = *(arg5 + (uStack_188 >> 3)) >> (uStack_188 & 7);
                uVar15 = unaff_x27 | 0x8000000000000000;
                if (uStack_178 <= uVar11) {
                    uStack_178._0_4_ = uStack_178 + LZCOUNT(puStack_180);
                    unaff_x28 = *(arg5 + (uStack_178 >> 3)) >> (uStack_178 & 7);
                    puVar16 = unaff_x28 | 0x8000000000000000;
                    if (uStack_168 <= uVar11) {
                        uStack_168._0_4_ = uStack_168 + LZCOUNT(uStack_170);
                        uVar24 = *(arg5 + (uStack_168 >> 3)) >> (uStack_168 & 7);
                        uStack_170 = uVar24 | 0x8000000000000000;
                        if (uStack_158 <= uVar11) {
                            uStack_158._0_4_ = uStack_158 + LZCOUNT(uStack_160);
                            uVar33 = *(arg5 + (uStack_158 >> 3)) >> (uStack_158 & 7);
                            uStack_160 = uVar33 | 0x8000000000000000;
                            if (puVar28 <= uVar11) {
                                uVar31 = puVar28 + LZCOUNT(uStack_150);
                                puVar28 = uVar31;
                                uVar13 = *(arg5 + (uVar31 >> 3)) >> (uVar31 & 7);
                                uStack_150 = uVar13 | 0x8000000000000000;
                                if (uStack_138 <= uVar11) {
                                    uStack_138._0_4_ = uStack_138 + LZCOUNT(uStack_140);
                                    uVar20 = uStack_138;
                                    puVar29 = *(arg5 + (uStack_138 >> 3)) >> (uStack_138 & 7);
                                    uVar22 = puVar29 | 0x8000000000000000;
                                    puStack_1a8 = puVar28;
                                    if (uStack_128 <= uVar11) {
                                        uStack_128._0_4_ = uStack_128 + LZCOUNT(puStack_130);
                                        unaff_x26 = *(arg5 + (uStack_128 >> 3)) >> (uStack_128 & 7);
                                        unaff_x20 = unaff_x26 | 0x8000000000000000;
                                        if (uVar30 < uStack_1bc) goto code_r0x000191757290;
                                        uStack_190 = uVar15;
                                        puStack_180 = puVar16;
                                        uStack_148 = CONCAT44(uStack_148._4_4_,uVar31);
                                        uStack_140 = uVar22;
                                        puStack_130 = unaff_x20;
                                        uVar15 = uStack_1cc;
                                        if (uVar30 < uStack_1cc) {
                                            do {
                                                uVar20 = 0;
                                                iVar25 = 8;
                                                uVar33 = uVar30;
                                                do {
                                                    if (uStack_1cc <= uVar33) break;
                                                    uVar13 = *(&stack0xfffffffffffffe60 + uVar20 * 0x10);
                                                    uVar3 = *(iVar21 + (uVar13 & uVar18) * 2);
                                                    *(puStack_1b8 + (uVar20 | uVar30)) = uVar3 >> 8;
                                                    *(&stack0xfffffffffffffe60 + uVar20 * 0x10) =
                                                         uVar13 >> (uVar3 & 0x3f);
                                                    uVar20 = uVar20 + 1;
                                                    uVar33 = uVar33 + 1;
                                                    iVar25 = iVar25 + -1;
                                                } while (iVar25 != 0);
                                                uVar30 = uVar30 + 8;
                                                puVar16 = puStack_1b8;
                                            } while (uVar30 < uStack_1cc);
                                        }
                                        iVar25 = 0;
                                        puVar12[9] = uStack_158;
                                        puVar12[8] = uStack_160;
                                        puVar12[0xb] = uStack_148;
                                        puVar12[10] = uStack_150;
                                        puVar12[0xd] = uStack_138;
                                        puVar12[0xc] = uStack_140;
                                        puVar12[0xf] = uStack_128;
                                        puVar12[0xe] = puStack_130;
                                        puVar12[1] = uStack_198;
                                        *puVar12 = puStack_1a0;
                                        puVar12[3] = uStack_188;
                                        puVar12[2] = uStack_190;
                                        puVar12[5] = uStack_178;
                                        puVar12[4] = puStack_180;
                                        puVar12[7] = uStack_168;
                                        puVar12[6] = uStack_170;
                                        arg3 = puVar12;
                                        goto code_r0x000191757574;
                                    }
                                    uStack_140 = uVar22;
                                }
                            }
                        }
                    }
                }
            }
            goto code_r0x0001917575b0;
        }
        uVar15 = uStack_190;
        puVar16 = puStack_180;
code_r0x0001917575b0:
        uStack_148 = CONCAT44(uStack_148._4_4_,puVar28);
        iVar25 = 0xffffffff;
        arg3 = puStack_1a0;
        unaff_x20 = puVar28;
        uVar22 = uStack_140;
        unaff_x26 = puStack_130;
        uStack_190 = uVar15;
        puStack_180 = puVar16;
        goto code_r0x000191757574;
    }
code_r0x000191757570:
    iVar25 = 0xffffffff;
code_r0x000191757574:
    if (**0x1e02205c0 == iStack_100) {
        return iVar25;
    }
    auVar38 = func_0x0001980ec040(iVar25);
    iVar25 = auVar38._0_8_;
    uStack_1e8 = 0x1917576e4;
    puStack_248 = arg3;
    uStack_240 = unaff_x28;
    puStack_238 = unaff_x27;
    puStack_230 = unaff_x26;
    uStack_228 = uVar22;
    uStack_220 = unaff_x24;
    puStack_218 = arg5;
    iStack_210 = iVar21;
    puStack_208 = puVar29;
    puStack_200 = unaff_x20;
    uStack_1f8 = uVar24;
    puStack_1f0 = &stack0xffffffffffffff60;
    func_0x0001980ec1b0(puVar16,0x1917acdc0,0x8000);
    if (uVar15 != 0) {
        puVar12 = arg3;
        do {
            uVar24 = auVar38._8_8_;
            puVar27 = auVar38._0_8_;
            if (uVar24 < 0xc) goto code_r0x000191757870;
            uVar22 = uVar15;
            if (0xffff < uVar15) {
                uVar22 = 0x10000;
            }
            puVar1 = puVar27 + 3;
            puStack_250 = puVar1;
            func_0x000191750640(&stack0xfffffffffffffdb0,uVar24 - 0xc,&stack0xfffffffffffffdb8,arg3,uVar22,puVar16
                                ,0);
            if (puStack_248 - puVar12 < uVar22) {
                puStack_248 = puVar12 + uVar22;
                puStack_250 = puVar1;
code_r0x0001917577b8:
                puVar12 = puStack_248;
                *puVar27 = 0x2d347662;
                puVar27[1] = uVar22;
                iVar21 = (uVar24 - 8) - uVar22;
                if (uVar24 - 8 < uVar22) goto code_r0x000191757870;
                func_0x0001980ec180(puVar27 + 2,puStack_248 - uVar22,uVar22);
                puStack_250 = puVar27 + 2 + uVar22;
            }
            else {
                uVar20 = (puStack_250 - puVar1) + 0xc;
                if (puStack_250 == puVar1 || uVar22 + 8 <= uVar20) goto code_r0x0001917577b8;
                *puVar27 = 0x31347662;
                puVar27[1] = uVar22;
                puVar27[2] = puStack_250 - puVar1;
                iVar21 = uVar24 - uVar20;
                puVar12 = puStack_248;
            }
            auVar38._8_8_ = iVar21;
            auVar38._0_8_ = puStack_250;
            if (0x5fffffff < puVar12 - arg3) {
                iVar21 = 0;
                iVar23 = 0x1000;
                do {
                    uVar30 = puVar16[iVar21];
                    if (uVar30 != 0x80000000) {
                        uVar11 = 0x80000000;
                        if (uVar30 >> 0x1e != 0) {
                            uVar11 = uVar30 + 0xc0000000;
                        }
                        *(puVar16 + iVar21) = uVar11;
                    }
                    iVar21 = iVar21 + 1;
                    iVar23 = iVar23 + -1;
                } while (iVar23 != 0);
                arg3 = arg3 + 0x40000000;
            }
            uVar15 = uVar15 - uVar22;
        } while (uVar15 != 0);
    }
    if (auVar38._8_8_ < 4) {
code_r0x000191757870:
        iVar21 = 0;
    }
    else {
        *auVar38._0_8_ = 0x24347662;
        iVar21 = auVar38._0_8_ + (4 - iVar25);
    }
    return iVar21;
}

