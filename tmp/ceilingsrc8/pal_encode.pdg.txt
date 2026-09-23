
//WARNING: Removing unreachable block (ram,0x0001da40)

int sym._pal_encode_buffer(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6)

{
    uchar *puVar1;
    uint64_t *puVar2;
    void *pvVar3;
    void *pvVar4;
    uint32_t uVar5;
    int iVar6;
    int64_t iVar7;
    uint64_t uVar8;
    ulong *puVar9;
    ulong *puVar10;
    uint64_t uVar11;
    ulong *puVar12;
    uint32_t uVar13;
    uint32_t uVar14;
    uint64_t uVar15;
    uint32_t uVar16;
    uint32_t uVar17;
    uint32_t uVar18;
    uint32_t uVar19;
    uint uVar20;
    int iVar21;
    void *s;
    uint64_t uVar22;
    uint64_t uVar23;
    uint32_t uVar24;
    ulong uVar25;
    uint32_t uVar26;
    void *s_00;
    uint64_t uVar27;
    uint32_t uVar28;
    uint64_t uVar29;
    uint64_t uVar30;
    int64_t iStack_148;
    uint64_t uStack_140;
    uchar *puStack_138;
    ulong uStack_130;
    uint64_t uStack_128;
    int64_t iStack_120;
    ulong uStack_118;
    uchar *puStack_110;
    uint64_t uStack_108;
    int64_t iStack_100;
    uint64_t uStack_f8;
    int64_t iStack_f0;
    uint64_t uStack_e8;
    int64_t iStack_e0;
    uint64_t uStack_d8;
    int64_t iStack_d0;
    uchar auStack_c8 [8];
    uchar auStack_c0 [8];
    ulong uStack_b8;
    ulong uStack_b0;
    uint32_t uStack_a8;
    uint uStack_a4;
    uint uStack_a0;
    uint uStack_9c;
    uint uStack_98;
    uint uStack_94;
    uint uStack_90;
    uint uStack_8c;
    uint uStack_88;
    uint uStack_84;
    uint uStack_80;
    int iStack_7c;
    ulong uStack_78;
    uint64_t uStack_70;
    
    if (arg4 >> 0x1f != 0) {
        return 0;
    }
    if (0x7ffffffe < arg2) {
        arg2 = 0x7fffffff;
    }
    uStack_108 = 0;
    uStack_e8 = 0;
    uStack_d8 = 0;
    uStack_70 = 0;
    uStack_f8 = 0;
    uVar13 = arg4;
    uStack_140 = arg4 & 0xffffffff;
    uStack_128 = arg5 + 0x1fU & 0xffffffffffffffe0;
    uStack_130 = arg2 << 0x20;
    puVar1 = uStack_128 + 0x2200;
    uStack_118 = 0x2156c;
    iStack_f0 = uStack_128 + 0x11800;
    iStack_100 = uStack_128 + 0x15800;
    iStack_e0 = uStack_128 + 0x19820;
    iStack_d0 = uStack_128 + 0x1d820;
    iStack_120 = uStack_128 + 0x2d820;
    uVar14 = arg6;
    uVar19 = 0x12;
    if (8 < uVar14) {
        uVar19 = 0x15;
    }
    uStack_a8 = 1;
    uStack_84 = 1;
    uVar16 = 0x24 - LZCOUNT(uVar13 + 1);
    if (uVar16 <= uVar19) {
        uVar19 = uVar16;
    }
    uStack_9c = *0x7b4a4;
    uStack_98 = *0x7b4a4 >> 0x20;
    uStack_a4 = *0x7b49c;
    uStack_a0 = *0x7b49c >> 0x20;
    s = uStack_128 + 0x4eda0;
    auStack_c0 = *0x7b4a4;
    auStack_c8 = *0x7b49c;
    uStack_b0 = *0x7b4b4;
    uStack_b8 = *0x7b4ac;
    iVar7 = uStack_128 + 0x52da0;
    if (uVar14 < 2) {
        iVar7 = uStack_128 + 0x4ed8c;
    }
    uStack_8c = *0x7b4b4;
    uStack_88 = *0x7b4b4 >> 0x20;
    uStack_94 = *0x7b4ac;
    uStack_90 = *0x7b4ac >> 0x20;
    pvVar3 = s;
    if (uVar14 < 2) {
        pvVar3 = NULL;
    }
    uStack_78 = 0x400000000000;
    s_00 = iVar7 + 0x1fU & 0xffffffffffffffe0;
    pvVar4 = NULL;
    if (uVar14 != 0) {
        pvVar4 = s_00;
    }
    uStack_80 = 0x4000;
    iStack_7c = 0x4000;
    uVar15 = arg6;
    iStack_148 = arg3;
    puStack_138 = arg1;
    puStack_110 = puVar1;
    if (arg3 != 0) {
        if (pvVar3 != NULL) {
            sym.imp.bzero(s,0x4000);
            uVar15 = arg6 & 0xffffffff;
        }
        if (pvVar4 != NULL) {
            sym.imp.bzero(s_00,4L << (uVar19 & 0x3f));
            uVar15 = arg6 & 0xffffffff;
        }
    }
    if (arg4 == 0) {
        uVar19 = 0;
code_r0x0001d97c:
        if (uVar19 <= uVar13) goto code_r0x0001d9e8;
    }
    else {
        uVar29 = 0;
        uVar27 = 0x40 - uVar19;
        uStack_70 = CONCAT44(uStack_70._4_4_,1);
        uStack_108 = CONCAT44(uStack_108._4_4_,1);
        *puVar1 = *arg3;
        uVar30 = 1;
        do {
            if (uVar13 < uVar30 + 9U) {
code_r0x0001d960:
                uVar15 = sym._PalEncoderFlush(&stack0xfffffffffffffeb8,arg4);
                uVar19 = uStack_130;
                if ((uVar15 >> 0x1f & 1) == 0) goto code_r0x0001d97c;
                break;
            }
            iVar6 = uVar15;
            if (4 < iVar6) {
                if (iVar6 == 5) {
code_r0x0001c29c:
                    uVar17 = uVar30;
                    uVar16 = uVar17 - uStack_b8;
                    uVar14 = *(arg3 + uVar30);
                    uVar19 = uVar17;
                    if (((*(arg3 + uVar16) ^ uVar14) & 0xffff) == 0) {
                        uVar14 = uVar13 - uVar17;
                        uVar15 = 2;
                        do {
                            uVar18 = uVar15 + 8;
                            if (uVar14 < uVar18) {
                                if (uVar15 < uVar14) goto code_r0x0001ca74;
                                goto code_r0x0001cad8;
                            }
                            uVar22 = *(arg3 + uVar15 + uVar30);
                            uVar23 = *(arg3 + uVar15 + uVar16);
                            uVar15 = uVar18;
                        } while (uVar22 == uVar23);
                        uVar16 = 0;
                        uVar23 = uVar23 ^ uVar22;
                        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar14 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
                        goto code_r0x0001c3b8;
                    }
                    uVar16 = uVar17 - uStack_b8._4_4_;
                    if (uVar14 == *(arg3 + uVar16)) {
                        uVar14 = uVar13 - uVar17;
                        uVar15 = 4;
                        do {
                            uVar26 = uVar15;
                            uVar18 = uVar26 + 8;
                            if (uVar14 < uVar18) {
                                if (uVar26 < uVar14) goto code_r0x0001caac;
                                goto code_r0x0001c310;
                            }
                            uVar22 = *(arg3 + uVar15 + uVar30);
                            uVar23 = *(arg3 + uVar15 + uVar16);
                            uVar15 = uVar18;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar26 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001c310:
                        uVar14 = uVar26;
                        uVar16 = 0xffffffff;
                        goto code_r0x0001c3b8;
                    }
                    uVar16 = uVar17 - uStack_b0;
                    if (uVar14 == *(arg3 + uVar16)) {
                        uVar14 = uVar13 - uVar17;
                        uVar15 = 4;
                        do {
                            uVar26 = uVar15;
                            uVar18 = uVar26 + 8;
                            if (uVar14 < uVar18) {
                                if (uVar26 < uVar14) goto code_r0x0001cb24;
                                goto code_r0x0001c3b4;
                            }
                            uVar22 = *(arg3 + uVar15 + uVar30);
                            uVar23 = *(arg3 + uVar15 + uVar16);
                            uVar15 = uVar18;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar26 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001c3b4:
                        uVar14 = uVar26;
                        uVar16 = 0xfffffffe;
                        goto code_r0x0001c3b8;
                    }
                    goto code_r0x0001c434;
                }
                if (iVar6 != 9) {
                    return 0;
                }
code_r0x0001d020:
                uVar17 = uVar30;
                uVar16 = uVar17 - uStack_b8;
                uVar14 = *(arg3 + uVar30);
                uVar19 = uVar17;
                if (((*(arg3 + uVar16) ^ uVar14) & 0xffff) == 0) {
                    uVar14 = uVar13 - uVar17;
                    uVar15 = 2;
                    do {
                        uVar18 = uVar15 + 8;
                        if (uVar14 < uVar18) {
                            if (uVar15 < uVar14) goto code_r0x0001cd50;
                            goto code_r0x0001cdb4;
                        }
                        uVar22 = *(arg3 + uVar15 + uVar30);
                        uVar23 = *(arg3 + uVar15 + uVar16);
                        uVar15 = uVar18;
                    } while (uVar22 == uVar23);
                    uVar16 = 0;
                    uVar23 = uVar23 ^ uVar22;
                    uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                    uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                    uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                    uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                    uVar14 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
                    goto code_r0x0001d13c;
                }
                uVar16 = uVar17 - uStack_b8._4_4_;
                if (uVar14 == *(arg3 + uVar16)) {
                    uVar14 = uVar13 - uVar17;
                    uVar15 = 4;
                    do {
                        uVar26 = uVar15;
                        uVar18 = uVar26 + 8;
                        if (uVar14 < uVar18) {
                            if (uVar26 < uVar14) goto code_r0x0001cd88;
                            goto code_r0x0001d094;
                        }
                        uVar22 = *(arg3 + uVar15 + uVar30);
                        uVar23 = *(arg3 + uVar15 + uVar16);
                        uVar15 = uVar18;
                    } while (uVar22 == uVar23);
                    uVar23 = uVar23 ^ uVar22;
                    uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                    uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                    uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                    uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                    uVar26 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d094:
                    uVar14 = uVar26;
                    uVar16 = 0xffffffff;
                    goto code_r0x0001d13c;
                }
                uVar16 = uVar17 - uStack_b0;
                if (uVar14 == *(arg3 + uVar16)) {
                    uVar14 = uVar13 - uVar17;
                    uVar15 = 4;
                    do {
                        uVar26 = uVar15;
                        uVar18 = uVar26 + 8;
                        if (uVar14 < uVar18) {
                            if (uVar26 < uVar14) goto code_r0x0001ce00;
                            goto code_r0x0001d138;
                        }
                        uVar22 = *(arg3 + uVar15 + uVar30);
                        uVar23 = *(arg3 + uVar15 + uVar16);
                        uVar15 = uVar18;
                    } while (uVar22 == uVar23);
                    uVar23 = uVar23 ^ uVar22;
                    uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                    uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                    uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                    uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                    uVar26 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d138:
                    uVar14 = uVar26;
                    uVar16 = 0xfffffffe;
                    goto code_r0x0001d13c;
                }
                goto code_r0x0001d1b4;
            }
            if (iVar6 != 0) {
                if (iVar6 != 1) {
                    return 0;
                }
code_r0x0001be94:
                uVar19 = uVar30;
                uVar14 = uVar19 - uStack_b8;
                if (*(arg3 + uVar30) == *(arg3 + uVar14)) {
                    uVar16 = uVar13 - uVar19;
                    uVar15 = 2;
                    do {
                        uVar17 = uVar15 + 8;
                        if (uVar16 < uVar17) {
                            if (uVar15 < uVar16) goto code_r0x0001bdf8;
                            goto code_r0x0001bef0;
                        }
                        uVar22 = *(arg3 + uVar15 + uVar30);
                        uVar23 = *(arg3 + uVar15 + uVar14);
                        uVar15 = uVar17;
                    } while (uVar22 == uVar23);
                    uVar23 = uVar23 ^ uVar22;
                    uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                    uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                    uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                    uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                    uVar15 = (uVar17 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
                    goto code_r0x0001bef0;
                }
                goto code_r0x0001befc;
            }
            uVar30 = iStack_7c + uStack_70;
            uVar16 = iStack_7c + uStack_70 + 9;
            iVar6 = uStack_70;
code_r0x0001d900:
            if (uVar13 < uVar16) goto code_r0x0001d960;
            uVar19 = uStack_e8;
            if (uStack_e8 <= uStack_f8) {
                uVar19 = uStack_f8;
            }
            iVar21 = iStack_7c;
            if (iStack_7c < 0x28 || 0x3fff < uVar19) {
                iVar21 = 0;
            }
            iVar6 = sym._PalEncoderFlush(&stack0xfffffffffffffeb8,iVar21 + iVar6);
            uVar15 = arg6 & 0xffffffff;
        } while (-1 < iVar6);
    }
    if (arg2 < uVar13 + 5) {
        return 0;
    }
    if ((4 < uStack_130._4_4_) && (puStack_138 != NULL)) {
        *puStack_138 = 0;
        *(puStack_138 + 1) = uVar13;
    }
    uVar19 = uVar13 + 5;
    uStack_130 = CONCAT44(uStack_130._4_4_,uVar19);
    if ((uVar19 <= uStack_130._4_4_) && (puStack_138 != NULL)) {
        sym.imp.memcpy(puStack_138 + 5,arg3,arg4);
        uVar19 = uStack_130;
    }
code_r0x0001d9e8:
    if (uVar19 < arg2) {
        puStack_138[uVar19] = 0xff;
        return uVar19 + 1;
    }
    return 0;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001ca74:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar16 + uVar15)) goto code_r0x0001cad8;
    }
    uVar16 = 0;
    goto code_r0x0001c3b8;
code_r0x0001cad8:
    uVar14 = uVar15;
    uVar16 = 0;
    goto code_r0x0001c3b8;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001caac:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar16 + uVar15)) {
            uVar16 = 0xffffffff;
            goto code_r0x0001cbd4;
        }
    }
    uVar16 = 0xffffffff;
code_r0x0001c3b8:
    if (uVar14 == 0) {
code_r0x0001c434:
        uVar15 = *(arg3 + uVar30);
        uVar23 = uVar15 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f);
        uVar22 = uVar15 * -0x6834b3e24f000000 >> (uVar27 & 0x3f);
        uVar24 = uVar15 * 0x3779b100 >> 0x14;
        uVar16 = *(pvVar4 + uVar23 * 4);
        uVar26 = *(pvVar4 + uVar22 * 4);
        uVar18 = *(pvVar3 + uVar24 * 4);
        uVar28 = uVar29;
        uVar14 = uVar28 + 1;
        uVar29 = uVar14;
        if (uVar14 < uVar17) {
            iVar6 = ~uVar28 + uVar17;
            do {
                uVar20 = uVar29;
                *(s + (*(arg3 + uVar29) * 0x3779b100 >> 0x14) * 4) = uVar20;
                iVar7 = *(arg3 + uVar29);
                *(s_00 + (iVar7 * -0x6834b3e24f000000 >> (uVar27 & 0x3f)) * 4) = uVar20;
                *(s_00 + (iVar7 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4) = uVar20;
                uVar29 = uVar29 + 1;
                iVar6 = iVar6 + -1;
            } while (iVar6 != 0);
            uVar29 = uVar30;
        }
        uVar8 = *(arg3 + uVar16);
        uVar11 = *(arg3 + uVar26);
        uVar25 = *(arg3 + uVar18);
        *(pvVar3 + uVar24 * 4) = uVar17;
        *(pvVar4 + uVar22 * 4) = uVar17;
        *(pvVar4 + uVar23 * 4) = uVar17;
        if (((uVar8 ^ uVar15) & 0xffffffffffffff) == 0) {
            uVar26 = uVar17 - uVar16;
            uVar14 = uVar13 - uVar17;
            uVar15 = 7;
            do {
                uVar18 = uVar15 + 8;
                if (uVar14 < uVar18) {
                    if (uVar15 < uVar14) goto code_r0x0001caec;
                    goto code_r0x0001c7f4;
                }
                uVar22 = *(arg3 + uVar15 + uVar30);
                uVar23 = *(arg3 + uVar15 + uVar16);
                uVar15 = uVar18;
            } while (uVar22 == uVar23);
            uVar23 = uVar23 ^ uVar22;
            uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
            uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
            uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
            uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
            uVar15 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001c7f4:
            uVar18 = uVar15;
            if (uVar18 != 0) {
                if (((uVar17 < uVar26 + 8) || (uVar14 = uVar17 - uStack_70, uVar14 < 1)) ||
                   (puVar2 = arg3 + (uVar17 - 8), uVar15 = *(puVar2 - uVar26) ^ *puVar2, uVar15 >> 0x38 != 0)) {
                    if (0x27 < uVar18) {
                        uVar16 = uVar26;
                        uVar14 = uVar18;
                        goto code_r0x0001c3c4;
                    }
                    iVar6 = 0;
                    if (uVar26 != 0) {
                        iVar6 = 0x24 - LZCOUNT(uVar26 + 7);
                    }
                    uVar19 = uVar17 + 1;
                    uVar15 = uVar19;
                    if (*(arg3 + uVar19) == *(arg3 + (uVar19 - uStack_b8))) {
                        uVar24 = uVar13 - uVar19;
                        uVar14 = uVar17 + 3;
                        uVar16 = uVar14 - uStack_b8;
                        uVar30 = 2;
                        do {
                            uVar28 = uVar30 + 8;
                            if (uVar24 < uVar28) {
                                if (uVar30 < uVar24) goto code_r0x0001cbe4;
                                goto code_r0x0001c8cc;
                            }
                            uVar22 = *(arg3 + uVar30 + uVar15);
                            uVar23 = *(arg3 + uVar30 + (uVar19 - uStack_b8));
                            uVar16 = uVar16 + 8;
                            uVar14 = uVar14 + 8;
                            uVar30 = uVar28;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar30 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar30 = (uVar30 & 0xcccccccccccccccc) >> 2 | (uVar30 & 0x3333333333333333) << 2;
                        uVar30 = (uVar30 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar30 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar30 = (uVar30 & 0xff00ff00ff00ff00) >> 8 | (uVar30 & 0xff00ff00ff00ff) << 8;
                        uVar30 = (uVar30 & 0xffff0000ffff0000) >> 0x10 | (uVar30 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar28 + (LZCOUNT(uVar30 >> 0x20 | uVar30 << 0x20) >> 3)) - 8;
code_r0x0001c8cc:
                        uVar14 = uVar30;
                        if ((uVar14 == 0) || (iVar6 <= (uVar18 - uVar14) * 4 + 4)) goto code_r0x0001c8e4;
code_r0x0001c988:
                        uVar16 = 0;
                        goto code_r0x0001c3c4;
                    }
code_r0x0001c8e4:
                    uVar14 = *(s_00 + (*(arg3 + uVar15) * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4);
                    if (((*(arg3 + uVar14) ^ *(arg3 + uVar15)) & 0xffffffffffffff) == 0) {
                        uVar16 = uVar19 - uVar14;
                        uVar28 = uVar13 - uVar19;
                        uVar30 = 7;
                        uVar24 = uVar17;
                        do {
                            uVar24 = uVar24 + 8;
                            uVar5 = uVar30 + 8;
                            if (uVar28 < uVar5) {
                                if (uVar30 < uVar28) goto code_r0x0001cc1c;
                                goto code_r0x0001ca30;
                            }
                            uVar22 = *(arg3 + uVar30 + uVar15);
                            uVar23 = *(arg3 + uVar30 + uVar14);
                            uVar30 = uVar5;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar5 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001ca30:
                        uVar14 = uVar30;
                        if (uVar14 != 0) {
                            iVar21 = 0;
                            if (uVar16 != 0) {
                                iVar21 = 0x24 - LZCOUNT(uVar16 + 7);
                            }
                            if (iVar21 + (uVar18 - uVar14) * 4 + 4 < iVar6) goto code_r0x0001c3c4;
                        }
                    }
                    uVar19 = uVar17 + 2;
                    if (((*(arg3 + (uVar19 - uStack_b8)) ^ *(arg3 + uVar19)) & 0xffffff) == 0) {
                        uVar24 = uVar13 - uVar19;
                        uVar14 = uVar17 + 5;
                        uVar16 = uVar14 - uStack_b8;
                        uVar15 = 3;
                        do {
                            uVar28 = uVar15 + 8;
                            if (uVar24 < uVar28) {
                                if (uVar15 < uVar24) goto code_r0x0001cc58;
                                goto code_r0x0001c970;
                            }
                            uVar23 = *(arg3 + uVar15 + uVar19);
                            uVar30 = *(arg3 + uVar15 + (uVar19 - uStack_b8));
                            uVar16 = uVar16 + 8;
                            uVar14 = uVar14 + 8;
                            uVar15 = uVar28;
                        } while (uVar23 == uVar30);
                        uVar30 = uVar30 ^ uVar23;
                        uVar15 = (uVar30 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar30 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar15 = (uVar28 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001c970:
                        uVar14 = uVar15;
                        if (uVar14 != 0) {
                            if ((uVar18 - uVar14) * 4 + 8 < iVar6) goto code_r0x0001c988;
                        }
                    }
                }
                else {
                    uVar19 = LZCOUNT(uVar15 | 1) >> 3;
                    if (uVar14 <= uVar19) {
                        uVar19 = uVar14;
                    }
                    uVar18 = uVar19 + uVar18;
                    uVar17 = uVar17 - uVar19;
                }
                uVar19 = uVar17;
                uVar14 = uVar18;
                uVar16 = uVar26;
                if (uVar14 != 0) goto code_r0x0001c3c4;
            }
        }
        else if (((uVar11 ^ uVar15) & 0xffffffffff) == 0) {
            uVar14 = uVar13 - uVar17;
            uVar15 = 5;
            do {
                uVar16 = uVar15 + 8;
                if (uVar14 < uVar16) {
                    if (uVar15 < uVar14) goto code_r0x0001cb60;
                    goto code_r0x0001c7d0;
                }
                uVar22 = *(arg3 + uVar15 + uVar30);
                uVar23 = *(arg3 + uVar15 + uVar26);
                uVar15 = uVar16;
            } while (uVar22 == uVar23);
            uVar23 = uVar23 ^ uVar22;
            uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
            uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
            uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
            uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
            uVar15 = (uVar16 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001c7d0:
            uVar14 = uVar15;
            if (5 < uVar14) {
                uVar14 = 6;
            }
            uVar14 = *(sym.PalFilterMatch_unsigned_int__unsigned_int___clone_.__ZL14PalFilterMatchjj.maxDistance +
                      uVar14 * 4);
code_r0x0001c7ec:
            uVar26 = uVar17 - uVar26;
            if (uVar26 < uVar14) goto code_r0x0001c7f4;
        }
        else if (((uVar25 ^ uVar15) & 0xffffff) == 0) {
            uVar14 = uVar13 - uVar17;
            uVar15 = 3;
            do {
                uVar16 = uVar15 + 8;
                if (uVar14 < uVar16) {
                    if (uVar15 < uVar14) goto code_r0x0001cba0;
                    goto code_r0x0001c528;
                }
                uVar22 = *(arg3 + uVar15 + uVar30);
                uVar23 = *(arg3 + uVar15 + uVar18);
                uVar15 = uVar16;
            } while (uVar22 == uVar23);
            uVar23 = uVar23 ^ uVar22;
            uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
            uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
            uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
            uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
            uVar15 = (uVar16 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001c528:
            uVar14 = uVar15;
            if (5 < uVar14) {
                uVar14 = 6;
            }
            uVar14 = *(sym.PalFilterMatch_unsigned_int__unsigned_int___clone_.__ZL14PalFilterMatchjj.maxDistance +
                      uVar14 * 4);
            uVar26 = uVar18;
            goto code_r0x0001c7ec;
        }
        uVar19 = uVar19 + (uVar19 - uStack_70 >> 8);
        uVar29 = uVar19;
        uVar14 = uVar19 + 1;
        uVar19 = uStack_78._4_4_;
        iVar6 = uStack_70;
    }
    else {
code_r0x0001c3c4:
        uVar17 = 4;
        if (uVar16 < 1) {
            uVar17 = -uVar16;
        }
        uStack_a8 = uVar16;
        uVar20 = *(&stack0xffffffffffffff38 + (uVar17 + 4) * 4);
        iVar7 = uVar17 * 4;
        *(&stack0xffffffffffffff44 + iVar7) = *(&stack0xffffffffffffff40 + iVar7);
        *(&stack0xffffffffffffff3c + iVar7) = *(&stack0xffffffffffffff38 + iVar7);
        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar20);
        uVar15 = uStack_70 & 0xffffffff;
        uVar18 = uVar19 - uStack_70;
        iVar6 = uStack_70;
        if (uVar18 != 0) {
            if (uVar18 == 1) {
                iVar6 = uStack_70 + 1;
                uStack_70 = CONCAT44(uStack_70._4_4_,iVar6);
                uVar30 = uStack_108 & 0xffffffff;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                puStack_110[uVar30] = *(iStack_148 + uVar15);
                iStack_7c = iStack_7c + -1;
            }
            else {
                puVar12 = iStack_148 + uVar15;
                if (uStack_140 < uVar19 + 0xf) {
                    sym.imp.memcpy(puStack_110 + (uStack_108 & 0xffffffff),puVar12,uVar18);
                }
                else {
                    puVar9 = puStack_110 + (uStack_108 & 0xffffffff);
                    do {
                        puVar10 = puVar12 + 2;
                        uVar25 = *puVar12;
                        puVar9[1] = puVar12[1];
                        *puVar9 = uVar25;
                        puVar9 = puVar9 + 2;
                        puVar12 = puVar10;
                    } while (puVar10 < iStack_148 + uVar19);
                }
                iVar6 = uStack_70 + uVar18;
                iStack_7c = iStack_7c - uVar18;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar18);
            }
        }
        iVar6 = iVar6 + uVar14;
        uStack_70 = CONCAT44(uStack_70._4_4_,iVar6);
        if (uVar16 < 1) {
            uVar16 = 7;
        }
        else {
            uVar16 = uVar16 + 7;
            uVar26 = 0x1c - LZCOUNT(uVar16);
            *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar16 & 7 | uVar26 * '\b';
            uVar15 = uStack_d8 & 0xffffffff;
            uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
            *(iStack_d0 + uVar15 * 4) = (uVar16 >> 3 & (-1 << (uVar26 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar26 & 0x1f));
            iStack_7c = iStack_7c + -5;
            uVar16 = 0x1f;
        }
        uVar26 = uVar18 - 3;
        if (2 < uVar18) {
            uVar18 = uVar26;
            if (0xfe < uVar26) {
                uVar18 = 0xff;
            }
            uVar24 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar18;
            iVar21 = iStack_7c + -1;
            if (0xfe < uVar26) {
                *(iStack_100 + uVar24) = uVar26;
                uVar24 = uStack_f8 + 5;
                iVar21 = iStack_7c + -5;
            }
            iStack_7c = iVar21;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar24);
            uVar18 = 3;
        }
        uVar26 = uVar14 - 2;
        uVar24 = uVar26 - uVar16;
        if (uVar16 <= uVar26) {
            uVar26 = uVar24;
            if (0xfe < uVar24) {
                uVar26 = 0xff;
            }
            uVar28 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar26;
            iVar21 = iStack_7c + -1;
            if (0xfe < uVar24) {
                *(iStack_100 + uVar28) = uVar24;
                uVar28 = uStack_f8 + 5;
                iVar21 = iStack_7c + -5;
            }
            iStack_7c = iVar21;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar28);
            uVar26 = uVar16;
        }
        uVar15 = uStack_e8 & 0xffffffff;
        uVar16 = uStack_e8 + 1;
        uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar16);
        *(iStack_f0 + uVar15) = uVar18 * '@' + (uVar17 << 3) + uVar26;
        if (uVar16 <= uStack_f8) {
            uVar16 = uStack_f8;
        }
        iVar21 = iStack_7c + -1;
        if (0x3fff < uVar16) {
            iVar21 = 0;
        }
        iStack_7c = iStack_7c + -1;
        uStack_78 = CONCAT44(iVar21 + iVar6,uStack_78);
        uVar14 = uVar14 + uVar19;
        uVar19 = iVar21 + iVar6;
    }
    uVar30 = uVar14;
    uVar16 = uVar14 + 9;
    if (uVar19 <= uVar14 || uVar13 < uVar16) goto code_r0x0001d900;
    goto code_r0x0001c29c;
code_r0x0001cb24:
    if (*(arg3 + uVar17 + uVar15) == *(arg3 + uVar16 + uVar15)) goto code_r0x0001cb3c;
    uVar16 = 0xfffffffe;
code_r0x0001cbd4:
    uVar14 = uVar15;
    goto code_r0x0001c3b8;
code_r0x0001cb3c:
    uVar15 = uVar15 + 1;
    if (uVar14 == uVar15) goto code_r0x0001cb48;
    goto code_r0x0001cb24;
code_r0x0001cb48:
    uVar16 = 0xfffffffe;
    goto code_r0x0001c3b8;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001caec:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar16 + uVar15)) goto code_r0x0001c7f4;
    }
    uVar15 = uVar14;
    goto code_r0x0001c7f4;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001cb60:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar26 + uVar15)) goto code_r0x0001c7d0;
    }
    uVar15 = uVar14;
    goto code_r0x0001c7d0;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001cba0:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar18 + uVar15)) goto code_r0x0001c528;
    }
    uVar15 = uVar14;
    goto code_r0x0001c528;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar16 = uVar16 + 1;
        uVar14 = uVar14 + 1;
        if (uVar24 == uVar30) break;
code_r0x0001cbe4:
        if (*(arg3 + uVar14) != *(arg3 + uVar16)) goto code_r0x0001c8cc;
    }
    uVar30 = uVar24;
    goto code_r0x0001c8cc;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar24 = uVar24 + 1;
        if (uVar28 == uVar30) break;
code_r0x0001cc1c:
        if (*(arg3 + uVar24) != *(arg3 + uVar14 + uVar30)) goto code_r0x0001ca30;
    }
    uVar30 = uVar28;
    goto code_r0x0001ca30;
    while( true ) {
        uVar15 = uVar15 + 1;
        uVar16 = uVar16 + 1;
        uVar14 = uVar14 + 1;
        if (uVar24 == uVar15) break;
code_r0x0001cc58:
        if (*(arg3 + uVar14) != *(arg3 + uVar16)) goto code_r0x0001c970;
    }
    uVar15 = uVar24;
    goto code_r0x0001c970;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001cd50:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar16 + uVar15)) goto code_r0x0001cdb4;
    }
    uVar16 = 0;
    goto code_r0x0001d13c;
code_r0x0001cdb4:
    uVar14 = uVar15;
    uVar16 = 0;
    goto code_r0x0001d13c;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001cd88:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar16 + uVar15)) {
            uVar16 = 0xffffffff;
            goto code_r0x0001ceb0;
        }
    }
    uVar16 = 0xffffffff;
code_r0x0001d13c:
    if (uVar14 != 0) {
        goto code_r0x0001d144;
    }
code_r0x0001d1b4:
    uVar15 = *(arg3 + uVar30);
    uVar23 = uVar15 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f);
    uVar22 = uVar15 * -0x6834b3e24f000000 >> (uVar27 & 0x3f);
    uVar24 = uVar15 * 0x3779b100 >> 0x14;
    uVar16 = *(pvVar4 + uVar23 * 4);
    uVar26 = *(pvVar4 + uVar22 * 4);
    uVar18 = *(pvVar3 + uVar24 * 4);
    uVar28 = uVar29;
    uVar14 = uVar28 + 1;
    uVar29 = uVar14;
    if (uVar14 < uVar17) {
        iVar6 = ~uVar28 + uVar17;
        do {
            uVar20 = uVar29;
            *(s + (*(arg3 + uVar29) * 0x3779b100 >> 0x14) * 4) = uVar20;
            iVar7 = *(arg3 + uVar29);
            *(s_00 + (iVar7 * -0x6834b3e24f000000 >> (uVar27 & 0x3f)) * 4) = uVar20;
            *(s_00 + (iVar7 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4) = uVar20;
            uVar29 = uVar29 + 1;
            iVar6 = iVar6 + -1;
        } while (iVar6 != 0);
        uVar29 = uVar30;
    }
    uVar11 = *(arg3 + uVar16);
    uVar8 = *(arg3 + uVar26);
    uVar25 = *(arg3 + uVar18);
    *(pvVar3 + uVar24 * 4) = uVar17;
    *(pvVar4 + uVar22 * 4) = uVar17;
    *(pvVar4 + uVar23 * 4) = uVar17;
    if (((uVar11 ^ uVar15) & 0xffffffffffffff) == 0) {
        uVar26 = uVar17 - uVar16;
        uVar14 = uVar13 - uVar17;
        uVar15 = 7;
        do {
            uVar18 = uVar15 + 8;
            if (uVar14 < uVar18) {
                if (uVar15 < uVar14) goto code_r0x0001cdc8;
                goto code_r0x0001d574;
            }
            uVar22 = *(arg3 + uVar15 + uVar30);
            uVar23 = *(arg3 + uVar15 + uVar16);
            uVar15 = uVar18;
        } while (uVar22 == uVar23);
        uVar23 = uVar23 ^ uVar22;
        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
        uVar15 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d574:
        uVar18 = uVar15;
        if (uVar18 != 0) {
            if (((uVar17 < uVar26 + 8) || (uVar14 = uVar17 - uStack_70, uVar14 < 1)) ||
               (puVar2 = arg3 + (uVar17 - 8), uVar15 = *(puVar2 - uVar26) ^ *puVar2, uVar15 >> 0x38 != 0)) {
                if (uVar18 < 0x28) {
                    iVar6 = 0;
                    if (uVar26 != 0) {
                        iVar6 = 0x24 - LZCOUNT(uVar26 + 7);
                    }
                    uVar19 = uVar17 + 1;
                    uVar15 = uVar19;
                    if (*(arg3 + uVar19) == *(arg3 + (uVar19 - uStack_b8))) {
                        uVar24 = uVar13 - uVar19;
                        uVar14 = uVar17 + 3;
                        uVar16 = uVar14 - uStack_b8;
                        uVar30 = 2;
                        do {
                            uVar28 = uVar30 + 8;
                            if (uVar24 < uVar28) {
                                if (uVar30 < uVar24) goto code_r0x0001cec0;
                                goto code_r0x0001d650;
                            }
                            uVar22 = *(arg3 + uVar30 + uVar15);
                            uVar23 = *(arg3 + uVar30 + (uVar19 - uStack_b8));
                            uVar16 = uVar16 + 8;
                            uVar14 = uVar14 + 8;
                            uVar30 = uVar28;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar30 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar30 = (uVar30 & 0xcccccccccccccccc) >> 2 | (uVar30 & 0x3333333333333333) << 2;
                        uVar30 = (uVar30 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar30 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar30 = (uVar30 & 0xff00ff00ff00ff00) >> 8 | (uVar30 & 0xff00ff00ff00ff) << 8;
                        uVar30 = (uVar30 & 0xffff0000ffff0000) >> 0x10 | (uVar30 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar28 + (LZCOUNT(uVar30 >> 0x20 | uVar30 << 0x20) >> 3)) - 8;
code_r0x0001d650:
                        uVar14 = uVar30;
                        if ((uVar14 != 0) && ((uVar18 - uVar14) * 4 + 4 < iVar6)) {
                            uVar16 = 0;
                            goto code_r0x0001d144;
                        }
                    }
                    uVar30 = *(arg3 + uVar15);
                    uVar23 = uVar30 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f);
                    uVar22 = uVar30 * -0x6834b3e24f000000 >> (uVar27 & 0x3f);
                    uVar5 = uVar30 * 0x3779b100 >> 0x14;
                    uVar24 = *(pvVar4 + uVar23 * 4);
                    uVar28 = *(pvVar4 + uVar22 * 4);
                    uVar16 = *(pvVar3 + uVar5 * 4);
                    iVar21 = uVar29;
                    uVar14 = iVar21 + 1;
                    uVar29 = uVar14;
                    if (uVar14 < uVar19) {
                        iVar21 = uVar17 - iVar21;
                        do {
                            uVar20 = uVar29;
                            *(s + (*(arg3 + uVar29) * 0x3779b100 >> 0x14) * 4) = uVar20;
                            iVar7 = *(arg3 + uVar29);
                            *(s_00 + (iVar7 * -0x6834b3e24f000000 >> (uVar27 & 0x3f)) * 4) = uVar20;
                            *(s_00 + (iVar7 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4) = uVar20;
                            uVar29 = uVar29 + 1;
                            iVar21 = iVar21 + -1;
                        } while (iVar21 != 0);
                        uVar29 = uVar15;
                    }
                    uVar11 = *(arg3 + uVar24);
                    uVar8 = *(arg3 + uVar28);
                    uVar25 = *(arg3 + uVar16);
                    *(pvVar3 + uVar5 * 4) = uVar19;
                    *(pvVar4 + uVar22 * 4) = uVar19;
                    *(pvVar4 + uVar23 * 4) = uVar19;
                    if (((uVar11 ^ uVar30) & 0xffffffffffffff) == 0) {
                        uVar16 = uVar19 - uVar24;
                        uVar28 = uVar13 - uVar19;
                        uVar30 = 7;
                        uVar14 = uVar17;
                        do {
                            uVar14 = uVar14 + 8;
                            uVar5 = uVar30 + 8;
                            if (uVar28 < uVar5) {
                                if (uVar30 < uVar28) goto code_r0x0001cef8;
                                goto code_r0x0001d870;
                            }
                            uVar22 = *(arg3 + uVar30 + uVar15);
                            uVar23 = *(arg3 + uVar30 + uVar24);
                            uVar30 = uVar5;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar5 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d870:
                        uVar14 = uVar30;
                        if (uVar14 != 0) {
                            iVar21 = 0;
                            if (uVar16 != 0) {
                                iVar21 = 0x24 - LZCOUNT(uVar16 + 7);
                            }
                            if (iVar21 + (uVar18 - uVar14) * 4 + 4 < iVar6) goto code_r0x0001d144;
                        }
                    }
                    else if (((uVar8 ^ uVar30) & 0xffffffffff) == 0) {
                        uVar16 = uVar13 - uVar19;
                        uVar14 = uVar17 + 6;
                        uVar30 = 5;
                        do {
                            uVar24 = uVar30 + 8;
                            if (uVar16 < uVar24) {
                                if (uVar30 < uVar16) goto code_r0x0001cf6c;
                                goto code_r0x0001d84c;
                            }
                            uVar22 = *(arg3 + uVar30 + uVar15);
                            uVar23 = *(arg3 + uVar30 + uVar28);
                            uVar14 = uVar14 + 8;
                            uVar30 = uVar24;
                        } while (uVar22 == uVar23);
                        uVar23 = uVar23 ^ uVar22;
                        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar24 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d84c:
                        uVar14 = uVar30;
                        if (5 < uVar14) {
                            uVar14 = 6;
                        }
                        uVar16 = uVar19 - uVar28;
                        if (uVar16 < *(
                                      sym.PalFilterMatch_unsigned_int__unsigned_int___clone_.__ZL14PalFilterMatchjj.maxDistance
                                      + uVar14 * 4)) goto code_r0x0001d870;
                    }
                    else if (((uVar25 ^ uVar30) & 0xffffff) == 0) {
                        uVar24 = uVar13 - uVar19;
                        uVar14 = uVar17 + 4;
                        uVar30 = 3;
                        do {
                            uVar28 = uVar30 + 8;
                            if (uVar24 < uVar28) {
                                if (uVar30 < uVar24) goto code_r0x0001cfa8;
                                goto code_r0x0001d76c;
                            }
                            uVar23 = *(arg3 + uVar30 + uVar19);
                            uVar15 = *(arg3 + uVar30 + uVar16);
                            uVar14 = uVar14 + 8;
                            uVar30 = uVar28;
                        } while (uVar23 == uVar15);
                        uVar15 = uVar15 ^ uVar23;
                        uVar15 = (uVar15 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar15 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar28 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d76c:
                        uVar14 = uVar30;
                        if (5 < uVar14) {
                            uVar14 = 6;
                        }
                        uVar16 = uVar19 - uVar16;
                        if (uVar16 < *(
                                      sym.PalFilterMatch_unsigned_int__unsigned_int___clone_.__ZL14PalFilterMatchjj.maxDistance
                                      + uVar14 * 4)) goto code_r0x0001d870;
                    }
                    uVar19 = uVar17 + 2;
                    if (((*(arg3 + (uVar19 - uStack_b8)) ^ *(arg3 + uVar19)) & 0xffffff) == 0) {
                        uVar24 = uVar13 - uVar19;
                        uVar14 = uVar17 + 5;
                        uVar16 = uVar14 - uStack_b8;
                        uVar15 = 3;
                        do {
                            uVar28 = uVar15 + 8;
                            if (uVar24 < uVar28) {
                                if (uVar15 < uVar24) goto code_r0x0001cf34;
                                goto code_r0x0001cd24;
                            }
                            uVar23 = *(arg3 + uVar15 + uVar19);
                            uVar30 = *(arg3 + uVar15 + (uVar19 - uStack_b8));
                            uVar16 = uVar16 + 8;
                            uVar14 = uVar14 + 8;
                            uVar15 = uVar28;
                        } while (uVar23 == uVar30);
                        uVar30 = uVar30 ^ uVar23;
                        uVar15 = (uVar30 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar30 & 0x5555555555555555) << 1;
                        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
                        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
                        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
                        uVar15 = (uVar28 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001cd24:
                        uVar14 = uVar15;
                        if ((uVar14 != 0) && ((uVar18 - uVar14) * 4 + 8 < iVar6)) {
                            uVar16 = 0;
                            goto code_r0x0001d144;
                        }
                    }
                    uVar14 = uVar18;
                    uVar19 = uVar17;
                    goto code_r0x0001d8cc;
                }
                uVar16 = uVar26;
                uVar14 = uVar18;
            }
            else {
                uVar19 = LZCOUNT(uVar15 | 1) >> 3;
                if (uVar14 <= uVar19) {
                    uVar19 = uVar14;
                }
                uVar14 = uVar19 + uVar18;
                uVar19 = uVar17 - uVar19;
code_r0x0001d8cc:
                uVar16 = uVar26;
                if (uVar14 == 0) goto code_r0x0001d8dc;
            }
code_r0x0001d144:
            uVar17 = 4;
            if (uVar16 < 1) {
                uVar17 = -uVar16;
            }
            uStack_a8 = uVar16;
            uVar20 = *(&stack0xffffffffffffff38 + (uVar17 + 4) * 4);
            iVar7 = uVar17 * 4;
            *(&stack0xffffffffffffff44 + iVar7) = *(&stack0xffffffffffffff40 + iVar7);
            *(&stack0xffffffffffffff3c + iVar7) = *(&stack0xffffffffffffff38 + iVar7);
            uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar20);
            uVar15 = uStack_70 & 0xffffffff;
            uVar18 = uVar19 - uStack_70;
            iVar6 = uStack_70;
            if (uVar18 != 0) {
                if (uVar18 == 1) {
                    iVar6 = uStack_70 + 1;
                    uStack_70 = CONCAT44(uStack_70._4_4_,iVar6);
                    uVar30 = uStack_108 & 0xffffffff;
                    uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                    puStack_110[uVar30] = *(iStack_148 + uVar15);
                    iStack_7c = iStack_7c + -1;
                }
                else {
                    puVar12 = iStack_148 + uVar15;
                    if (uStack_140 < uVar19 + 0xf) {
                        sym.imp.memcpy(puStack_110 + (uStack_108 & 0xffffffff),puVar12,uVar18);
                    }
                    else {
                        puVar9 = puStack_110 + (uStack_108 & 0xffffffff);
                        do {
                            puVar10 = puVar12 + 2;
                            uVar25 = *puVar12;
                            puVar9[1] = puVar12[1];
                            *puVar9 = uVar25;
                            puVar9 = puVar9 + 2;
                            puVar12 = puVar10;
                        } while (puVar10 < iStack_148 + uVar19);
                    }
                    iVar6 = uStack_70 + uVar18;
                    iStack_7c = iStack_7c - uVar18;
                    uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar18);
                }
            }
            iVar6 = iVar6 + uVar14;
            uStack_70 = CONCAT44(uStack_70._4_4_,iVar6);
            if (uVar16 < 1) {
                uVar16 = 7;
            }
            else {
                uVar16 = uVar16 + 7;
                uVar26 = 0x1c - LZCOUNT(uVar16);
                *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar16 & 7 | uVar26 * '\b';
                uVar15 = uStack_d8 & 0xffffffff;
                uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
                *(iStack_d0 + uVar15 * 4) =
                     (uVar16 >> 3 & (-1 << (uVar26 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar26 & 0x1f));
                iStack_7c = iStack_7c + -5;
                uVar16 = 0x1f;
            }
            uVar26 = uVar18 - 3;
            if (2 < uVar18) {
                uVar18 = uVar26;
                if (0xfe < uVar26) {
                    uVar18 = 0xff;
                }
                uVar24 = uStack_f8 + 1;
                *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar18;
                iVar21 = iStack_7c + -1;
                if (0xfe < uVar26) {
                    *(iStack_100 + uVar24) = uVar26;
                    uVar24 = uStack_f8 + 5;
                    iVar21 = iStack_7c + -5;
                }
                iStack_7c = iVar21;
                uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar24);
                uVar18 = 3;
            }
            uVar26 = uVar14 - 2;
            uVar24 = uVar26 - uVar16;
            if (uVar16 <= uVar26) {
                uVar26 = uVar24;
                if (0xfe < uVar24) {
                    uVar26 = 0xff;
                }
                uVar28 = uStack_f8 + 1;
                *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar26;
                iVar21 = iStack_7c + -1;
                if (0xfe < uVar24) {
                    *(iStack_100 + uVar28) = uVar24;
                    uVar28 = uStack_f8 + 5;
                    iVar21 = iStack_7c + -5;
                }
                iStack_7c = iVar21;
                uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar28);
                uVar26 = uVar16;
            }
            uVar15 = uStack_e8 & 0xffffffff;
            uVar16 = uStack_e8 + 1;
            uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar16);
            *(iStack_f0 + uVar15) = uVar18 * '@' + (uVar17 << 3) + uVar26;
            if (uVar16 <= uStack_f8) {
                uVar16 = uStack_f8;
            }
            iVar21 = iStack_7c + -1;
            if (0x3fff < uVar16) {
                iVar21 = 0;
            }
            iStack_7c = iStack_7c + -1;
            uStack_78 = CONCAT44(iVar21 + iVar6,uStack_78);
            uVar14 = uVar14 + uVar19;
            uVar19 = iVar21 + iVar6;
            goto code_r0x0001d8f0;
        }
    }
    else if (((uVar8 ^ uVar15) & 0xffffffffff) == 0) {
        uVar14 = uVar13 - uVar17;
        uVar15 = 5;
        do {
            uVar16 = uVar15 + 8;
            if (uVar14 < uVar16) {
                if (uVar15 < uVar14) goto code_r0x0001ce3c;
                goto code_r0x0001d550;
            }
            uVar22 = *(arg3 + uVar15 + uVar30);
            uVar23 = *(arg3 + uVar15 + uVar26);
            uVar15 = uVar16;
        } while (uVar22 == uVar23);
        uVar23 = uVar23 ^ uVar22;
        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
        uVar15 = (uVar16 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d550:
        uVar14 = uVar15;
        if (5 < uVar14) {
            uVar14 = 6;
        }
        uVar14 = *(sym.PalFilterMatch_unsigned_int__unsigned_int___clone_.__ZL14PalFilterMatchjj.maxDistance +
                  uVar14 * 4);
code_r0x0001d56c:
        uVar26 = uVar17 - uVar26;
        if (uVar26 < uVar14) goto code_r0x0001d574;
    }
    else if (((uVar25 ^ uVar15) & 0xffffff) == 0) {
        uVar14 = uVar13 - uVar17;
        uVar15 = 3;
        do {
            uVar16 = uVar15 + 8;
            if (uVar14 < uVar16) {
                if (uVar15 < uVar14) goto code_r0x0001ce7c;
                goto code_r0x0001d2a8;
            }
            uVar22 = *(arg3 + uVar15 + uVar30);
            uVar23 = *(arg3 + uVar15 + uVar18);
            uVar15 = uVar16;
        } while (uVar22 == uVar23);
        uVar23 = uVar23 ^ uVar22;
        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
        uVar15 = (uVar16 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
code_r0x0001d2a8:
        uVar14 = uVar15;
        if (5 < uVar14) {
            uVar14 = 6;
        }
        uVar14 = *(sym.PalFilterMatch_unsigned_int__unsigned_int___clone_.__ZL14PalFilterMatchjj.maxDistance +
                  uVar14 * 4);
        uVar26 = uVar18;
        goto code_r0x0001d56c;
    }
code_r0x0001d8dc:
    uVar19 = uVar19 + (uVar19 - uStack_70 >> 8);
    uVar29 = uVar19;
    uVar14 = uVar19 + 1;
    uVar19 = uStack_78._4_4_;
    iVar6 = uStack_70;
code_r0x0001d8f0:
    uVar30 = uVar14;
    uVar16 = uVar14 + 9;
    if (uVar19 <= uVar14 || uVar13 < uVar16) goto code_r0x0001d900;
    goto code_r0x0001d020;
code_r0x0001ce00:
    if (*(arg3 + uVar17 + uVar15) == *(arg3 + uVar16 + uVar15)) goto code_r0x0001ce18;
    uVar16 = 0xfffffffe;
code_r0x0001ceb0:
    uVar14 = uVar15;
    goto code_r0x0001d13c;
code_r0x0001ce18:
    uVar15 = uVar15 + 1;
    if (uVar14 == uVar15) goto code_r0x0001ce24;
    goto code_r0x0001ce00;
code_r0x0001ce24:
    uVar16 = 0xfffffffe;
    goto code_r0x0001d13c;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001cdc8:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar16 + uVar15)) goto code_r0x0001d574;
    }
    uVar15 = uVar14;
    goto code_r0x0001d574;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001ce3c:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar26 + uVar15)) goto code_r0x0001d550;
    }
    uVar15 = uVar14;
    goto code_r0x0001d550;
    while (uVar15 = uVar15 + 1, uVar14 != uVar15) {
code_r0x0001ce7c:
        if (*(arg3 + uVar17 + uVar15) != *(arg3 + uVar18 + uVar15)) goto code_r0x0001d2a8;
    }
    uVar15 = uVar14;
    goto code_r0x0001d2a8;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar16 = uVar16 + 1;
        uVar14 = uVar14 + 1;
        if (uVar24 == uVar30) break;
code_r0x0001cec0:
        if (*(arg3 + uVar14) != *(arg3 + uVar16)) goto code_r0x0001d650;
    }
    uVar30 = uVar24;
    goto code_r0x0001d650;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar14 = uVar14 + 1;
        if (uVar28 == uVar30) break;
code_r0x0001cef8:
        if (*(arg3 + uVar14) != *(arg3 + uVar24 + uVar30)) goto code_r0x0001d870;
    }
    uVar30 = uVar28;
    goto code_r0x0001d870;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar14 = uVar14 + 1;
        if (uVar16 == uVar30) break;
code_r0x0001cf6c:
        if (*(arg3 + uVar14) != *(arg3 + uVar28 + uVar30)) goto code_r0x0001d84c;
    }
    uVar30 = uVar16;
    goto code_r0x0001d84c;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar14 = uVar14 + 1;
        if (uVar24 == uVar30) break;
code_r0x0001cfa8:
        if (*(arg3 + uVar14) != *(arg3 + uVar16 + uVar30)) goto code_r0x0001d76c;
    }
    uVar30 = uVar24;
    goto code_r0x0001d76c;
    while( true ) {
        uVar15 = uVar15 + 1;
        uVar16 = uVar16 + 1;
        uVar14 = uVar14 + 1;
        if (uVar24 == uVar15) break;
code_r0x0001cf34:
        if (*(arg3 + uVar14) != *(arg3 + uVar16)) goto code_r0x0001cd24;
    }
    uVar15 = uVar24;
    goto code_r0x0001cd24;
    while (uVar15 = uVar15 + 1, uVar16 != uVar15) {
code_r0x0001bdf8:
        if (*(arg3 + uVar19 + uVar15) != *(arg3 + uVar14 + uVar15)) goto code_r0x0001bef0;
    }
    uVar15 = uVar16;
code_r0x0001bef0:
    iVar6 = uVar15;
    if (iVar6 != 0) {
        uVar14 = 0;
        goto code_r0x0001c000;
    }
code_r0x0001befc:
    uVar15 = *(arg3 + uVar30);
    uVar23 = uVar15 * 0x5d97cb4c1db10000 >> (uVar27 & 0x3f);
    uVar16 = *(pvVar4 + uVar23 * 4);
    uVar17 = uVar29;
    uVar14 = uVar17 + 1;
    uVar29 = uVar14;
    if (uVar14 < uVar19) {
        iVar6 = ~uVar17 + uVar19;
        do {
            *(s_00 + (*(arg3 + uVar29) * 0x5d97cb4c1db10000 >> (uVar27 & 0x3f)) * 4) = uVar29;
            uVar29 = uVar29 + 1;
            iVar6 = iVar6 + -1;
        } while (iVar6 != 0);
        uVar29 = uVar30;
    }
    uVar22 = *(arg3 + uVar16);
    *(pvVar4 + uVar23 * 4) = uVar19;
    if (((uVar22 ^ uVar15) & 0xffffffffffff) == 0) {
        uVar14 = uVar19 - uVar16;
        uVar17 = uVar13 - uVar19;
        uVar15 = 6;
        do {
            uVar18 = uVar15 + 8;
            if (uVar17 < uVar18) {
                if (uVar15 < uVar17) goto code_r0x0001be30;
                goto code_r0x0001bfbc;
            }
            uVar22 = *(arg3 + uVar15 + uVar30);
            uVar23 = *(arg3 + uVar15 + uVar16);
            uVar15 = uVar18;
        } while (uVar22 == uVar23);
        uVar23 = uVar23 ^ uVar22;
        uVar15 = (uVar23 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar23 & 0x5555555555555555) << 1;
        uVar15 = (uVar15 & 0xcccccccccccccccc) >> 2 | (uVar15 & 0x3333333333333333) << 2;
        uVar15 = (uVar15 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar15 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar15 = (uVar15 & 0xff00ff00ff00ff00) >> 8 | (uVar15 & 0xff00ff00ff00ff) << 8;
        uVar15 = (uVar15 & 0xffff0000ffff0000) >> 0x10 | (uVar15 & 0xffff0000ffff) << 0x10;
        uVar15 = (uVar18 + (LZCOUNT(uVar15 >> 0x20 | uVar15 << 0x20) >> 3)) - 8;
        goto code_r0x0001bfbc;
    }
code_r0x0001bf64:
    uVar19 = uVar19 + (uVar19 - uStack_70 >> 8);
    uVar29 = uVar19;
    uVar19 = uVar19 + 1;
    uVar14 = uStack_78._4_4_;
    uVar15 = uStack_70;
code_r0x0001c26c:
    iVar6 = uVar15;
    uVar30 = uVar19;
    uVar16 = uVar19 + 9;
    if (uVar14 <= uVar19 || uVar13 < uVar16) goto code_r0x0001d900;
    goto code_r0x0001be94;
    while (uVar15 = uVar15 + 1, uVar17 != uVar15) {
code_r0x0001be30:
        if (*(arg3 + uVar19 + uVar15) != *(arg3 + uVar16 + uVar15)) goto code_r0x0001bfbc;
    }
    uVar15 = uVar17;
code_r0x0001bfbc:
    iVar6 = uVar15;
    if (iVar6 != 0) {
        if (((uVar14 + 8 <= uVar19) && (uVar16 = uVar19 - uStack_70, 0 < uVar16)) &&
           (puVar2 = arg3 + (uVar19 - 8), uVar15 = *(puVar2 - uVar14) ^ *puVar2, uVar15 >> 0x38 == 0)) {
            uVar17 = LZCOUNT(uVar15 | 1) >> 3;
            if (uVar16 <= uVar17) {
                uVar17 = uVar16;
            }
            uVar19 = uVar19 - uVar17;
            iVar6 = uVar17 + iVar6;
            if (iVar6 == 0) goto code_r0x0001bf64;
        }
code_r0x0001c000:
        uVar16 = 4;
        if (uVar14 < 1) {
            uVar16 = -uVar14;
        }
        uStack_a8 = uVar14;
        uVar20 = *(&stack0xffffffffffffff38 + (uVar16 + 4) * 4);
        iVar7 = uVar16 * 4;
        *(&stack0xffffffffffffff44 + iVar7) = *(&stack0xffffffffffffff40 + iVar7);
        *(&stack0xffffffffffffff3c + iVar7) = *(&stack0xffffffffffffff38 + iVar7);
        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar20);
        uVar15 = uStack_70 & 0xffffffff;
        uVar17 = uVar19 - uStack_70;
        iVar21 = uStack_70;
        if (uVar17 != 0) {
            if (uVar17 == 1) {
                iVar21 = uStack_70 + 1;
                uStack_70 = CONCAT44(uStack_70._4_4_,iVar21);
                uVar30 = uStack_108 & 0xffffffff;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                puStack_110[uVar30] = *(iStack_148 + uVar15);
                iStack_7c = iStack_7c + -1;
            }
            else {
                puVar12 = iStack_148 + uVar15;
                if (uStack_140 < uVar19 + 0xf) {
                    sym.imp.memcpy(puStack_110 + (uStack_108 & 0xffffffff),puVar12,uVar17);
                }
                else {
                    puVar9 = puStack_110 + (uStack_108 & 0xffffffff);
                    do {
                        puVar10 = puVar12 + 2;
                        uVar25 = *puVar12;
                        puVar9[1] = puVar12[1];
                        *puVar9 = uVar25;
                        puVar9 = puVar9 + 2;
                        puVar12 = puVar10;
                    } while (puVar10 < iStack_148 + uVar19);
                }
                iVar21 = uStack_70 + uVar17;
                iStack_7c = iStack_7c - uVar17;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar17);
            }
        }
        uVar18 = iVar21 + iVar6;
        uStack_70 = CONCAT44(uStack_70._4_4_,uVar18);
        if (uVar14 < 1) {
            uVar14 = 7;
        }
        else {
            uVar14 = uVar14 + 7;
            uVar26 = 0x1c - LZCOUNT(uVar14);
            *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar14 & 7 | uVar26 * '\b';
            uVar15 = uStack_d8 & 0xffffffff;
            uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
            *(iStack_d0 + uVar15 * 4) = (uVar14 >> 3 & (-1 << (uVar26 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar26 & 0x1f));
            iStack_7c = iStack_7c + -5;
            uVar14 = 0x1f;
        }
        uVar26 = uVar17 - 3;
        if (2 < uVar17) {
            uVar17 = uVar26;
            if (0xfe < uVar26) {
                uVar17 = 0xff;
            }
            uVar24 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar17;
            iVar21 = iStack_7c + -1;
            if (0xfe < uVar26) {
                *(iStack_100 + uVar24) = uVar26;
                uVar24 = uStack_f8 + 5;
                iVar21 = iStack_7c + -5;
            }
            iStack_7c = iVar21;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar24);
            uVar17 = 3;
        }
        uVar26 = iVar6 - 2;
        uVar24 = uVar26 - uVar14;
        if (uVar14 <= uVar26) {
            uVar26 = uVar24;
            if (0xfe < uVar24) {
                uVar26 = 0xff;
            }
            uVar28 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar26;
            iVar21 = iStack_7c + -1;
            if (0xfe < uVar24) {
                *(iStack_100 + uVar28) = uVar24;
                uVar28 = uStack_f8 + 5;
                iVar21 = iStack_7c + -5;
            }
            iStack_7c = iVar21;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar28);
            uVar26 = uVar14;
        }
        uVar15 = uStack_e8 & 0xffffffff;
        uVar14 = uStack_e8 + 1;
        uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar14);
        *(iStack_f0 + uVar15) = uVar17 * '@' + (uVar16 << 3) + uVar26;
        if (uVar14 <= uStack_f8) {
            uVar14 = uStack_f8;
        }
        iVar21 = iStack_7c + -1;
        if (0x3fff < uVar14) {
            iVar21 = 0;
        }
        iStack_7c = iStack_7c + -1;
        uStack_78 = CONCAT44(iVar21 + uVar18,uStack_78);
        uVar19 = iVar6 + uVar19;
        uVar14 = iVar21 + uVar18;
        uVar15 = uVar18;
        goto code_r0x0001c26c;
    }
    goto code_r0x0001bf64;
}

