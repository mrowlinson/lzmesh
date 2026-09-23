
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

int64_t fcn.191756098(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6,int64_t arg7,
                     int64_t arg8)

{
    uint *puVar1;
    uint32_t uVar2;
    uint32_t uVar3;
    uint32_t uVar4;
    uint8_t uVar5;
    uint16_t uVar6;
    uint16_t uVar7;
    uint16_t uVar8;
    uint16_t uVar9;
    uint16_t uVar10;
    uint16_t uVar11;
    uint16_t uVar12;
    uint16_t uVar13;
    uchar auVar14 [16];
    bool bVar15;
    uint64_t *puVar16;
    uint64_t uVar17;
    uint64_t *puVar18;
    uint64_t uVar19;
    uint64_t *puVar20;
    uint64_t uVar21;
    uint64_t uVar22;
    uint64_t uVar23;
    uint64_t uVar24;
    int iVar25;
    uint64_t uVar26;
    uint64_t uVar27;
    int16_t iVar28;
    uint32_t uVar29;
    int64_t iVar30;
    uint32_t uVar31;
    int64_t iVar32;
    int64_t iVar33;
    uint32_t uVar34;
    uint32_t uVar35;
    uint32_t uVar36;
    uint32_t uVar37;
    uint64_t uVar38;
    uint64_t unaff_x19;
    uint *puVar39;
    uchar *unaff_x20;
    uchar *puVar40;
    uint64_t *unaff_x21;
    uint64_t *puVar41;
    uint64_t *unaff_x22;
    uint64_t unaff_x23;
    uint64_t unaff_x24;
    uint64_t *unaff_x25;
    uint32_t uVar42;
    uchar *unaff_x26;
    uint64_t *unaff_x27;
    uint64_t unaff_x28;
    ulong uVar43;
    uint64_t uVar44;
    char cVar45;
    char cVar46;
    char cVar47;
    uchar auVar48 [16];
    uint *puStack_2e0;
    uint64_t *puStack_2d8;
    uint64_t uStack_2d0;
    uint64_t *puStack_2c8;
    uchar *puStack_2c0;
    uint64_t uStack_2b8;
    uint64_t uStack_2b0;
    uint64_t *puStack_2a8;
    int64_t iStack_2a0;
    uint64_t *puStack_298;
    uchar *puStack_290;
    uint64_t uStack_288;
    uchar *puStack_280;
    ulong uStack_278;
    uint64_t *puStack_268;
    uint32_t uStack_25c;
    uint64_t *puStack_258;
    uint32_t uStack_24c;
    uint64_t *puStack_248;
    uint64_t uStack_240;
    uchar *puStack_238;
    uint64_t *puStack_230;
    uint64_t uStack_228;
    uint64_t uStack_220;
    uint64_t uStack_218;
    uint64_t *puStack_210;
    uint64_t uStack_208;
    uint64_t uStack_200;
    uint64_t uStack_1f8;
    uint64_t uStack_1f0;
    uint64_t uStack_1e8;
    uint64_t uStack_1e0;
    uint64_t uStack_1d8;
    uint64_t uStack_1d0;
    uint64_t uStack_1c8;
    uchar *puStack_1c0;
    uint64_t uStack_1b8;
    uint uStack_1a8;
    int16_t iStack_1a4;
    int16_t aiStack_1a2 [5];
    ulong uStack_198;
    int64_t iStack_190;
    uint64_t uStack_180;
    uint64_t *puStack_178;
    uchar *puStack_170;
    uint64_t *puStack_168;
    uchar auStack_160 [16];
    uint64_t *puStack_150;
    uint64_t *puStack_148;
    uchar *puStack_140;
    uint64_t uStack_138;
    uchar *puStack_130;
    ulong uStack_128;
    uint8_t auStack_103 [11];
    int64_t iStack_f8;
    uint64_t uStack_f0;
    uint64_t *puStack_e8;
    uchar *puStack_e0;
    uint64_t *puStack_d8;
    uint64_t uStack_d0;
    uint64_t uStack_c8;
    uint64_t *puStack_c0;
    uint64_t *puStack_b8;
    uchar *puStack_b0;
    uint64_t uStack_a8;
    uchar *puStack_a0;
    ulong uStack_98;
    uint uStack_84;
    uint uStack_80;
    int16_t iStack_7c;
    int16_t iStack_7a;
    int64_t var_78h;
    ulong uStack_70;
    int64_t iStack_68;
    
    uVar22 = 0;
    iStack_68 = **0x1e02205c0;
    uVar26 = arg7 & 0xffffffff;
    _uStack_80 = 0;
    var_78h = 0;
    uStack_70 = 0;
    uVar27 = 8;
    do {
        if (*(arg6 + uVar22) != 0) {
            iVar32 = (*(arg6 + uVar22) & 0xff) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 1)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 2)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 3)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 4)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 5)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 6)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
            iVar32 = *(arg6 + (uVar22 | 7)) * 2;
            *(&stack0xffffffffffffff82 + iVar32) = *(&stack0xffffffffffffff82 + iVar32) + 1;
        }
        uVar27 = uVar27 + 8;
        uVar22 = uVar22 + 8;
    } while (uVar27 <= uVar26);
    iVar32 = arg1 + 0x400;
    uVar29 = arg7 & 0x1f8;
    uVar27 = uVar29;
    if (uVar29 != arg7) {
        iVar30 = uVar26 - uVar29;
        do {
            iVar33 = *(arg6 + uVar27) * 2;
            *(&stack0xffffffffffffff82 + iVar33) = *(&stack0xffffffffffffff82 + iVar33) + 1;
            uVar27 = uVar27 + 1;
            iVar30 = iVar30 + -1;
        } while (iVar30 != 0);
    }
    arg1 = arg1 + 0x200;
    iVar30 = 2;
    iVar33 = 9;
    iVar28 = iStack_7c;
    do {
        iVar30 = iVar30 + 1;
        iVar28 = *(&stack0xffffffffffffff80 + iVar30 * 2) + iVar28;
        *(&stack0xffffffffffffff80 + iVar30 * 2) = iVar28;
        iVar33 = iVar33 + -1;
    } while (iVar33 != 0);
    uStack_80 = uStack_70._6_2_;
    if (uStack_70._6_2_ == 0) {
code_r0x000191756328:
        iVar32 = 0xffffffff;
    }
    else {
        uVar27 = 0;
        do {
            uVar6 = *(&stack0xffffffffffffff80 + *(arg6 + uVar27) * 2);
            *(&stack0xffffffffffffff80 + *(arg6 + uVar27) * 2) = uVar6 + 1;
            *(iVar32 + uVar6) = uVar27;
            uVar27 = uVar27 + 1;
        } while (uVar26 != uVar27);
        uVar27 = *(arg6 + *(iVar32 + ((uStack_70 >> 0x20 & 0xffff) - 1)));
        if (uVar27 == 0) goto code_r0x000191756328;
        uVar22 = 0;
        uVar29 = 0;
        uVar26 = 1;
        do {
            uVar38 = *(&stack0xffffffffffffff80 + uVar26 * 2);
            if (uVar22 < uVar38) {
                uVar31 = 1 << (0x10U - uVar26 & 0x1f);
                arg6 = uVar31;
                iVar30 = uVar38 - uVar22;
                do {
                    uVar42 = (uVar29 & 0xaaaaaaaa) >> 1 | (uVar29 & 0x55555555) << 1;
                    uVar42 = (uVar42 & 0xcccccccc) >> 2 | (uVar42 & 0x33333333) << 2;
                    uVar42 = (uVar42 & 0xf0f0f0f0) >> 4 | (uVar42 & 0xf0f0f0f) << 4;
                    uVar42 = uVar26 * 0x1000 + (((uVar42 & 0xff00ff00) >> 8 | (uVar42 & 0xff00ff) << 8) & 0xffff);
                    arg8 = uVar42;
                    unaff_x19 = *(iVar32 + uVar22);
                    *(arg1 + unaff_x19 * 2) = uVar42;
                    uVar29 = uVar29 + uVar31;
                    uVar22 = uVar22 + 1;
                    iVar30 = iVar30 + -1;
                } while (iVar30 != 0);
                arg7 = 0;
                uVar22 = uVar38;
            }
            bVar15 = uVar26 != uVar27;
            uVar26 = uVar26 + 1;
        } while (bVar15);
        if (uVar29 != 0x10000) goto code_r0x000191756328;
        uVar29 = ((arg5 & 0xffffffffU) / 0x28) * 0x28;
        if (uVar29 == 0) {
            uVar27 = 0;
        }
        else {
            uStack_84 = arg5;
            uVar27 = 0;
            uVar31 = *(arg2 + 8);
            arg7 = *(arg2 + 0x20);
            arg6 = *(arg2 + 0x38);
            uVar42 = *(arg2 + 0x50);
            uVar37 = *(arg2 + 0x68);
            uVar36 = *(arg2 + 0x80);
            uVar35 = *(arg2 + 0x98);
            uVar34 = *(arg2 + 0xb0);
            do {
                uVar6 = *(arg1 + *(arg4 + uVar27) * 2);
                uVar5 = *(arg4 + (uVar27 | 1));
                *(arg3 + (uVar31 >> 3)) =
                     (uVar6 << (uVar31 & 7)) + (*(arg3 + (uVar31 >> 3)) & (-1 << (uVar31 & 7) ^ 0xffffffffU));
                uVar7 = *(arg1 + uVar5 * 2);
                uVar4 = arg7 & 7;
                uVar5 = *(arg4 + (uVar27 | 2));
                *(arg3 + (arg7 >> 3)) = (uVar7 << uVar4) + (*(arg3 + (arg7 >> 3)) & (-1 << uVar4 ^ 0xffffffffU));
                uVar8 = *(arg1 + uVar5 * 2);
                uVar4 = arg6 & 7;
                uVar5 = *(arg4 + (uVar27 | 3));
                *(arg3 + (arg6 >> 3)) = (uVar8 << uVar4) + (*(arg3 + (arg6 >> 3)) & (-1 << uVar4 ^ 0xffffffffU));
                uVar9 = *(arg1 + uVar5 * 2);
                uVar5 = *(arg4 + (uVar27 | 4));
                *(arg3 + (uVar42 >> 3)) =
                     (uVar9 << (uVar42 & 7)) + (*(arg3 + (uVar42 >> 3)) & (-1 << (uVar42 & 7) ^ 0xffffffffU));
                uVar10 = *(arg1 + uVar5 * 2);
                uVar5 = *(arg4 + (uVar27 | 5));
                *(arg3 + (uVar37 >> 3)) =
                     (uVar10 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                uVar11 = *(arg1 + uVar5 * 2);
                uVar5 = *(arg4 + (uVar27 | 6));
                *(arg3 + (uVar36 >> 3)) =
                     (uVar11 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                uVar12 = *(arg1 + uVar5 * 2);
                uVar5 = *(arg4 + (uVar27 | 7));
                *(arg3 + (uVar35 >> 3)) =
                     (uVar12 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                uVar13 = *(arg1 + uVar5 * 2);
                uVar31 = uVar31 + (uVar6 >> 0xc);
                iVar25 = uVar27;
                uVar27 = iVar25 + 8;
                uVar5 = *(arg4 + uVar27);
                *(arg3 + (uVar34 >> 3)) =
                     (uVar13 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                uVar6 = *(arg1 + uVar5 * 2);
                uVar2 = arg7 + (uVar7 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 1));
                *(arg3 + (uVar31 >> 3)) =
                     (uVar6 << (uVar31 & 7)) + (*(arg3 + (uVar31 >> 3)) & (-1 << (uVar31 & 7) ^ 0xffffffffU));
                uVar7 = *(arg1 + uVar5 * 2);
                uVar3 = arg6 + (uVar8 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 2));
                *(arg3 + (uVar2 >> 3)) =
                     (uVar7 << (uVar2 & 7)) + (*(arg3 + (uVar2 >> 3)) & (-1 << (uVar2 & 7) ^ 0xffffffffU));
                uVar8 = *(arg1 + uVar5 * 2);
                uVar42 = uVar42 + (uVar9 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 3));
                *(arg3 + (uVar3 >> 3)) =
                     (uVar8 << (uVar3 & 7)) + (*(arg3 + (uVar3 >> 3)) & (-1 << (uVar3 & 7) ^ 0xffffffffU));
                uVar9 = *(arg1 + uVar5 * 2);
                uVar37 = uVar37 + (uVar10 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 4));
                *(arg3 + (uVar42 >> 3)) =
                     (uVar9 << (uVar42 & 7)) + (*(arg3 + (uVar42 >> 3)) & (-1 << (uVar42 & 7) ^ 0xffffffffU));
                uVar10 = *(arg1 + uVar5 * 2);
                uVar36 = uVar36 + (uVar11 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 5));
                *(arg3 + (uVar37 >> 3)) =
                     (uVar10 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                uVar11 = *(arg1 + uVar5 * 2);
                uVar35 = uVar35 + (uVar12 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 6));
                *(arg3 + (uVar36 >> 3)) =
                     (uVar11 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                uVar12 = *(arg1 + uVar5 * 2);
                uVar34 = uVar34 + (uVar13 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 7));
                *(arg3 + (uVar35 >> 3)) =
                     (uVar12 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                uVar13 = *(arg1 + uVar5 * 2);
                uVar31 = uVar31 + (uVar6 >> 0xc);
                uVar27 = iVar25 + 0x10;
                uVar5 = *(arg4 + uVar27);
                *(arg3 + (uVar34 >> 3)) =
                     (uVar13 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                uVar6 = *(arg1 + uVar5 * 2);
                uVar2 = uVar2 + (uVar7 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 1));
                *(arg3 + (uVar31 >> 3)) =
                     (uVar6 << (uVar31 & 7)) + (*(arg3 + (uVar31 >> 3)) & (-1 << (uVar31 & 7) ^ 0xffffffffU));
                uVar7 = *(arg1 + uVar5 * 2);
                uVar3 = uVar3 + (uVar8 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 2));
                *(arg3 + (uVar2 >> 3)) =
                     (uVar7 << (uVar2 & 7)) + (*(arg3 + (uVar2 >> 3)) & (-1 << (uVar2 & 7) ^ 0xffffffffU));
                uVar8 = *(arg1 + uVar5 * 2);
                uVar42 = uVar42 + (uVar9 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 3));
                *(arg3 + (uVar3 >> 3)) =
                     (uVar8 << (uVar3 & 7)) + (*(arg3 + (uVar3 >> 3)) & (-1 << (uVar3 & 7) ^ 0xffffffffU));
                uVar9 = *(arg1 + uVar5 * 2);
                uVar37 = uVar37 + (uVar10 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 4));
                *(arg3 + (uVar42 >> 3)) =
                     (uVar9 << (uVar42 & 7)) + (*(arg3 + (uVar42 >> 3)) & (-1 << (uVar42 & 7) ^ 0xffffffffU));
                uVar10 = *(arg1 + uVar5 * 2);
                uVar36 = uVar36 + (uVar11 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 5));
                *(arg3 + (uVar37 >> 3)) =
                     (uVar10 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                uVar11 = *(arg1 + uVar5 * 2);
                uVar35 = uVar35 + (uVar12 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 6));
                *(arg3 + (uVar36 >> 3)) =
                     (uVar11 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                uVar12 = *(arg1 + uVar5 * 2);
                uVar34 = uVar34 + (uVar13 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 7));
                *(arg3 + (uVar35 >> 3)) =
                     (uVar12 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                uVar13 = *(arg1 + uVar5 * 2);
                uVar31 = uVar31 + (uVar6 >> 0xc);
                uVar27 = iVar25 + 0x18;
                uVar5 = *(arg4 + uVar27);
                *(arg3 + (uVar34 >> 3)) =
                     (uVar13 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                uVar6 = *(arg1 + uVar5 * 2);
                uVar2 = uVar2 + (uVar7 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 1));
                *(arg3 + (uVar31 >> 3)) =
                     (uVar6 << (uVar31 & 7)) + (*(arg3 + (uVar31 >> 3)) & (-1 << (uVar31 & 7) ^ 0xffffffffU));
                uVar7 = *(arg1 + uVar5 * 2);
                uVar3 = uVar3 + (uVar8 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 2));
                *(arg3 + (uVar2 >> 3)) =
                     (uVar7 << (uVar2 & 7)) + (*(arg3 + (uVar2 >> 3)) & (-1 << (uVar2 & 7) ^ 0xffffffffU));
                uVar8 = *(arg1 + uVar5 * 2);
                uVar42 = uVar42 + (uVar9 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 3));
                *(arg3 + (uVar3 >> 3)) =
                     (uVar8 << (uVar3 & 7)) + (*(arg3 + (uVar3 >> 3)) & (-1 << (uVar3 & 7) ^ 0xffffffffU));
                uVar9 = *(arg1 + uVar5 * 2);
                uVar37 = uVar37 + (uVar10 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 4));
                *(arg3 + (uVar42 >> 3)) =
                     (uVar9 << (uVar42 & 7)) + (*(arg3 + (uVar42 >> 3)) & (-1 << (uVar42 & 7) ^ 0xffffffffU));
                uVar10 = *(arg1 + uVar5 * 2);
                uVar36 = uVar36 + (uVar11 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 5));
                *(arg3 + (uVar37 >> 3)) =
                     (uVar10 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                uVar11 = *(arg1 + uVar5 * 2);
                uVar35 = uVar35 + (uVar12 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 6));
                *(arg3 + (uVar36 >> 3)) =
                     (uVar11 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                uVar12 = *(arg1 + uVar5 * 2);
                uVar34 = uVar34 + (uVar13 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 7));
                *(arg3 + (uVar35 >> 3)) =
                     (uVar12 << (uVar35 & 7)) + (*(arg3 + (uVar35 >> 3)) & (-1 << (uVar35 & 7) ^ 0xffffffffU));
                uVar13 = *(arg1 + uVar5 * 2);
                unaff_x26 = uVar13;
                uVar4 = uVar31 + (uVar6 >> 0xc);
                uVar27 = iVar25 + 0x20;
                uVar5 = *(arg4 + uVar27);
                *(arg3 + (uVar34 >> 3)) =
                     (unaff_x26 << (uVar34 & 7)) + (*(arg3 + (uVar34 >> 3)) & (-1 << (uVar34 & 7) ^ 0xffffffffU));
                uVar6 = *(arg1 + uVar5 * 2);
                uVar2 = uVar2 + (uVar7 >> 0xc);
                unaff_x28 = uVar27 | 1;
                uVar5 = *(arg4 + unaff_x28);
                uVar31 = uVar4 + (uVar6 >> 0xc);
                *(arg3 + (uVar4 >> 3)) =
                     (uVar6 << (uVar4 & 7)) + (*(arg3 + (uVar4 >> 3)) & (-1 << (uVar4 & 7) ^ 0xffffffffU));
                uVar6 = *(arg1 + uVar5 * 2);
                uVar3 = uVar3 + (uVar8 >> 0xc);
                unaff_x27 = uVar27 | 2;
                uVar5 = *(arg4 + unaff_x27);
                uVar42 = uVar42 + (uVar9 >> 0xc);
                *(arg3 + (uVar2 >> 3)) =
                     (uVar6 << (uVar2 & 7)) + (*(arg3 + (uVar2 >> 3)) & (-1 << (uVar2 & 7) ^ 0xffffffffU));
                uVar7 = *(arg1 + uVar5 * 2);
                uVar37 = uVar37 + (uVar10 >> 0xc);
                unaff_x25 = uVar27 | 3;
                uVar5 = *(arg4 + unaff_x25);
                uVar36 = uVar36 + (uVar11 >> 0xc);
                *(arg3 + (uVar3 >> 3)) =
                     (uVar7 << (uVar3 & 7)) + (*(arg3 + (uVar3 >> 3)) & (-1 << (uVar3 & 7) ^ 0xffffffffU));
                uVar8 = *(arg1 + uVar5 * 2);
                uVar35 = uVar35 + (uVar12 >> 0xc);
                uVar5 = *(arg4 + (uVar27 | 4));
                uVar34 = uVar34 + (uVar13 >> 0xc);
                arg8 = uVar34;
                *(arg3 + (uVar42 >> 3)) =
                     (uVar8 << (uVar42 & 7)) + (*(arg3 + (uVar42 >> 3)) & (-1 << (uVar42 & 7) ^ 0xffffffffU));
                uVar9 = *(arg1 + uVar5 * 2);
                uVar2 = uVar2 + (uVar6 >> 0xc);
                arg7 = uVar2;
                unaff_x24 = uVar27 | 5;
                uVar5 = *(arg4 + unaff_x24);
                uVar3 = uVar3 + (uVar7 >> 0xc);
                arg6 = uVar3;
                *(arg3 + (uVar37 >> 3)) =
                     (uVar9 << (uVar37 & 7)) + (*(arg3 + (uVar37 >> 3)) & (-1 << (uVar37 & 7) ^ 0xffffffffU));
                uVar6 = *(arg1 + uVar5 * 2);
                uVar42 = uVar42 + (uVar8 >> 0xc);
                *(arg3 + (uVar36 >> 3)) =
                     (uVar6 << (uVar36 & 7)) + (*(arg3 + (uVar36 >> 3)) & (-1 << (uVar36 & 7) ^ 0xffffffffU));
                uVar37 = uVar37 + (uVar9 >> 0xc);
                uVar4 = -1 << (uVar35 & 7);
                unaff_x23 = uVar4;
                uVar7 = *(arg1 + *(arg4 + (uVar27 | 6)) * 2);
                unaff_x22 = uVar7 << (uVar35 & 7);
                uVar5 = *(arg4 + (uVar27 | 7));
                uVar36 = uVar36 + (uVar6 >> 0xc);
                *(arg3 + (uVar35 >> 3)) = unaff_x22 + (*(arg3 + (uVar35 >> 3)) & (uVar4 ^ 0xffffffff));
                uVar6 = *(arg1 + uVar5 * 2);
                unaff_x19 = uVar34 >> 3;
                uVar35 = uVar35 + (uVar7 >> 0xc);
                uVar4 = -1 << (uVar34 & 7);
                unaff_x21 = uVar4;
                unaff_x20 = uVar6 << (uVar34 & 7);
                *(arg3 + unaff_x19) = unaff_x20 + (*(arg3 + unaff_x19) & (uVar4 ^ 0xffffffff));
                uVar34 = uVar34 + (uVar6 >> 0xc);
                uVar27 = iVar25 + 0x28U;
            } while (iVar25 + 0x28U < uVar29);
            *(arg2 + 8) = uVar31;
            *(arg2 + 0x20) = uVar2;
            *(arg2 + 0x38) = uVar3;
            *(arg2 + 0x50) = uVar42;
            *(arg2 + 0x68) = uVar37;
            *(arg2 + 0x80) = uVar36;
            *(arg2 + 0x98) = uVar35;
            *(arg2 + 0xb0) = uVar34;
            arg5 = arg5 & 0xffffffff;
        }
        if (uVar27 < arg5) {
            do {
                uVar22 = 0;
                iVar32 = 8;
                uVar26 = uVar27;
                do {
                    if ((arg5 & 0xffffffffU) <= uVar26) break;
                    uVar6 = *(arg1 + *(arg4 + (uVar22 | uVar27)) * 2);
                    iVar30 = arg2 + uVar22 * 0x18;
                    uVar29 = *(iVar30 + 8);
                    uVar31 = *(arg3 + (uVar29 >> 3));
                    arg8 = uVar31;
                    arg7 = uVar31 & (-1 << (uVar29 & 7) ^ 0xffffffffU);
                    arg6 = arg7 + (uVar6 << (uVar29 & 7));
                    *(arg3 + (uVar29 >> 3)) = arg6;
                    *(iVar30 + 8) = uVar29 + (uVar6 >> 0xc);
                    uVar22 = uVar22 + 1;
                    uVar26 = uVar26 + 1;
                    iVar32 = iVar32 + -1;
                } while (iVar32 != 0);
                uVar29 = uVar27 + 8;
                uVar27 = uVar29;
            } while (uVar29 < arg5);
        }
        iVar32 = 0;
    }
    auVar14._8_8_ = unaff_x23;
    auVar14._0_8_ = unaff_x24;
    if (**0x1e02205c0 == iStack_68) {
        return iVar32;
    }
    auVar48 = func_0x0001980ec040(iVar32);
    puVar18 = auVar48._8_8_;
    uStack_f0 = unaff_x28;
    puStack_e8 = unaff_x27;
    puStack_e0 = unaff_x26;
    puStack_d8 = unaff_x25;
    uStack_d0 = unaff_x24;
    uStack_c8 = unaff_x23;
    puStack_c0 = unaff_x22;
    puStack_b8 = unaff_x21;
    puStack_b0 = unaff_x20;
    uStack_a8 = unaff_x19;
    puStack_a0 = &stack0xfffffffffffffff0;
    uStack_98 = 0x191756bf4;
    iStack_f8 = **0x1e02205c0;
    if (arg6 * 8 < puVar18[1]) {
code_r0x000191756dbc:
        uVar27 = 0;
        if (**0x1e02205c0 == iStack_f8) {
            return 0;
        }
        uVar43 = 0x191756e00;
        auVar48 = func_0x0001980ec040();
        puVar18 = arg3;
        uVar22 = arg4;
    }
    else {
        iVar32 = 0;
        uVar29 = puVar18[1] + LZCOUNT(*puVar18);
        *(puVar18 + 1) = uVar29;
        uVar27 = *(arg5 + (uVar29 >> 3)) >> (uVar29 & 7) | 0x8000000000000000;
        iVar30 = 0xb;
        do {
            uVar5 = uVar27;
            uVar27 = uVar27 >> 3;
            (&stack0xfffffffffffffefd)[iVar32] = uVar5 & 7;
            iVar32 = iVar32 + 1;
            iVar30 = iVar30 + -1;
        } while (iVar30 != 0);
        *puVar18 = uVar27;
        unaff_x20 = arg6;
        unaff_x21 = arg5;
        unaff_x22 = arg3;
        auVar14 = auVar48;
        if (arg6 * 8 < uVar29) goto code_r0x000191756dbc;
        uVar29 = uVar29 + LZCOUNT(uVar27);
        *(puVar18 + 1) = uVar29;
        unaff_x26 = *(arg5 + (uVar29 >> 3)) >> (uVar29 & 7);
        *puVar18 = unaff_x26 >> 0x20 | 0x80000000;
        if (unaff_x26 == 0) goto code_r0x000191756dbc;
        cVar45 = POPCOUNT(unaff_x26 >> 8);
        cVar46 = POPCOUNT(unaff_x26 >> 0x10);
        cVar47 = POPCOUNT(unaff_x26 >> 0x18);
        unaff_x25 = auVar48._0_8_ + 0x810;
        unaff_x27 = auVar48._0_8_ + 0x910;
        puVar18 = unaff_x25;
        if (unaff_x26 != -1) {
            puVar18 = unaff_x27;
        }
        arg7 = &stack0xfffffffffffffefd;
        arg8 = 0xb;
        uVar43 = 0x191756d10;
        uVar22 = CONCAT41(CONCAT13(cVar47,CONCAT12(cVar46,CONCAT11(cVar45,POPCOUNT(unaff_x26)))) >> 8,
                          POPCOUNT(unaff_x26) + cVar45 + cVar46 + cVar47) << 3;
        uVar27 = arg4;
    }
    puVar16 = auVar48._8_8_;
    iVar32 = auVar48._0_8_;
    uVar24 = auVar14._0_8_;
    uStack_180 = unaff_x28;
    puStack_178 = unaff_x27;
    puStack_170 = unaff_x26;
    puStack_168 = unaff_x25;
    auStack_160 = auVar14;
    puStack_150 = unaff_x22;
    puStack_148 = unaff_x21;
    puStack_140 = unaff_x20;
    uStack_138 = uVar27;
    puStack_130 = &stack0xffffffffffffff60;
    uStack_128 = uVar43;
    uVar38 = 0;
    iStack_190 = **0x1e02205c0;
    uStack_1e8 = puVar16[9];
    uStack_1f0 = puVar16[8];
    uStack_1d8 = puVar16[0xb];
    uStack_1e0 = puVar16[10];
    uStack_1c8 = puVar16[0xd];
    uStack_1d0 = puVar16[0xc];
    uStack_1b8 = puVar16[0xf];
    puStack_1c0 = puVar16[0xe];
    uStack_228 = puVar16[1];
    puStack_230 = *puVar16;
    uStack_218 = puVar16[3];
    uStack_220 = puVar16[2];
    uStack_208 = puVar16[5];
    puStack_210 = puVar16[4];
    uStack_1f8 = puVar16[7];
    uStack_200 = puVar16[6];
    uVar23 = arg8 & 0xffffffff;
    _uStack_1a8 = 0;
    aiStack_1a2[1] = 0;
    aiStack_1a2[2] = 0;
    aiStack_1a2[3] = 0;
    aiStack_1a2[4] = 0;
    uStack_198 = 0;
    uVar26 = 8;
    do {
        if (*(arg7 + uVar38) != 0) {
            iVar30 = (*(arg7 + uVar38) & 0xff) * 2;
            auStack_160 = auVar14;
            *(&stack0xfffffffffffffe5a + iVar30) = *(&stack0xfffffffffffffe5a + iVar30) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 1)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 1)) * 2) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 2)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 2)) * 2) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 3)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 3)) * 2) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 4)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 4)) * 2) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 5)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 5)) * 2) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 6)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 6)) * 2) + 1;
            *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 7)) * 2) =
                 *(&stack0xfffffffffffffe5a + *(arg7 + (uVar38 | 7)) * 2) + 1;
            auVar14 = auStack_160;
        }
        uVar26 = uVar26 + 8;
        uVar38 = uVar38 + 8;
    } while (uVar26 <= uVar23);
    uVar26 = iVar32 + 0x910;
    iVar30 = ((arg8 & 0x1f8) - 8) + 8;
    auStack_160 = auVar14;
    if (iVar30 < arg8) {
        iVar33 = uVar23 - iVar30;
        do {
            *(&stack0xfffffffffffffe5a + *(arg7 + iVar30) * 2) = *(&stack0xfffffffffffffe5a + *(arg7 + iVar30) * 2) + 1;
            iVar30 = iVar30 + 1;
            iVar33 = iVar33 + -1;
        } while (iVar33 != 0);
    }
    iVar30 = 2;
    iVar33 = 9;
    iVar28 = iStack_1a4;
    do {
        iVar30 = iVar30 + 1;
        iVar28 = *(&stack0xfffffffffffffe58 + iVar30 * 2) + iVar28;
        *(&stack0xfffffffffffffe58 + iVar30 * 2) = iVar28;
        iVar33 = iVar33 + -1;
    } while (iVar33 != 0);
    uStack_1a8 = uStack_198._6_2_;
    puVar20 = arg5;
    puStack_248 = puVar18;
    puVar41 = puVar16;
    if (uStack_198._6_2_ != 0) {
        uVar38 = 0;
        do {
            uVar6 = *(&stack0xfffffffffffffe58 + *(arg7 + uVar38) * 2);
            *(&stack0xfffffffffffffe58 + *(arg7 + uVar38) * 2) = uVar6 + 1;
            *(uVar26 + uVar6) = uVar38;
            uVar38 = uVar38 + 1;
        } while (uVar23 != uVar38);
        uVar5 = *(arg7 + *(uVar26 + ((uStack_198 >> 0x20 & 0xffff) - 1)));
        unaff_x27 = uVar5;
        if (0xfffffff5 < uVar5 - 0xb) {
            puStack_238 = CONCAT44(puStack_238._4_4_,arg6);
            uStack_25c = uVar22;
            unaff_x26 = NULL;
            uVar27 = 0;
            unaff_x28 = 1;
            unaff_x20 = &stack0xfffffffffffffe58;
            uVar24 = 1;
            do {
                uVar6 = *(unaff_x20 + uVar24 * 2);
                uVar29 = uVar24;
                if (uVar6 != 0) {
                    if (uVar27 < uVar6) {
                        iVar30 = uVar6 - uVar27;
                        do {
                            uVar42 = unaff_x26;
                            uVar31 = (uVar42 & 0xaaaaaaaa) >> 1 | (uVar42 & 0x55555555) << 1;
                            uVar31 = (uVar31 & 0xcccccccc) >> 2 | (uVar31 & 0x33333333) << 2;
                            uVar31 = (uVar31 & 0xf0f0f0f0) >> 4 | (uVar31 & 0xf0f0f0f) << 4;
                            *(iVar32 + (((uVar31 & 0xff00ff00) >> 8 | (uVar31 & 0xff00ff) << 8) & 0xffff) * 2) =
                                 uVar24 + *(uVar26 + uVar27) * 0x100;
                            unaff_x26 = uVar42 + (1 << (0x10 - uVar29 & 0x1f));
                            uVar27 = uVar27 + 1;
                            iVar30 = iVar30 + -1;
                        } while (iVar30 != 0);
                        uVar27 = uVar6;
                    }
                    if (uVar29 == uVar5) goto code_r0x0001917570d0;
                    puVar18 = 2L << (uVar24 & 0x3f);
                    func_0x0001980ec180(iVar32 + (1 << (uVar29 & 0x1f)) * 2,iVar32);
                }
                uVar24 = uVar29 + 1;
            } while( true );
        }
    }
code_r0x000191757570:
    iVar30 = 0xffffffff;
code_r0x000191757574:
    if (**0x1e02205c0 == iStack_190) {
        return iVar30;
    }
    auVar48 = func_0x0001980ec040(iVar30);
    iVar30 = auVar48._0_8_;
    uStack_278 = 0x1917576e4;
    puStack_2d8 = puVar18;
    uStack_2d0 = unaff_x28;
    puStack_2c8 = unaff_x27;
    puStack_2c0 = unaff_x26;
    uStack_2b8 = uVar26;
    uStack_2b0 = uVar24;
    puStack_2a8 = arg5;
    iStack_2a0 = iVar32;
    puStack_298 = puVar41;
    puStack_290 = unaff_x20;
    uStack_288 = uVar27;
    puStack_280 = &stack0xfffffffffffffed0;
    func_0x0001980ec1b0(puVar20,0x1917acdc0,0x8000);
    if (uVar22 != 0) {
        puVar16 = puVar18;
        do {
            uVar27 = auVar48._8_8_;
            puVar39 = auVar48._0_8_;
            if (uVar27 < 0xc) goto code_r0x000191757870;
            uVar26 = uVar22;
            if (0xffff < uVar22) {
                uVar26 = 0x10000;
            }
            puVar1 = puVar39 + 3;
            puStack_2e0 = puVar1;
            func_0x000191750640(&stack0xfffffffffffffd20,uVar27 - 0xc,&stack0xfffffffffffffd28,puVar18,uVar26,
                                puVar20,0);
            if (puStack_2d8 - puVar16 < uVar26) {
                puStack_2d8 = puVar16 + uVar26;
                puStack_2e0 = puVar1;
code_r0x0001917577b8:
                puVar16 = puStack_2d8;
                *puVar39 = 0x2d347662;
                puVar39[1] = uVar26;
                iVar32 = (uVar27 - 8) - uVar26;
                if (uVar27 - 8 < uVar26) goto code_r0x000191757870;
                func_0x0001980ec180(puVar39 + 2,puStack_2d8 - uVar26,uVar26);
                puStack_2e0 = puVar39 + 2 + uVar26;
            }
            else {
                uVar38 = (puStack_2e0 - puVar1) + 0xc;
                if (puStack_2e0 == puVar1 || uVar26 + 8 <= uVar38) goto code_r0x0001917577b8;
                *puVar39 = 0x31347662;
                puVar39[1] = uVar26;
                puVar39[2] = puStack_2e0 - puVar1;
                iVar32 = uVar27 - uVar38;
                puVar16 = puStack_2d8;
            }
            auVar48._8_8_ = iVar32;
            auVar48._0_8_ = puStack_2e0;
            if (0x5fffffff < puVar16 - puVar18) {
                iVar32 = 0;
                iVar33 = 0x1000;
                do {
                    uVar29 = puVar20[iVar32];
                    if (uVar29 != 0x80000000) {
                        uVar31 = 0x80000000;
                        if (uVar29 >> 0x1e != 0) {
                            uVar31 = uVar29 + 0xc0000000;
                        }
                        *(puVar20 + iVar32) = uVar31;
                    }
                    iVar32 = iVar32 + 1;
                    iVar33 = iVar33 + -1;
                } while (iVar33 != 0);
                puVar18 = puVar18 + 0x8000000;
            }
            uVar22 = uVar22 - uVar26;
        } while (uVar22 != 0);
    }
    if (auVar48._8_8_ < 4) {
code_r0x000191757870:
        iVar32 = 0;
    }
    else {
        *auVar48._0_8_ = 0x24347662;
        iVar32 = auVar48._0_8_ + (4 - iVar30);
    }
    return iVar32;
code_r0x0001917570d0:
    if ((unaff_x26 == 0x10000) && (uVar5 != 0)) {
        puVar40 = uStack_1d8 & 0xffffffff;
        uVar38 = uStack_1c8 & 0xffffffff;
        if (uStack_228 <= puStack_238 * 8) {
            uVar29 = 0;
            uVar31 = puStack_238 * 8;
            uStack_24c = (uStack_25c / 0x28) * 0x28;
            uVar23 = ~(-1L << (unaff_x27 & 0x3f));
code_r0x000191757168:
            uStack_1c8._0_4_ = uVar38;
            uStack_228._0_4_ = uStack_228 + LZCOUNT(puStack_230);
            uVar24 = *(arg5 + (uStack_228 >> 3)) >> (uStack_228 & 7);
            puStack_230 = uVar24 | 0x8000000000000000;
            uVar22 = uStack_220;
            puVar20 = puStack_210;
            puStack_268 = puVar16;
            puStack_258 = arg5;
            if (uStack_218 <= uVar31) {
                uStack_218._0_4_ = uStack_218 + LZCOUNT(uStack_220);
                unaff_x27 = *(arg5 + (uStack_218 >> 3)) >> (uStack_218 & 7);
                uVar22 = unaff_x27 | 0x8000000000000000;
                if (uStack_208 <= uVar31) {
                    uStack_208._0_4_ = uStack_208 + LZCOUNT(puStack_210);
                    unaff_x28 = *(arg5 + (uStack_208 >> 3)) >> (uStack_208 & 7);
                    puVar20 = unaff_x28 | 0x8000000000000000;
                    if (uStack_1f8 <= uVar31) {
                        uStack_1f8._0_4_ = uStack_1f8 + LZCOUNT(uStack_200);
                        uVar27 = *(arg5 + (uStack_1f8 >> 3)) >> (uStack_1f8 & 7);
                        uStack_200 = uVar27 | 0x8000000000000000;
                        if (uStack_1e8 <= uVar31) {
                            uStack_1e8._0_4_ = uStack_1e8 + LZCOUNT(uStack_1f0);
                            uVar44 = *(arg5 + (uStack_1e8 >> 3)) >> (uStack_1e8 & 7);
                            uStack_1f0 = uVar44 | 0x8000000000000000;
                            if (puVar40 <= uVar31) {
                                uVar42 = puVar40 + LZCOUNT(uStack_1e0);
                                puVar40 = uVar42;
                                uVar17 = *(arg5 + (uVar42 >> 3)) >> (uVar42 & 7);
                                uStack_1e0 = uVar17 | 0x8000000000000000;
                                if (uStack_1c8 <= uVar31) {
                                    uStack_1c8._0_4_ = uStack_1c8 + LZCOUNT(uStack_1d0);
                                    uVar38 = uStack_1c8;
                                    puVar41 = *(arg5 + (uStack_1c8 >> 3)) >> (uStack_1c8 & 7);
                                    uVar26 = puVar41 | 0x8000000000000000;
                                    puStack_238 = puVar40;
                                    if (uStack_1b8 <= uVar31) {
                                        uStack_1b8._0_4_ = uStack_1b8 + LZCOUNT(puStack_1c0);
                                        unaff_x26 = *(arg5 + (uStack_1b8 >> 3)) >> (uStack_1b8 & 7);
                                        unaff_x20 = unaff_x26 | 0x8000000000000000;
                                        if (uVar29 < uStack_24c) goto code_r0x000191757290;
                                        uStack_220 = uVar22;
                                        puStack_210 = puVar20;
                                        uStack_1d8 = CONCAT44(uStack_1d8._4_4_,uVar42);
                                        uStack_1d0 = uVar26;
                                        puStack_1c0 = unaff_x20;
                                        uVar22 = uStack_25c;
                                        if (uVar29 < uStack_25c) {
                                            do {
                                                uVar38 = 0;
                                                iVar30 = 8;
                                                uVar44 = uVar29;
                                                do {
                                                    if (uStack_25c <= uVar44) break;
                                                    uVar17 = *(&stack0xfffffffffffffdd0 + uVar38 * 0x10);
                                                    uVar6 = *(iVar32 + (uVar17 & uVar23) * 2);
                                                    *(puStack_248 + (uVar38 | uVar29)) = uVar6 >> 8;
                                                    *(&stack0xfffffffffffffdd0 + uVar38 * 0x10) =
                                                         uVar17 >> (uVar6 & 0x3f);
                                                    uVar38 = uVar38 + 1;
                                                    uVar44 = uVar44 + 1;
                                                    iVar30 = iVar30 + -1;
                                                } while (iVar30 != 0);
                                                uVar29 = uVar29 + 8;
                                                puVar20 = puStack_248;
                                            } while (uVar29 < uStack_25c);
                                        }
                                        iVar30 = 0;
                                        puVar16[9] = uStack_1e8;
                                        puVar16[8] = uStack_1f0;
                                        puVar16[0xb] = uStack_1d8;
                                        puVar16[10] = uStack_1e0;
                                        puVar16[0xd] = uStack_1c8;
                                        puVar16[0xc] = uStack_1d0;
                                        puVar16[0xf] = uStack_1b8;
                                        puVar16[0xe] = puStack_1c0;
                                        puVar16[1] = uStack_228;
                                        *puVar16 = puStack_230;
                                        puVar16[3] = uStack_218;
                                        puVar16[2] = uStack_220;
                                        puVar16[5] = uStack_208;
                                        puVar16[4] = puStack_210;
                                        puVar16[7] = uStack_1f8;
                                        puVar16[6] = uStack_200;
                                        puVar18 = puVar16;
                                        goto code_r0x000191757574;
                                    }
                                    uStack_1d0 = uVar26;
                                }
                            }
                        }
                    }
                }
            }
            goto code_r0x0001917575b0;
        }
        uVar22 = uStack_220;
        puVar20 = puStack_210;
code_r0x0001917575b0:
        uStack_1d8 = CONCAT44(uStack_1d8._4_4_,puVar40);
        iVar30 = 0xffffffff;
        puVar18 = puStack_230;
        unaff_x20 = puVar40;
        uVar26 = uStack_1d0;
        unaff_x26 = puStack_1c0;
        uStack_220 = uVar22;
        puStack_210 = puVar20;
        goto code_r0x000191757574;
    }
    goto code_r0x000191757570;
code_r0x000191757290:
    uVar6 = *(iVar32 + (uVar24 & uVar23) * 2);
    uVar19 = puStack_230 >> (uVar6 & 0x3f);
    uVar7 = *(iVar32 + (unaff_x27 & uVar23) * 2);
    uVar22 = uVar22 >> (uVar7 & 0x3f);
    uVar8 = *(iVar32 + (unaff_x28 & uVar23) * 2);
    uVar21 = puVar20 >> (uVar8 & 0x3f);
    uVar9 = *(iVar32 + (uVar27 & uVar23) * 2);
    uStack_200 = uStack_200 >> (uVar9 & 0x3f);
    uVar10 = *(iVar32 + (uVar44 & uVar23) * 2);
    uStack_1f0 = uStack_1f0 >> (uVar10 & 0x3f);
    uVar11 = *(iVar32 + (uVar17 & uVar23) * 2);
    uStack_1e0 = uStack_1e0 >> (uVar11 & 0x3f);
    uVar12 = *(iVar32 + (puVar41 & uVar23) * 2);
    uVar13 = *(iVar32 + (unaff_x26 & uVar23) * 2);
    uVar26 = uVar26 >> (uVar12 & 0x3f);
    *(puStack_248 + uVar29) =
         CONCAT17(uVar13 >> 8,
                  CONCAT16(uVar12 >> 8,
                           CONCAT15(uVar11 >> 8,
                                    CONCAT14(uVar10 >> 8,
                                             CONCAT13(uVar9 >> 8,CONCAT12(uVar8 >> 8,CONCAT11(uVar7 >> 8,uVar6 >> 8))
                                                     )))));
    uVar44 = unaff_x20 >> (uVar13 & 0x3f);
    uVar6 = *(iVar32 + (uVar19 & uVar23) * 2);
    uVar19 = uVar19 >> (uVar6 & 0x3f);
    uVar7 = *(iVar32 + (uVar22 & uVar23) * 2);
    uVar22 = uVar22 >> (uVar7 & 0x3f);
    uVar8 = *(iVar32 + (uVar21 & uVar23) * 2);
    uVar21 = uVar21 >> (uVar8 & 0x3f);
    uVar9 = *(iVar32 + (uStack_200 & uVar23) * 2);
    uStack_200 = uStack_200 >> (uVar9 & 0x3f);
    uVar10 = *(iVar32 + (uStack_1f0 & uVar23) * 2);
    uStack_1f0 = uStack_1f0 >> (uVar10 & 0x3f);
    uVar11 = *(iVar32 + (uStack_1e0 & uVar23) * 2);
    uStack_1e0 = uStack_1e0 >> (uVar11 & 0x3f);
    uVar12 = *(iVar32 + (uVar26 & uVar23) * 2);
    uVar13 = *(iVar32 + (uVar44 & uVar23) * 2);
    uVar26 = uVar26 >> (uVar12 & 0x3f);
    *(puStack_248 + uVar29 + 8) =
         CONCAT17(uVar13 >> 8,
                  CONCAT16(uVar12 >> 8,
                           CONCAT15(uVar11 >> 8,
                                    CONCAT14(uVar10 >> 8,
                                             CONCAT13(uVar9 >> 8,CONCAT12(uVar8 >> 8,CONCAT11(uVar7 >> 8,uVar6 >> 8))
                                                     )))));
    uVar44 = uVar44 >> (uVar13 & 0x3f);
    uVar6 = *(iVar32 + (uVar19 & uVar23) * 2);
    uVar19 = uVar19 >> (uVar6 & 0x3f);
    uVar7 = *(iVar32 + (uVar22 & uVar23) * 2);
    uVar22 = uVar22 >> (uVar7 & 0x3f);
    uVar8 = *(iVar32 + (uVar21 & uVar23) * 2);
    uVar21 = uVar21 >> (uVar8 & 0x3f);
    uVar9 = *(iVar32 + (uStack_200 & uVar23) * 2);
    uStack_200 = uStack_200 >> (uVar9 & 0x3f);
    uVar10 = *(iVar32 + (uStack_1f0 & uVar23) * 2);
    uStack_1f0 = uStack_1f0 >> (uVar10 & 0x3f);
    uVar11 = *(iVar32 + (uStack_1e0 & uVar23) * 2);
    uStack_1e0 = uStack_1e0 >> (uVar11 & 0x3f);
    uVar12 = *(iVar32 + (uVar26 & uVar23) * 2);
    uVar13 = *(iVar32 + (uVar44 & uVar23) * 2);
    uVar26 = uVar26 >> (uVar12 & 0x3f);
    *(puStack_248 + uVar29 + 0x10) =
         CONCAT17(uVar13 >> 8,
                  CONCAT16(uVar12 >> 8,
                           CONCAT15(uVar11 >> 8,
                                    CONCAT14(uVar10 >> 8,
                                             CONCAT13(uVar9 >> 8,CONCAT12(uVar8 >> 8,CONCAT11(uVar7 >> 8,uVar6 >> 8))
                                                     )))));
    uVar44 = uVar44 >> (uVar13 & 0x3f);
    uVar6 = *(iVar32 + (uVar19 & uVar23) * 2);
    uVar19 = uVar19 >> (uVar6 & 0x3f);
    uVar7 = *(iVar32 + (uVar22 & uVar23) * 2);
    uVar22 = uVar22 >> (uVar7 & 0x3f);
    uVar8 = *(iVar32 + (uVar21 & uVar23) * 2);
    uVar21 = uVar21 >> (uVar8 & 0x3f);
    uVar9 = *(iVar32 + (uStack_200 & uVar23) * 2);
    uStack_200 = uStack_200 >> (uVar9 & 0x3f);
    uVar10 = *(iVar32 + (uStack_1f0 & uVar23) * 2);
    uStack_1f0 = uStack_1f0 >> (uVar10 & 0x3f);
    uVar11 = *(iVar32 + (uStack_1e0 & uVar23) * 2);
    uStack_1e0 = uStack_1e0 >> (uVar11 & 0x3f);
    uVar12 = *(iVar32 + (uVar26 & uVar23) * 2);
    uVar13 = *(iVar32 + (uVar44 & uVar23) * 2);
    uVar27 = uVar26 >> (uVar12 & 0x3f);
    *(puStack_248 + uVar29 + 0x18) =
         CONCAT17(uVar13 >> 8,
                  CONCAT16(uVar12 >> 8,
                           CONCAT15(uVar11 >> 8,
                                    CONCAT14(uVar10 >> 8,
                                             CONCAT13(uVar9 >> 8,CONCAT12(uVar8 >> 8,CONCAT11(uVar7 >> 8,uVar6 >> 8))
                                                     )))));
    uVar44 = uVar44 >> (uVar13 & 0x3f);
    uVar24 = uVar29 + 0x20;
    uVar6 = *(iVar32 + (uVar19 & uVar23) * 2);
    puStack_230 = uVar19 >> (uVar6 & 0x3f);
    uVar7 = *(iVar32 + (uVar22 & uVar23) * 2);
    puVar41 = uVar7;
    uStack_220 = uVar22 >> (puVar41 & 0x3f);
    uVar8 = *(iVar32 + (uVar21 & uVar23) * 2);
    puStack_210 = uVar21 >> (uVar8 & 0x3f);
    uVar9 = *(iVar32 + (uStack_200 & uVar23) * 2);
    uStack_200 = uStack_200 >> (uVar9 & 0x3f);
    uVar10 = *(iVar32 + (uStack_1f0 & uVar23) * 2);
    uStack_1f0 = uStack_1f0 >> (uVar10 & 0x3f);
    uVar11 = *(iVar32 + (uStack_1e0 & uVar23) * 2);
    unaff_x27 = uVar11;
    uStack_1e0 = uStack_1e0 >> (unaff_x27 & 0x3f);
    uVar12 = *(iVar32 + (uVar27 & uVar23) * 2);
    unaff_x28 = uVar12;
    uVar13 = *(iVar32 + (uVar44 & uVar23) * 2);
    uStack_1d0 = uVar27 >> (unaff_x28 & 0x3f);
    *(puStack_248 + uVar24) =
         CONCAT17(uVar13 >> 8,
                  CONCAT16(uVar12 >> 8,
                           CONCAT15(uVar11 >> 8,
                                    CONCAT14(uVar10 >> 8,
                                             CONCAT13(uVar9 >> 8,CONCAT12(uVar8 >> 8,CONCAT11(uVar7 >> 8,uVar6 >> 8))
                                                     )))));
    puStack_1c0 = uVar44 >> (uVar13 & 0x3f);
    uVar29 = uVar29 + 0x28;
    uVar22 = uStack_220;
    puVar20 = puStack_210;
    uStack_240 = uVar38;
    if (uVar31 < uStack_228) goto code_r0x0001917575b0;
    goto code_r0x000191757168;
}

