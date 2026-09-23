
//WARNING: Variable defined which should be unmapped: var_60h

uint64_t sym._pal_decode_buffer(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5)

{
    char *pcVar1;
    uint16_t *puVar2;
    uint32_t uVar3;
    uint32_t *puVar4;
    ulong *puVar5;
    uint8_t uVar6;
    char cVar7;
    code cVar8;
    code cVar9;
    code cVar10;
    uint16_t uVar11;
    uint16_t uVar12;
    uint16_t uVar13;
    uint32_t uVar14;
    uint8_t uVar15;
    bool bVar16;
    int iVar17;
    uint64_t uVar18;
    uint32_t uVar19;
    uint64_t uVar20;
    uint64_t uVar21;
    uint64_t uVar22;
    uint64_t uVar23;
    uint64_t uVar24;
    uint32_t uVar25;
    uint64_t uVar26;
    uint64_t uVar27;
    uint32_t uVar28;
    uint64_t uVar29;
    uint32_t uVar30;
    uint64_t uVar31;
    uint32_t *puVar32;
    uint32_t *puVar33;
    int64_t iVar34;
    uint32_t uVar35;
    uint8_t *puVar36;
    uint32_t uVar37;
    uint64_t *puVar38;
    uint32_t *puVar39;
    uint32_t *puVar40;
    ulong *puVar41;
    uint32_t uVar42;
    uint32_t *puVar43;
    ulong *puVar44;
    uint32_t uVar45;
    uint64_t uVar46;
    uint64_t uVar47;
    uint32_t *puVar48;
    uint64_t uVar49;
    uint32_t *puVar50;
    uint64_t uVar51;
    uint32_t *puVar52;
    int iVar53;
    uint64_t uVar54;
    uint32_t *puVar55;
    ulong uVar56;
    uchar auStack_170 [8];
    uchar auStack_168 [8];
    ulong uStack_160;
    ulong uStack_158;
    uint32_t uStack_150;
    uint uStack_14c;
    ulong uStack_148;
    uint uStack_140;
    uint uStack_13c;
    ulong uStack_138;
    uint uStack_130;
    uint uStack_12c;
    ulong uStack_128;
    ulong uStack_120;
    uint uStack_118;
    uint32_t uStack_114;
    ulong uStack_110;
    ulong uStack_108;
    uint64_t uStack_100;
    uint64_t uStack_f0;
    uint32_t auStack_e8 [2];
    int64_t var_bp_e0h;
    int32_t var_bp_d8h;
    uint uStack_d4;
    int64_t var_bp_d0h;
    int32_t var_bp_c8h;
    uint uStack_c4;
    int64_t var_c0h;
    int32_t var_bp_b8h;
    uint uStack_b4;
    int64_t var_bp_b0h;
    int32_t var_a8h;
    uint uStack_a4;
    int64_t var_a0h;
    int32_t var_98h;
    uint uStack_94;
    int64_t var_bp_90h;
    int32_t var_bp_88h;
    uint uStack_84;
    int64_t var_bp_80h;
    int32_t var_bp_78h;
    uint uStack_74;
    int64_t var_bp_70h;
    int32_t var_bp_68h;
    int64_t var_60h;
    
    var_bp_70h = *_reloc.__stack_chk_guard;
    uStack_120 = CONCAT44(uStack_120._4_4_,uStack_120);
    uStack_128 = CONCAT44(uStack_128._4_4_,uStack_128);
    uStack_138 = CONCAT44(uStack_138._4_4_,uStack_138);
    uStack_148 = CONCAT44(uStack_148._4_4_,uStack_148);
    if ((arg4 | arg2) >> 0x1f == 0) {
        uStack_114 = 0;
        uStack_118 = 0;
        uStack_12c = 0;
        uStack_108 = 0;
        uStack_110 = 0;
        uStack_130 = 0;
        uStack_13c = 0;
        uStack_140 = 0;
        uStack_14c = 0;
        uStack_150 = 1;
        auStack_168 = *0x7b450;
        auStack_170 = *0x7b448;
        uStack_158 = *0x7b460;
        uStack_160 = *0x7b458;
        uStack_120 = arg3;
        uStack_128 = NULL;
        uStack_138 = NULL;
        uStack_148 = NULL;
        if (arg2 != 0) {
            uVar35 = 0;
            uVar31 = arg5 + 0x1fU & 0xffffffffffffffe0;
            puVar32 = uVar31 + 0xa20;
            uVar54 = 0;
            uStack_148 = NULL;
            uStack_138 = NULL;
            uStack_128 = NULL;
code_r0x0001ad00:
            uVar28 = arg4;
            if (uVar28 <= uVar35) goto code_r0x0001b9ac;
            pcVar1 = arg3 + uVar35;
            cVar7 = *pcVar1;
            if (cVar7 == -1) {
                uVar29 = uVar54;
            }
            else {
                uVar37 = uVar35 + 5;
                if (uVar28 < uVar37) goto code_r0x0001b9ac;
                uVar30 = *(pcVar1 + 1);
                if (uVar30 < 1) goto code_r0x0001b9ac;
                iVar53 = uVar54;
                uVar19 = arg2;
                if (cVar7 == '\0') {
                    uVar35 = uVar28 - uVar37;
                    if (uVar19 - iVar53 <= uVar28 - uVar37) {
                        uVar35 = uVar19 - iVar53;
                    }
                    if (uVar35 <= uVar30) {
                        uVar30 = uVar35;
                    }
                    sym.imp.memcpy(arg1 + uVar54,arg3 + uVar37,uVar30);
                    uVar35 = uVar30 + uVar37;
                    uVar30 = uVar30 + iVar53;
                    goto code_r0x0001aed0;
                }
                if (arg4 < uVar35 + 9) goto code_r0x0001b9ac;
                uVar12 = *(pcVar1 + 5);
                uVar37 = uVar35 + uVar12;
                uStack_108 = CONCAT44(uStack_108._4_4_,uVar37);
                uVar13 = *(pcVar1 + 7);
                uVar3 = uVar35 + uVar13;
                uStack_118 = uVar35 + 9;
                uVar29 = 0;
                uStack_114 = uVar3;
                if ((cVar7 == '\x01') && (uVar3 + 0xb <= uVar28)) {
                    uVar29 = 0;
                    if (8 < uVar12) {
                        uVar28 = uVar12;
                        uVar35 = uVar13;
                        if ((uVar28 < uVar13 || uVar28 == uVar35) && (uVar35 < uVar30)) {
                            puVar2 = arg3 + uVar3;
                            uVar12 = puVar2[1];
                            if (uVar12 != 0) {
                                uVar13 = puVar2[4];
                                if (uVar12 <= uVar30 && uVar13 <= uVar12) {
                                    if (puVar2[2] <= uVar30) {
                                        uVar11 = puVar2[3];
                                        if (uVar11 <= uVar30) {
                                            uVar29 = puVar32 + uVar13 * 4 + 0x1f & 0xffffffffffffffe0;
                                            uVar46 = uVar29 + uVar13 + 0x1f & 0xffffffffffffffe0;
                                            puVar43 = uVar46 + puVar2[2] + 0x1f & 0xffffffffffffffe0;
                                            uStack_130 = uVar29;
                                            uStack_12c = uVar29 >> 0x20;
                                            puVar48 = puVar43 + uVar11 + 0x1f & 0xffffffffffffffe0;
                                            uStack_140 = uVar46;
                                            uStack_13c = uVar46 >> 0x20;
                                            uStack_100 = uVar31;
                                            uStack_128 = puVar32;
                                            uStack_138 = puVar43;
                                            uStack_148 = puVar48;
                                            if (puVar48 + (uVar12 - arg5) < 0x10001) {
                                                _var_bp_88h = 0;
                                                var_bp_90h = 0;
                                                _var_bp_78h = 0;
                                                var_bp_80h = 0;
                                                _var_a8h = 0;
                                                var_bp_b0h = 0;
                                                _var_98h = 0;
                                                var_a0h = 0;
                                                _var_bp_c8h = 0;
                                                var_bp_d0h = 0;
                                                _var_bp_b8h = 0;
                                                var_c0h = 0;
                                                auStack_e8[0] = 0;
                                                auStack_e8[1] = 0;
                                                uStack_f0 = 0;
                                                _var_bp_d8h = 0;
                                                var_bp_e0h = 0;
                                                uVar35 = uVar35 - uVar28;
                                                uVar29 = 0;
                                                if (uVar35 != 0) {
                                                    uVar29 = uVar37;
                                                }
                                                uStack_110 = arg3 + uVar29;
                                                if (uVar35 == 0) {
                                                    iVar34 = 8;
                                                    puVar33 = auStack_e8;
                                                    do {
                                                        puVar33[-2] = 0xffffffff;
                                                        puVar33[-1] = 0xffffffff;
                                                        puVar33[0] = 0;
                                                        puVar33[1] = 0;
                                                        puVar33 = puVar33 + 4;
                                                        iVar34 = iVar34 + -1;
                                                    } while (iVar34 != 0);
                                                    uVar28 = 0;
code_r0x0001af84:
                                                    uStack_108 = CONCAT44(uVar28,uVar37);
                                                    iVar17 = sym._PalDecoderFetchStream
                                                                       (auStack_170,&uStack_f0,puVar43,uVar11,
                                                                        *puVar2 & 7);
                                                    if (-1 < iVar17) {
                                                        iVar17 = sym._PalDecoderFetchStream
                                                                           (auStack_170,&uStack_f0,uStack_148,
                                                                            puVar2[1],*puVar2 >> 3 & 7);
                                                        if (-1 < iVar17) {
                                                            iVar17 = sym._PalDecoderFetchStream
                                                                               (auStack_170,&uStack_f0,
                                                                                CONCAT44(uStack_13c,uStack_140),
                                                                                puVar2[2],*puVar2 >> 6 & 7);
                                                            if (-1 < iVar17) {
                                                                iVar17 = sym._PalDecoderFetchStream
                                                                                   (auStack_170,&uStack_f0,
                                                                                    CONCAT44(uStack_12c,uStack_130),
                                                                                    puVar2[4],*puVar2 >> 9 & 7);
                                                                if (-1 < iVar17) {
                                                                    uVar12 = puVar2[4];
                                                                    if (uVar12 != 0) {
                                                                        if (uStack_108._4_4_ * 8 < auStack_e8[0])
                                                                        goto code_r0x0001b9ec;
                                                                        uVar28 = uStack_108._4_4_ * 8;
                                                                        uVar37 = uVar12 & 0xfff0 | 8;
                                                                        puVar33 = uStack_128 + 8;
                                                                        uVar29 = 8;
                                                                        uVar35 = auStack_e8[0];
                                                                        while( true ) {
                                                                            uVar35 = uVar35 + LZCOUNT(uStack_f0);
                                                                            auStack_e8[0] = uVar35;
                                                                            uVar26 = *(uStack_110 + (uVar35 >> 3)) >>
                                                                                     (uVar35 & 7);
                                                                            uStack_f0 = uVar26 | 0x8000000000000000;
                                                                            if (uVar28 < var_bp_d8h)
                                                                            goto code_r0x0001b9ec;
                                                                            uVar30 = var_bp_d8h + LZCOUNT(var_bp_e0h);
                                                                            _var_bp_d8h = CONCAT44(uStack_d4,uVar30);
                                                                            uVar23 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_bp_e0h = uVar23 | 0x8000000000000000;
                                                                            if (uVar28 < var_bp_c8h)
                                                                            goto code_r0x0001b9ec;
                                                                            uVar30 = var_bp_c8h + LZCOUNT(var_bp_d0h);
                                                                            _var_bp_c8h = CONCAT44(uStack_c4,uVar30);
                                                                            uVar21 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_bp_d0h = uVar21 | 0x8000000000000000;
                                                                            if (uVar28 < var_bp_b8h)
                                                                            goto code_r0x0001b9ec;
                                                                            uVar30 = var_bp_b8h + LZCOUNT(var_c0h);
                                                                            _var_bp_b8h = CONCAT44(uStack_b4,uVar30);
                                                                            uVar20 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_c0h = uVar20 | 0x8000000000000000;
                                                                            if (uVar28 < var_a8h) goto code_r0x0001b9ec;
                                                                            uVar30 = var_a8h + LZCOUNT(var_bp_b0h);
                                                                            _var_a8h = CONCAT44(uStack_a4,uVar30);
                                                                            uVar18 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_bp_b0h = uVar18 | 0x8000000000000000;
                                                                            if (uVar28 < var_98h) goto code_r0x0001b9ec;
                                                                            uVar30 = var_98h + LZCOUNT(var_a0h);
                                                                            _var_98h = CONCAT44(uStack_94,uVar30);
                                                                            uVar49 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_a0h = uVar49 | 0x8000000000000000;
                                                                            if (uVar28 < var_bp_88h)
                                                                            goto code_r0x0001b9ec;
                                                                            uVar30 = var_bp_88h + LZCOUNT(var_bp_90h);
                                                                            _var_bp_88h = CONCAT44(uStack_84,uVar30);
                                                                            uVar47 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_bp_90h = uVar47 | 0x8000000000000000;
                                                                            if (uVar28 < var_bp_78h)
                                                                            goto code_r0x0001b9ec;
                                                                            uVar30 = var_bp_78h + LZCOUNT(var_bp_80h);
                                                                            _var_bp_78h = CONCAT44(uStack_74,uVar30);
                                                                            uVar51 = *(uStack_110 + (uVar30 >> 3)) >>
                                                                                     (uVar30 & 7);
                                                                            var_bp_80h = uVar51 | 0x8000000000000000;
                                                                            if (uVar12 < uVar29) break;
                                                                            puVar36 = CONCAT44(uStack_12c,uStack_130) +
                                                                                      uVar29;
                                                                            uVar6 = puVar36[-8] >> 3;
                                                                            uVar27 = uStack_f0 >> uVar6;
                                                                            uStack_f0 = uVar27;
                                                                            puVar33[-8] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-8] & 7) +
                                                                                          (uVar26 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-7] >> 3;
                                                                            uVar24 = var_bp_e0h >> uVar6;
                                                                            var_bp_e0h = uVar24;
                                                                            puVar33[-7] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-7] & 7) +
                                                                                          (uVar23 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-6] >> 3;
                                                                            uVar22 = var_bp_d0h >> uVar6;
                                                                            var_bp_d0h = uVar22;
                                                                            puVar33[-6] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-6] & 7) +
                                                                                          (uVar21 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-5] >> 3;
                                                                            uVar23 = var_c0h >> uVar6;
                                                                            var_c0h = uVar23;
                                                                            puVar33[-5] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-5] & 7) +
                                                                                          (uVar20 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-4] >> 3;
                                                                            uVar26 = var_bp_b0h >> uVar6;
                                                                            var_bp_b0h = uVar26;
                                                                            puVar33[-4] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-4] & 7) +
                                                                                          (uVar18 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-3] >> 3;
                                                                            uVar18 = var_a0h >> uVar6;
                                                                            var_a0h = uVar18;
                                                                            puVar33[-3] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-3] & 7) +
                                                                                          (uVar49 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-2] >> 3;
                                                                            uVar20 = var_bp_90h >> uVar6;
                                                                            var_bp_90h = uVar20;
                                                                            puVar33[-2] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-2] & 7) +
                                                                                          (uVar47 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            uVar6 = puVar36[-1] >> 3;
                                                                            uVar21 = var_bp_80h >> uVar6;
                                                                            var_bp_80h = uVar21;
                                                                            puVar33[-1] = ((8 << uVar6 & 0xfffffff8U |
                                                                                           puVar36[-1] & 7) +
                                                                                          (uVar51 & (-1 << uVar6 ^
                                                                                                    0xffffffffU)) * 8) -
                                                                                          7;
                                                                            if (uVar12 < uVar29 + 8)
                                                                            goto code_r0x0001b4f4;
                                                                            uVar6 = *puVar36 >> 3;
                                                                            uStack_f0 = uVar27 >> uVar6;
                                                                            *puVar33 = ((8 << uVar6 & 0xfffffff8U |
                                                                                        *puVar36 & 7) +
                                                                                       (uVar27 & (-1 << uVar6 ^
                                                                                                 0xffffffffU)) * 8) - 7;
                                                                            uVar6 = puVar36[1] >> 3;
                                                                            var_bp_e0h = uVar24 >> uVar6;
                                                                            puVar33[1] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[1] & 7) +
                                                                                         (uVar24 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar6 = puVar36[2] >> 3;
                                                                            var_bp_d0h = uVar22 >> uVar6;
                                                                            puVar33[2] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[2] & 7) +
                                                                                         (uVar22 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar6 = puVar36[3] >> 3;
                                                                            var_c0h = uVar23 >> uVar6;
                                                                            puVar33[3] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[3] & 7) +
                                                                                         (uVar23 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar6 = puVar36[4] >> 3;
                                                                            var_bp_b0h = uVar26 >> uVar6;
                                                                            puVar33[4] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[4] & 7) +
                                                                                         (uVar26 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar6 = puVar36[5] >> 3;
                                                                            var_a0h = uVar18 >> uVar6;
                                                                            puVar33[5] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[5] & 7) +
                                                                                         (uVar18 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar6 = puVar36[6] >> 3;
                                                                            var_bp_90h = uVar20 >> uVar6;
                                                                            puVar33[6] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[6] & 7) +
                                                                                         (uVar20 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar6 = puVar36[7] >> 3;
                                                                            var_bp_80h = uVar21 >> uVar6;
                                                                            puVar33[7] = ((8 << uVar6 & 0xfffffff8U |
                                                                                          puVar36[7] & 7) +
                                                                                         (uVar21 & (-1 << uVar6 ^
                                                                                                   0xffffffffU)) * 8) -
                                                                                         7;
                                                                            uVar29 = uVar29 + 0x10;
                                                                            puVar33 = puVar33 + 0x10;
                                                                            if (uVar28 < uVar35) goto code_r0x0001b9ec;
                                                                        }
                                                                        uVar37 = uVar29 - 8;
code_r0x0001b4f4:
                                                                        uVar35 = uVar12 - uVar37;
                                                                        uVar29 = uVar35;
                                                                        if (uVar37 <= uVar12 && uVar35 != 0) {
                                                                            puVar33 = uStack_128 + uVar37;
                                                                            puVar36 = CONCAT44(uStack_12c,uStack_130) +
                                                                                      uVar37;
                                                                            puVar38 = &uStack_f0;
                                                                            do {
                                                                                uVar6 = *puVar36;
                                                                                uVar15 = uVar6 >> 3;
                                                                                uVar26 = *puVar38;
                                                                                *puVar38 = uVar26 >> uVar15;
                                                                                *puVar33 = ((8 << uVar15 & 0xfffffff8U |
                                                                                            uVar6 & 7) +
                                                                                           (uVar26 & (-1 << uVar15 ^
                                                                                                     0xffffffffU)) * 8)
                                                                                           - 7;
                                                                                uVar29 = uVar29 - 1;
                                                                                puVar33 = puVar33 + 1;
                                                                                puVar36 = puVar36 + 1;
                                                                                puVar38 = puVar38 + 2;
                                                                            } while (uVar29 != 0);
                                                                        }
                                                                    }
                                                                    uVar12 = puVar2[1];
                                                                    uVar30 = *(pcVar1 + 1) + iVar53;
                                                                    uVar28 = uVar30;
                                                                    if (uVar19 <= uVar30) {
                                                                        uVar28 = uVar19;
                                                                    }
                                                                    uVar37 = 0;
                                                                    if (0xe < uVar28) {
                                                                        uVar37 = uVar28 - 0xf;
                                                                    }
                                                                    puVar33 = uStack_138;
                                                                    if (iVar53 == 0) {
                                                                        puVar33 = uStack_138 + 1;
                                                                        uVar35 = *uStack_138;
                                                                        uStack_138._0_4_ = SUB84(puVar33,0);
                                                                        uStack_138._4_4_ = puVar33 >> 0x20;
                                                                        *arg1 = uVar35;
                                                                        uVar54 = 1;
                                                                    }
                                                                    uVar29 = 0;
                                                                    uStack_138 = puVar33;
                                                                    if (uVar12 != 0) {
                                                                        puVar4 = uStack_148 + uVar12;
                                                                        if (uStack_128 < puVar4) {
                                                                            uVar35 = uVar3 + 10;
                                                                            puVar40 = CONCAT44(uStack_13c,uStack_140);
                                                                            puVar39 = uStack_148;
                                                                            puVar52 = uStack_128;
                                                                            do {
                                                                                puVar50 = puVar39 + 1;
                                                                                uVar6 = *puVar39;
                                                                                uStack_150 = *puVar52;
                                                                                if (puVar4 <= puVar40)
                                                                                goto code_r0x0001b9ec;
                                                                                uVar3 = uVar6 >> 3 & 3;
                                                                                bVar16 = (uVar6 & 0x20) != 0;
                                                                                if (bVar16) {
                                                                                    uVar3 = 4;
                                                                                }
                                                                                uVar25 = 7;
                                                                                if (bVar16) {
                                                                                    uVar25 = 0x1f;
                                                                                }
                                                                                uVar45 = (uVar6 >> 6) - 3;
                                                                                puVar39 = puVar40 + 1;
                                                                                uVar42 = *puVar40;
                                                                                if (uVar45 != 0) {
                                                                                    puVar39 = puVar40;
                                                                                    uVar42 = uVar45;
                                                                                }
                                                                                puVar40 = puVar39;
                                                                                if (uVar42 == 0xff) {
                                                                                    puVar40 = puVar39 + 1;
                                                                                    uVar42 = *puVar39;
                                                                                }
                                                                                uVar14 = (uVar25 & uVar6) - uVar25;
                                                                                puVar39 = puVar40 + 1;
                                                                                uVar45 = *puVar40;
                                                                                if (uVar14 != 0) {
                                                                                    puVar39 = puVar40;
                                                                                    uVar45 = uVar14;
                                                                                }
                                                                                puVar40 = puVar39;
                                                                                if (uVar45 == 0xff) {
                                                                                    puVar40 = puVar39 + 1;
                                                                                    uVar45 = *puVar39;
                                                                                }
                                                                                uVar42 = uVar42 + 3;
                                                                                iVar34 = uVar3 * 4;
                                                                                uVar3 = *(&uStack_160 + iVar34);
                                                                                uVar29 = uVar3;
                                                                                uVar56 = *(auStack_170 + iVar34);
                                                                                *(auStack_168 + iVar34 + 4) =
                                                                                     *(auStack_168 + iVar34);
                                                                                *(auStack_170 + iVar34 + 4) = uVar56;
                                                                                uStack_160 = CONCAT44(uStack_160._4_4_,
                                                                                                      uVar3);
                                                                                puVar55 = puVar33 + uVar42;
                                                                                if (puVar4 <= puVar55)
                                                                                goto code_r0x0001b9ec;
                                                                                puVar52 = puVar52 + ((uVar6 & 0x20) >> 3
                                                                                                    );
                                                                                uVar25 = uVar25 + uVar45 + 2;
                                                                                iVar53 = uVar54;
                                                                                uVar45 = uVar42 + iVar53;
                                                                                puVar41 = arg1 + uVar54;
                                                                                if (uVar45 + uVar25 < uVar37) {
                                                                                    uVar56 = *puVar33;
                                                                                    puVar41[1] = *(puVar33 + 2);
                                                                                    *puVar41 = uVar56;
                                                                                    puVar5 = arg1 + uVar45;
                                                                                    while (puVar41 = puVar41 + 2,
                                                                                          puVar41 < puVar5) {
                                                                                        uVar56 = *(puVar33 + 4);
                                                                                        puVar41[1] = *(puVar33 + 6);
                                                                                        *puVar41 = uVar56;
                                                                                        puVar33 = puVar33 + 4;
                                                                                    }
                                                                                    if (uVar45 < uVar3)
                                                                                    goto code_r0x0001b9ec;
                                                                                    if (uVar3 < 0x10) {
                                                                                        cVar8 = 
                                                            sym.PalCopyFirst16_unsigned_char__unsigned_int___clone_.__ZL14PalCopyFirst16Phj.rep_distance8
                                                            [uVar29];
                                                            cVar9 = 
                                                            sym.PalCopyFirst16_unsigned_char__unsigned_int___clone_.__ZL14PalCopyFirst16Phj.rep_distance
                                                            [uVar29];
                                                            puVar41 = puVar5 - uVar29;
                                                            *puVar5 = *puVar41;
                                                            if (uVar3 < 8) {
                                                                cVar10 = 
                                                            sym.PalCopyFirst16_unsigned_char__unsigned_int___clone_.__ZL14PalCopyFirst16Phj.rep_distance4
                                                            [uVar29];
                                                            if (uVar3 < 4) {
                                                                *(puVar5 + 1) = *(puVar41 + 1);
                                                                *(puVar5 + 2) = *(puVar41 + 2);
                                                                *(puVar5 + 3) = *(puVar41 + 3);
                                                            }
                                                            *(puVar5 + 4) = *(puVar5 + (4 - cVar10));
                                                            }
                                                            puVar5[1] = *(puVar5 + (8 - cVar8));
                                                            uVar29 = cVar9;
                                                            }
                                                            else {
                                                                uVar56 = *(puVar5 - uVar29);
                                                                puVar5[1] = (puVar5 - uVar29)[1];
                                                                *puVar5 = uVar56;
                                                            }
                                                            if (0x10 < uVar25) {
                                                                puVar41 = puVar5 + 2;
                                                                do {
                                                                    uVar56 = *(puVar41 - uVar29);
                                                                    puVar44 = puVar41 + 2;
                                                                    puVar41[1] = (puVar41 - uVar29)[1];
                                                                    *puVar41 = uVar56;
                                                                    puVar41 = puVar44;
                                                                } while (puVar44 < puVar5 + uVar25);
                                                            }
                                                            uVar25 = uVar25 + uVar45;
                                                            }
                                                            else {
                                                                uVar45 = uVar28 - iVar53;
                                                                if (uVar42 <= uVar28 - iVar53) {
                                                                    uVar45 = uVar42;
                                                                }
                                                                sym.imp.memcpy(puVar41,puVar33);
                                                                puVar55 = puVar33 + uVar45;
                                                                uVar45 = uVar45 + iVar53;
                                                                uVar42 = uVar28 - uVar45;
                                                                if (uVar42 == 0) goto code_r0x0001b944;
                                                                if (uVar45 < uVar3) goto code_r0x0001b9ec;
                                                                if (uVar25 <= uVar42) {
                                                                    uVar42 = uVar25;
                                                                }
                                                                puVar41 = arg1 + uVar45;
                                                                puVar5 = puVar41 + uVar42;
                                                                if (0xf < uVar42) {
                                                                    if (uVar3 < 0x10) {
                                                                        cVar8 = 
                                                            sym.PalCopyFirst16_unsigned_char__unsigned_int___clone_.__ZL14PalCopyFirst16Phj.rep_distance8
                                                            [uVar29];
                                                            cVar9 = 
                                                            sym.PalCopyFirst16_unsigned_char__unsigned_int___clone_.__ZL14PalCopyFirst16Phj.rep_distance
                                                            [uVar29];
                                                            puVar44 = puVar41 - uVar29;
                                                            *puVar41 = *puVar44;
                                                            if (uVar3 < 8) {
                                                                cVar10 = 
                                                            sym.PalCopyFirst16_unsigned_char__unsigned_int___clone_.__ZL14PalCopyFirst16Phj.rep_distance4
                                                            [uVar29];
                                                            if (uVar3 < 4) {
                                                                *(puVar41 + 1) = *(puVar44 + 1);
                                                                *(puVar41 + 2) = *(puVar44 + 2);
                                                                *(puVar41 + 3) = *(puVar44 + 3);
                                                            }
                                                            *(puVar41 + 4) = *(puVar41 + (4 - cVar10));
                                                            }
                                                            puVar41[1] = *(puVar41 + (8 - cVar8));
                                                            uVar29 = cVar9;
                                                            }
                                                            else {
                                                                uVar56 = *(puVar41 - uVar29);
                                                                puVar41[1] = (puVar41 - uVar29)[1];
                                                                *puVar41 = uVar56;
                                                            }
                                                            puVar41 = puVar41 + 2;
                                                            if (0x1f < uVar42) {
                                                                do {
                                                                    uVar56 = *(puVar41 - uVar29);
                                                                    puVar41[1] = (puVar41 - uVar29)[1];
                                                                    *puVar41 = uVar56;
                                                                    puVar44 = puVar41 + 4;
                                                                    puVar41 = puVar41 + 2;
                                                                } while (puVar44 <= puVar5);
                                                            }
                                                            }
                                                            if (puVar41 < puVar5) {
                                                                do {
                                                                    puVar44 = puVar41 + 1;
                                                                    *puVar41 = *(puVar41 - uVar29);
                                                                    puVar41 = puVar44;
                                                                } while (puVar44 < puVar5);
                                                            }
                                                            uVar25 = uVar42 + uVar45;
                                                            if (uVar25 == uVar28) goto code_r0x0001b944;
                                                            }
                                                            uVar54 = uVar25;
                                                            uVar29 = 0;
                                                            if (puVar4 <= puVar50) break;
                                                            puVar39 = puVar50;
                                                            puVar33 = puVar55;
                                                            if (puVar4 <= puVar52) break;
                                                            } while( true );
                                                            }
                                                            }
                                                            goto code_r0x0001b9f0;
                                                            }
                                                            }
                                                        }
                                                    }
                                                    goto code_r0x0001b9ec;
                                                }
                                                uVar29 = 0;
                                                uVar6 = *(uStack_110 + (uVar35 - 1));
                                                uVar15 = uVar6 >> 3;
                                                uVar30 = (uVar15 * 8 - (uVar6 >> 3)) + 0xc >> 3;
                                                if (uVar30 < 5) {
                                                    uVar30 = 4;
                                                }
                                                if ((uVar6 - 8 < 0xb8) &&
                                                   (uVar28 = uVar35 - uVar30, uVar30 <= uVar35 && uVar28 != 0)) {
                                                    uVar30 = 0;
                                                    uVar35 = uVar28 * 8;
                                                    iVar34 = 8;
                                                    puVar33 = auStack_e8;
                                                    while( true ) {
                                                        puVar33[-2] = 0xffffffff;
                                                        puVar33[-1] = 0xffffffff;
                                                        *puVar33 = uVar30 << 3;
                                                        iVar34 = iVar34 + -1;
                                                        if (iVar34 == 0) break;
                                                        uVar42 = uVar35 >> 3;
                                                        uVar25 = uVar35 & 7;
                                                        uVar35 = uVar35 + uVar15;
                                                        uVar30 = (*(uStack_110 + uVar42) >> uVar25 & ~(-1 << uVar15)) +
                                                                 uVar30;
                                                        puVar33 = puVar33 + 4;
                                                        if (uVar28 < uVar30) goto code_r0x0001b9ec;
                                                    }
                                                    if (-1 < uVar28) goto code_r0x0001af84;
                                                    goto code_r0x0001b9ec;
                                                }
                                                goto code_r0x0001b9f0;
                                            }
                                        }
                                    }
                                }
                            }
                            goto code_r0x0001b9ac;
                        }
                    }
                }
            }
            goto code_r0x0001b9f4;
        }
    }
code_r0x0001b9ac:
    uVar29 = 0;
code_r0x0001b9f4:
    if (*_reloc.__stack_chk_guard == var_bp_70h) {
        return uVar29;
    }
    //WARNING: Subroutine does not return
    sym.imp.__stack_chk_fail();
code_r0x0001b944:
    uStack_140 = SUB84(puVar40,0);
    uStack_13c = puVar40 >> 0x20;
    puVar48 = puVar48 + uVar12;
    uStack_138 = puVar55;
    uStack_148 = puVar50;
    uStack_128 = puVar52;
    if (uVar19 < uVar30) {
        if (puVar50 <= puVar48) {
            if (puVar40 <= uVar46 + puVar2[2]) {
                if (puVar55 <= puVar43 + puVar2[3]) {
                    uVar35 = 0;
                    if (puVar52 <= puVar32 + puVar2[4]) {
                        uVar35 = uVar28;
                    }
                    uVar29 = uVar35;
                    goto code_r0x0001b9f0;
                }
            }
        }
    }
    else if (puVar50 == puVar48) {
        if (puVar40 == uVar46 + puVar2[2]) {
            if (puVar55 == puVar43 + puVar2[3]) {
                if (puVar52 != puVar32 + puVar2[4]) goto code_r0x0001b9ac;
code_r0x0001aed0:
                uVar29 = uVar30;
                uVar54 = uVar29;
                if (uVar19 <= uVar30) goto code_r0x0001b9f4;
                goto code_r0x0001ad00;
            }
        }
    }
code_r0x0001b9ec:
    uVar29 = 0;
code_r0x0001b9f0:
    goto code_r0x0001b9f4;
}

