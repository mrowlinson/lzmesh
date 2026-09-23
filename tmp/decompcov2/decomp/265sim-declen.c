
ulong sym._HuffmanBufferDecodeWithLengths
                (int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6,int64_t arg7,
                int64_t arg8)

{
    uint8_t uVar1;
    uint16_t uVar2;
    uint16_t uVar3;
    uint16_t uVar4;
    uint16_t uVar5;
    uint16_t uVar6;
    uint16_t uVar7;
    uint16_t uVar8;
    uint16_t uVar9;
    uint32_t uVar10;
    ulong uVar11;
    uint64_t uVar12;
    uint32_t uVar13;
    uint64_t uVar14;
    uint64_t uVar15;
    int64_t iVar16;
    uint8_t *puVar17;
    uint64_t uVar18;
    int64_t iVar19;
    uint64_t uVar20;
    uint32_t uVar21;
    uint64_t uVar22;
    uint64_t uVar23;
    uint64_t uVar24;
    uint64_t uVar25;
    uint32_t uVar26;
    uint64_t uVar27;
    uint64_t uVar28;
    uint64_t uVar29;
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
    uint64_t uStack_a0;
    uint64_t uStack_98;
    ulong uStack_88;
    ulong uStack_80;
    int64_t var_78h;
    int64_t iStack_70;
    int64_t var_68h;
    
    iVar16 = 0;
    iStack_70 = *_reloc.__stack_chk_guard;
    uStack_c8 = *(arg2 + 0x48);
    uStack_d0 = *(arg2 + 0x40);
    uStack_b8 = *(arg2 + 0x58);
    uStack_c0 = *(arg2 + 0x50);
    uStack_a8 = *(arg2 + 0x68);
    uStack_b0 = *(arg2 + 0x60);
    uStack_98 = *(arg2 + 0x78);
    uStack_a0 = *(arg2 + 0x70);
    uStack_108 = *(arg2 + 8);
    uStack_110 = *arg2;
    uStack_f8 = *(arg2 + 0x18);
    uStack_100 = *(arg2 + 0x10);
    uStack_e8 = *(arg2 + 0x28);
    uStack_f0 = *(arg2 + 0x20);
    uStack_d8 = *(arg2 + 0x38);
    uStack_e0 = *(arg2 + 0x30);
    uVar15 = &uStack_88 | 2;
    uVar14 = arg8 & 0xffffffff;
    uStack_88 = 0;
    uStack_80 = 0;
    var_78h = 0;
    do {
        if (*(arg7 + iVar16) != 0) {
            uVar18 = *(arg7 + iVar16) & 0xff;
            *(uVar15 + uVar18 * 2) = *(uVar15 + uVar18 * 2) + 1;
            iVar19 = arg7 + iVar16;
            *(uVar15 + *(iVar19 + 1) * 2) = *(uVar15 + *(iVar19 + 1) * 2) + 1;
            *(uVar15 + *(iVar19 + 2) * 2) = *(uVar15 + *(iVar19 + 2) * 2) + 1;
            *(uVar15 + *(iVar19 + 3) * 2) = *(uVar15 + *(iVar19 + 3) * 2) + 1;
            *(uVar15 + *(iVar19 + 4) * 2) = *(uVar15 + *(iVar19 + 4) * 2) + 1;
            *(uVar15 + *(iVar19 + 5) * 2) = *(uVar15 + *(iVar19 + 5) * 2) + 1;
            *(uVar15 + *(iVar19 + 6) * 2) = *(uVar15 + *(iVar19 + 6) * 2) + 1;
            *(uVar15 + *(iVar19 + 7) * 2) = *(uVar15 + *(iVar19 + 7) * 2) + 1;
        }
        uVar18 = iVar16 + 0x10;
        iVar16 = iVar16 + 8;
    } while (uVar18 <= uVar14);
    iVar16 = ((arg8 & 0x1f8) - 8) + 8;
    if (iVar16 < arg8) {
        iVar19 = uVar14 - iVar16;
        puVar17 = arg7 + iVar16;
        do {
            *(uVar15 + *puVar17 * 2) = *(uVar15 + *puVar17 * 2) + 1;
            iVar19 = iVar19 + -1;
            puVar17 = puVar17 + 1;
        } while (iVar19 != 0);
    }
    uStack_88._4_2_ = 0;
    iVar16 = 6;
    do {
        uStack_88._4_2_ = *(&uStack_88 + iVar16) + uStack_88._4_2_;
        *(&uStack_88 + iVar16) = uStack_88._4_2_;
        iVar16 = iVar16 + 2;
    } while (iVar16 != 0x18);
    uStack_88 = var_78h._6_2_;
    if (var_78h._6_2_ != 0) {
        uVar15 = 0;
        do {
            uVar2 = *(&uStack_88 + *(arg7 + uVar15) * 2);
            *(&uStack_88 + *(arg7 + uVar15) * 2) = uVar2 + 1;
            *(arg1 + 0x910 + uVar2) = uVar15;
            uVar15 = uVar15 + 1;
        } while (uVar14 != uVar15);
        uVar1 = *(arg7 + *(arg1 + 0x910 + (var_78h >> 0x20 & 0xffff) + -1));
        if (0xfffffff5 < uVar1 - 0xb) {
            uVar13 = arg4;
            uVar26 = 0;
            uVar14 = 0;
            uVar15 = 1;
            do {
                uVar2 = *(&uStack_88 + uVar15 * 2);
                uVar21 = uVar15;
                if (uVar2 != 0) {
                    if (uVar14 < uVar2) {
                        iVar16 = uVar2 - uVar14;
                        puVar17 = arg1 + 0x910 + uVar14;
                        do {
                            uVar10 = (uVar26 & 0xaaaaaaaa) >> 1 | (uVar26 & 0x55555555) << 1;
                            uVar10 = (uVar10 & 0xcccccccc) >> 2 | (uVar10 & 0x33333333) << 2;
                            uVar10 = (uVar10 & 0xf0f0f0f0) >> 4 | (uVar10 & 0xf0f0f0f) << 4;
                            *(arg1 + (((uVar10 & 0xff00ff00) >> 8 | (uVar10 & 0xff00ff) << 8) & 0xffff) * 2) =
                                 uVar15 + *puVar17 * 0x100;
                            uVar26 = uVar26 + (1 << (0x10 - uVar21 & 0x1f));
                            iVar16 = iVar16 + -1;
                            puVar17 = puVar17 + 1;
                        } while (iVar16 != 0);
                        uVar14 = uVar2;
                    }
                    if (uVar21 == uVar1) goto code_r0x0001fcd4;
                    sym.imp.memcpy(arg1 + (1 << (uVar21 & 0x1f)) * 2,arg1,2L << (uVar15 & 0x3f));
                }
                uVar15 = uVar21 + 1;
            } while( true );
        }
    }
code_r0x000201b4:
    uVar11 = 0xffffffff;
code_r0x000201b8:
    if (*_reloc.__stack_chk_guard != iStack_70) {
    //WARNING: Subroutine does not return
        sym.imp.__stack_chk_fail();
    }
    return uVar11;
code_r0x0001fcd4:
    if ((uVar26 == 0x10000) && (uVar1 != 0)) {
        uVar15 = uStack_b8 & 0xffffffff;
        uVar18 = uStack_a8 & 0xffffffff;
        uVar14 = uStack_98 & 0xffffffff;
        if (uStack_108 <= arg6 * 8) {
            uVar26 = 0;
            uVar21 = arg6 * 8;
            uVar20 = ~(-1L << (uVar1 & 0x3f));
            do {
                uStack_98._0_4_ = uVar14;
                uStack_a8._0_4_ = uVar18;
                uStack_b8._0_4_ = uVar15;
                uStack_108._0_4_ = uStack_108 + LZCOUNT(uStack_110);
                uVar25 = *(arg5 + (uStack_108 >> 3)) >> (uStack_108 & 7);
                uStack_110 = uVar25 | 0x8000000000000000;
                if (uVar21 < uStack_f8) break;
                uStack_f8._0_4_ = uStack_f8 + LZCOUNT(uStack_100);
                uVar27 = *(arg5 + (uStack_f8 >> 3)) >> (uStack_f8 & 7);
                uStack_100 = uVar27 | 0x8000000000000000;
                if (uVar21 < uStack_e8) break;
                uStack_e8._0_4_ = uStack_e8 + LZCOUNT(uStack_f0);
                uVar23 = *(arg5 + (uStack_e8 >> 3)) >> (uStack_e8 & 7);
                uStack_f0 = uVar23 | 0x8000000000000000;
                if (uVar21 < uStack_d8) break;
                uStack_d8._0_4_ = uStack_d8 + LZCOUNT(uStack_e0);
                uVar22 = *(arg5 + (uStack_d8 >> 3)) >> (uStack_d8 & 7);
                uStack_e0 = uVar22 | 0x8000000000000000;
                if (uVar21 < uStack_c8) break;
                uStack_c8._0_4_ = uStack_c8 + LZCOUNT(uStack_d0);
                uVar28 = *(arg5 + (uStack_c8 >> 3)) >> (uStack_c8 & 7);
                uStack_d0 = uVar28 | 0x8000000000000000;
                if (uVar21 < uStack_b8) break;
                uStack_b8._0_4_ = uStack_b8 + LZCOUNT(uStack_c0);
                uVar15 = uStack_b8;
                uVar29 = *(arg5 + (uStack_b8 >> 3)) >> (uStack_b8 & 7);
                uStack_c0 = uVar29 | 0x8000000000000000;
                if (uVar21 < uStack_a8) break;
                uStack_a8._0_4_ = uStack_a8 + LZCOUNT(uStack_b0);
                uVar18 = uStack_a8;
                uVar12 = *(arg5 + (uStack_a8 >> 3)) >> (uStack_a8 & 7);
                uStack_b0 = uVar12 | 0x8000000000000000;
                if (uVar21 < uStack_98) break;
                uStack_98._0_4_ = uStack_98 + LZCOUNT(uStack_a0);
                uVar14 = uStack_98;
                uVar24 = *(arg5 + (uStack_98 >> 3)) >> (uStack_98 & 7);
                uStack_a0 = uVar24 | 0x8000000000000000;
                if ((uVar13 / 0x28) * 0x28 <= uVar26) {
                    if (uVar26 < uVar13) {
                        do {
                            iVar16 = 0;
                            uVar14 = uVar26;
                            do {
                                if ((arg4 & 0xffffffffU) <= uVar14) break;
                                uVar15 = *(&uStack_110 + iVar16);
                                uVar2 = *(arg1 + (uVar15 & uVar20) * 2);
                                *(arg3 + uVar14) = uVar2 >> 8;
                                *(&uStack_110 + iVar16) = uVar15 >> (uVar2 & 0x3f);
                                uVar14 = uVar14 + 1;
                                iVar16 = iVar16 + 0x10;
                            } while (iVar16 != 0x80);
                            uVar26 = uVar26 + 8;
                        } while (uVar26 < uVar13);
                    }
                    uVar11 = 0;
                    *(arg2 + 0x48) = uStack_c8;
                    *(arg2 + 0x40) = uStack_d0;
                    *(arg2 + 0x58) = uStack_b8;
                    *(arg2 + 0x50) = uStack_c0;
                    *(arg2 + 0x68) = uStack_a8;
                    *(arg2 + 0x60) = uStack_b0;
                    *(arg2 + 0x78) = uStack_98;
                    *(arg2 + 0x70) = uStack_a0;
                    *(arg2 + 8) = uStack_108;
                    *arg2 = uStack_110;
                    *(arg2 + 0x18) = uStack_f8;
                    *(arg2 + 0x10) = uStack_100;
                    *(arg2 + 0x28) = uStack_e8;
                    *(arg2 + 0x20) = uStack_f0;
                    *(arg2 + 0x38) = uStack_d8;
                    *(arg2 + 0x30) = uStack_e0;
                    goto code_r0x000201b8;
                }
                uVar2 = *(arg1 + (uVar25 & uVar20) * 2);
                uStack_110 = uStack_110 >> (uVar2 & 0x3f);
                uVar3 = *(arg1 + (uVar27 & uVar20) * 2);
                uVar4 = *(arg1 + (uVar23 & uVar20) * 2);
                uStack_100 = uStack_100 >> (uVar3 & 0x3f);
                uStack_f0 = uStack_f0 >> (uVar4 & 0x3f);
                uVar5 = *(arg1 + (uVar22 & uVar20) * 2);
                uStack_e0 = uStack_e0 >> (uVar5 & 0x3f);
                uVar6 = *(arg1 + (uVar28 & uVar20) * 2);
                uVar7 = *(arg1 + (uVar29 & uVar20) * 2);
                uStack_d0 = uStack_d0 >> (uVar6 & 0x3f);
                uStack_c0 = uStack_c0 >> (uVar7 & 0x3f);
                uVar8 = *(arg1 + (uVar12 & uVar20) * 2);
                uStack_b0 = uStack_b0 >> (uVar8 & 0x3f);
                uVar9 = *(arg1 + (uVar24 & uVar20) * 2);
                *(arg3 + uVar26) =
                     CONCAT17(uVar9 >> 8,
                              CONCAT16(uVar8 >> 8,
                                       CONCAT15(uVar7 >> 8,
                                                CONCAT14(uVar6 >> 8,
                                                         CONCAT13(uVar5 >> 8,
                                                                  CONCAT12(uVar4 >> 8,CONCAT11(uVar3 >> 8,uVar2 >> 8))
                                                                 )))));
                uStack_a0 = uStack_a0 >> (uVar9 & 0x3f);
                uVar2 = *(arg1 + (uStack_110 & uVar20) * 2);
                uStack_110 = uStack_110 >> (uVar2 & 0x3f);
                uVar3 = *(arg1 + (uStack_100 & uVar20) * 2);
                uStack_100 = uStack_100 >> (uVar3 & 0x3f);
                uVar4 = *(arg1 + (uStack_f0 & uVar20) * 2);
                uStack_f0 = uStack_f0 >> (uVar4 & 0x3f);
                uVar5 = *(arg1 + (uStack_e0 & uVar20) * 2);
                uStack_e0 = uStack_e0 >> (uVar5 & 0x3f);
                uVar6 = *(arg1 + (uStack_d0 & uVar20) * 2);
                uStack_d0 = uStack_d0 >> (uVar6 & 0x3f);
                uVar7 = *(arg1 + (uStack_c0 & uVar20) * 2);
                uStack_c0 = uStack_c0 >> (uVar7 & 0x3f);
                uVar8 = *(arg1 + (uStack_b0 & uVar20) * 2);
                uVar9 = *(arg1 + (uStack_a0 & uVar20) * 2);
                uStack_b0 = uStack_b0 >> (uVar8 & 0x3f);
                *(arg3 + uVar26 + 8) =
                     CONCAT17(uVar9 >> 8,
                              CONCAT16(uVar8 >> 8,
                                       CONCAT15(uVar7 >> 8,
                                                CONCAT14(uVar6 >> 8,
                                                         CONCAT13(uVar5 >> 8,
                                                                  CONCAT12(uVar4 >> 8,CONCAT11(uVar3 >> 8,uVar2 >> 8))
                                                                 )))));
                uStack_a0 = uStack_a0 >> (uVar9 & 0x3f);
                uVar2 = *(arg1 + (uStack_110 & uVar20) * 2);
                uStack_110 = uStack_110 >> (uVar2 & 0x3f);
                uVar3 = *(arg1 + (uStack_100 & uVar20) * 2);
                uVar4 = *(arg1 + (uStack_f0 & uVar20) * 2);
                uStack_100 = uStack_100 >> (uVar3 & 0x3f);
                uStack_f0 = uStack_f0 >> (uVar4 & 0x3f);
                uVar5 = *(arg1 + (uStack_e0 & uVar20) * 2);
                uStack_e0 = uStack_e0 >> (uVar5 & 0x3f);
                uVar6 = *(arg1 + (uStack_d0 & uVar20) * 2);
                uVar7 = *(arg1 + (uStack_c0 & uVar20) * 2);
                uStack_d0 = uStack_d0 >> (uVar6 & 0x3f);
                uStack_c0 = uStack_c0 >> (uVar7 & 0x3f);
                uVar8 = *(arg1 + (uStack_b0 & uVar20) * 2);
                uStack_b0 = uStack_b0 >> (uVar8 & 0x3f);
                uVar9 = *(arg1 + (uStack_a0 & uVar20) * 2);
                *(arg3 + uVar26 + 0x10) =
                     CONCAT17(uVar9 >> 8,
                              CONCAT16(uVar8 >> 8,
                                       CONCAT15(uVar7 >> 8,
                                                CONCAT14(uVar6 >> 8,
                                                         CONCAT13(uVar5 >> 8,
                                                                  CONCAT12(uVar4 >> 8,CONCAT11(uVar3 >> 8,uVar2 >> 8))
                                                                 )))));
                uStack_a0 = uStack_a0 >> (uVar9 & 0x3f);
                uVar2 = *(arg1 + (uStack_110 & uVar20) * 2);
                uStack_110 = uStack_110 >> (uVar2 & 0x3f);
                uVar3 = *(arg1 + (uStack_100 & uVar20) * 2);
                uStack_100 = uStack_100 >> (uVar3 & 0x3f);
                uVar4 = *(arg1 + (uStack_f0 & uVar20) * 2);
                uStack_f0 = uStack_f0 >> (uVar4 & 0x3f);
                uVar5 = *(arg1 + (uStack_e0 & uVar20) * 2);
                uStack_e0 = uStack_e0 >> (uVar5 & 0x3f);
                uVar6 = *(arg1 + (uStack_d0 & uVar20) * 2);
                uStack_d0 = uStack_d0 >> (uVar6 & 0x3f);
                uVar7 = *(arg1 + (uStack_c0 & uVar20) * 2);
                uStack_c0 = uStack_c0 >> (uVar7 & 0x3f);
                uVar8 = *(arg1 + (uStack_b0 & uVar20) * 2);
                uVar9 = *(arg1 + (uStack_a0 & uVar20) * 2);
                uStack_b0 = uStack_b0 >> (uVar8 & 0x3f);
                *(arg3 + uVar26 + 0x18) =
                     CONCAT17(uVar9 >> 8,
                              CONCAT16(uVar8 >> 8,
                                       CONCAT15(uVar7 >> 8,
                                                CONCAT14(uVar6 >> 8,
                                                         CONCAT13(uVar5 >> 8,
                                                                  CONCAT12(uVar4 >> 8,CONCAT11(uVar3 >> 8,uVar2 >> 8))
                                                                 )))));
                uStack_a0 = uStack_a0 >> (uVar9 & 0x3f);
                uVar2 = *(arg1 + (uStack_110 & uVar20) * 2);
                uStack_110 = uStack_110 >> (uVar2 & 0x3f);
                uVar3 = *(arg1 + (uStack_100 & uVar20) * 2);
                uVar4 = *(arg1 + (uStack_f0 & uVar20) * 2);
                uStack_100 = uStack_100 >> (uVar3 & 0x3f);
                uStack_f0 = uStack_f0 >> (uVar4 & 0x3f);
                uVar5 = *(arg1 + (uStack_e0 & uVar20) * 2);
                uStack_e0 = uStack_e0 >> (uVar5 & 0x3f);
                uVar6 = *(arg1 + (uStack_d0 & uVar20) * 2);
                uVar7 = *(arg1 + (uStack_c0 & uVar20) * 2);
                uStack_d0 = uStack_d0 >> (uVar6 & 0x3f);
                uStack_c0 = uStack_c0 >> (uVar7 & 0x3f);
                uVar8 = *(arg1 + (uStack_b0 & uVar20) * 2);
                uStack_b0 = uStack_b0 >> (uVar8 & 0x3f);
                uVar9 = *(arg1 + (uStack_a0 & uVar20) * 2);
                *(arg3 + uVar26 + 0x20) =
                     CONCAT17(uVar9 >> 8,
                              CONCAT16(uVar8 >> 8,
                                       CONCAT15(uVar7 >> 8,
                                                CONCAT14(uVar6 >> 8,
                                                         CONCAT13(uVar5 >> 8,
                                                                  CONCAT12(uVar4 >> 8,CONCAT11(uVar3 >> 8,uVar2 >> 8))
                                                                 )))));
                uStack_a0 = uStack_a0 >> (uVar9 & 0x3f);
                uVar26 = uVar26 + 0x28;
            } while (uStack_108 <= uVar21);
        }
        uVar11 = 0xffffffff;
        goto code_r0x000201b8;
    }
    goto code_r0x000201b4;
}

