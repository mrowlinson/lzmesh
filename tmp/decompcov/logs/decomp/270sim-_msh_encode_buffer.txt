
//WARNING: Removing unreachable block (ram,0x00025d2a2dbc)

int sym._msh_encode_buffer(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6)

{
    uint64_t *puVar1;
    void *pvVar2;
    void *pvVar3;
    uint32_t uVar4;
    int iVar5;
    int64_t iVar6;
    uint64_t uVar7;
    ulong *puVar8;
    ulong *puVar9;
    uint64_t uVar10;
    ulong *puVar11;
    uint32_t uVar12;
    uint32_t uVar13;
    uint64_t uVar14;
    uint32_t uVar15;
    uint32_t uVar16;
    uint32_t uVar17;
    uint32_t uVar18;
    uint uVar19;
    int iVar20;
    void *s;
    uint64_t uVar21;
    uint64_t uVar22;
    uint32_t uVar23;
    ulong uVar24;
    uint32_t uVar25;
    uchar *puVar26;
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
    uVar12 = arg4;
    uStack_140 = arg4 & 0xffffffff;
    uStack_130 = arg2 << 0x20;
    uStack_118 = 0x2156c;
    uStack_128 = arg5 + 0x1fU & 0xffffffffffffffe0;
    puVar26 = uStack_128 + 0x2200;
    iStack_f0 = uStack_128 + 0x11800;
    iStack_100 = uStack_128 + 0x15800;
    iStack_e0 = uStack_128 + 0x19820;
    iStack_d0 = uStack_128 + 0x1d820;
    iStack_120 = uStack_128 + 0x2d820;
    auStack_c0 = *0x25d300388;
    auStack_c8 = *0x25d300380;
    uStack_b0 = *0x25d300398;
    uStack_b8 = *0x25d300390;
    uStack_a8 = 1;
    uStack_84 = 1;
    uStack_9c = *0x25d300388;
    uStack_98 = *0x25d300388 >> 0x20;
    uStack_a4 = *0x25d300380;
    uStack_a0 = *0x25d300380 >> 0x20;
    uStack_8c = *0x25d300398;
    uStack_88 = *0x25d300398 >> 0x20;
    uStack_94 = *0x25d300390;
    uStack_90 = *0x25d300390 >> 0x20;
    uStack_78 = 0x400000000000;
    uStack_80 = 0x4000;
    iStack_7c = 0x4000;
    uVar13 = arg6;
    uVar18 = 0x12;
    if (8 < uVar13) {
        uVar18 = 0x15;
    }
    uVar15 = 0x24 - LZCOUNT(uVar12 + 1);
    if (uVar15 <= uVar18) {
        uVar18 = uVar15;
    }
    s = uStack_128 + 0x4eda0;
    iVar6 = uStack_128 + 0x52da0;
    pvVar2 = s;
    if (uVar13 < 2) {
        pvVar2 = NULL;
        iVar6 = uStack_128 + 0x4ed8c;
    }
    s_00 = iVar6 + 0x1fU & 0xffffffffffffffe0;
    pvVar3 = NULL;
    if (uVar13 != 0) {
        pvVar3 = s_00;
    }
    uVar14 = arg6;
    iStack_148 = arg3;
    puStack_138 = arg1;
    puStack_110 = puVar26;
    if (arg3 != 0) {
        if (pvVar2 != NULL) {
            sym.imp.bzero(s,0x4000);
            uVar14 = arg6 & 0xffffffff;
        }
        if (pvVar3 != NULL) {
            sym.imp.bzero(s_00,4L << (uVar18 & 0x3f));
            uVar14 = arg6 & 0xffffffff;
        }
    }
    if (arg4 == 0) {
        uVar18 = 0;
code_r0x00025d2a2cf8:
        if (uVar18 <= uVar12) goto code_r0x00025d2a2d64;
    }
    else {
        uVar29 = 0;
        uVar27 = 0x40 - uVar18;
        uStack_70 = CONCAT44(uStack_70._4_4_,1);
        uStack_108 = CONCAT44(uStack_108._4_4_,1);
        *puVar26 = *arg3;
        uVar30 = 1;
        do {
            if (uVar12 < uVar30 + 9U) {
code_r0x00025d2a2cdc:
                uVar14 = sym._MshEncoderFlush(&iStack_148,arg4);
                uVar18 = uStack_130;
                if ((uVar14 >> 0x1f & 1) == 0) goto code_r0x00025d2a2cf8;
                break;
            }
            iVar5 = uVar14;
            if (4 < iVar5) {
                if (iVar5 == 5) {
code_r0x00025d2a1610:
                    uVar16 = uVar30;
                    uVar15 = uVar16 - uStack_b8;
                    uVar13 = *(arg3 + uVar30);
                    uVar18 = uVar16;
                    if (((*(arg3 + uVar15) ^ uVar13) & 0xffff) == 0) {
                        uVar13 = uVar12 - uVar16;
                        uVar14 = 2;
                        do {
                            uVar17 = uVar14 + 8;
                            if (uVar13 < uVar17) {
                                if (uVar14 < uVar13) goto code_r0x00025d2a1de8;
                                goto code_r0x00025d2a1e4c;
                            }
                            uVar21 = *(arg3 + uVar14 + uVar30);
                            uVar22 = *(arg3 + uVar14 + uVar15);
                            uVar14 = uVar17;
                        } while (uVar21 == uVar22);
                        uVar15 = 0;
                        uVar22 = uVar22 ^ uVar21;
                        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar13 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
                        goto code_r0x00025d2a172c;
                    }
                    uVar15 = uVar16 - uStack_b8._4_4_;
                    if (uVar13 == *(arg3 + uVar15)) {
                        uVar13 = uVar12 - uVar16;
                        uVar14 = 4;
                        do {
                            uVar25 = uVar14;
                            uVar17 = uVar25 + 8;
                            if (uVar13 < uVar17) {
                                if (uVar25 < uVar13) goto code_r0x00025d2a1e20;
                                goto code_r0x00025d2a1684;
                            }
                            uVar21 = *(arg3 + uVar14 + uVar30);
                            uVar22 = *(arg3 + uVar14 + uVar15);
                            uVar14 = uVar17;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar25 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a1684:
                        uVar13 = uVar25;
                        uVar15 = 0xffffffff;
                        goto code_r0x00025d2a172c;
                    }
                    uVar15 = uVar16 - uStack_b0;
                    if (uVar13 == *(arg3 + uVar15)) {
                        uVar13 = uVar12 - uVar16;
                        uVar14 = 4;
                        do {
                            uVar25 = uVar14;
                            uVar17 = uVar25 + 8;
                            if (uVar13 < uVar17) {
                                if (uVar25 < uVar13) goto code_r0x00025d2a1e98;
                                goto code_r0x00025d2a1728;
                            }
                            uVar21 = *(arg3 + uVar14 + uVar30);
                            uVar22 = *(arg3 + uVar14 + uVar15);
                            uVar14 = uVar17;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar25 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a1728:
                        uVar13 = uVar25;
                        uVar15 = 0xfffffffe;
                        goto code_r0x00025d2a172c;
                    }
                    goto code_r0x00025d2a17a8;
                }
                if (iVar5 != 9) {
                    return 0;
                }
code_r0x00025d2a2394:
                uVar16 = uVar30;
                uVar15 = uVar16 - uStack_b8;
                uVar13 = *(arg3 + uVar30);
                uVar18 = uVar16;
                if (((*(arg3 + uVar15) ^ uVar13) & 0xffff) == 0) {
                    uVar13 = uVar12 - uVar16;
                    uVar14 = 2;
                    do {
                        uVar17 = uVar14 + 8;
                        if (uVar13 < uVar17) {
                            if (uVar14 < uVar13) goto code_r0x00025d2a20c4;
                            goto code_r0x00025d2a2128;
                        }
                        uVar21 = *(arg3 + uVar14 + uVar30);
                        uVar22 = *(arg3 + uVar14 + uVar15);
                        uVar14 = uVar17;
                    } while (uVar21 == uVar22);
                    uVar15 = 0;
                    uVar22 = uVar22 ^ uVar21;
                    uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar13 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
                    goto code_r0x00025d2a24b0;
                }
                uVar15 = uVar16 - uStack_b8._4_4_;
                if (uVar13 == *(arg3 + uVar15)) {
                    uVar13 = uVar12 - uVar16;
                    uVar14 = 4;
                    do {
                        uVar25 = uVar14;
                        uVar17 = uVar25 + 8;
                        if (uVar13 < uVar17) {
                            if (uVar25 < uVar13) goto code_r0x00025d2a20fc;
                            goto code_r0x00025d2a2408;
                        }
                        uVar21 = *(arg3 + uVar14 + uVar30);
                        uVar22 = *(arg3 + uVar14 + uVar15);
                        uVar14 = uVar17;
                    } while (uVar21 == uVar22);
                    uVar22 = uVar22 ^ uVar21;
                    uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar25 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a2408:
                    uVar13 = uVar25;
                    uVar15 = 0xffffffff;
                    goto code_r0x00025d2a24b0;
                }
                uVar15 = uVar16 - uStack_b0;
                if (uVar13 == *(arg3 + uVar15)) {
                    uVar13 = uVar12 - uVar16;
                    uVar14 = 4;
                    do {
                        uVar25 = uVar14;
                        uVar17 = uVar25 + 8;
                        if (uVar13 < uVar17) {
                            if (uVar25 < uVar13) goto code_r0x00025d2a2174;
                            goto code_r0x00025d2a24ac;
                        }
                        uVar21 = *(arg3 + uVar14 + uVar30);
                        uVar22 = *(arg3 + uVar14 + uVar15);
                        uVar14 = uVar17;
                    } while (uVar21 == uVar22);
                    uVar22 = uVar22 ^ uVar21;
                    uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar25 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a24ac:
                    uVar13 = uVar25;
                    uVar15 = 0xfffffffe;
                    goto code_r0x00025d2a24b0;
                }
                goto code_r0x00025d2a2528;
            }
            if (iVar5 != 0) {
                if (iVar5 != 1) {
                    return 0;
                }
code_r0x00025d2a1210:
                uVar18 = uVar30;
                uVar13 = uVar18 - uStack_b8;
                if (*(arg3 + uVar30) == *(arg3 + uVar13)) {
                    uVar15 = uVar12 - uVar18;
                    uVar14 = 2;
                    do {
                        uVar16 = uVar14 + 8;
                        if (uVar15 < uVar16) {
                            if (uVar14 < uVar15) goto code_r0x00025d2a1174;
                            goto code_r0x00025d2a126c;
                        }
                        uVar21 = *(arg3 + uVar14 + uVar30);
                        uVar22 = *(arg3 + uVar14 + uVar13);
                        uVar14 = uVar16;
                    } while (uVar21 == uVar22);
                    uVar22 = uVar22 ^ uVar21;
                    uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar14 = (uVar16 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
                    goto code_r0x00025d2a126c;
                }
                goto code_r0x00025d2a1278;
            }
            uVar30 = iStack_7c + uStack_70;
            uVar15 = iStack_7c + uStack_70 + 9;
            iVar5 = uStack_70;
code_r0x00025d2a2c7c:
            if (uVar12 < uVar15) goto code_r0x00025d2a2cdc;
            uVar18 = uStack_e8;
            if (uStack_e8 <= uStack_f8) {
                uVar18 = uStack_f8;
            }
            iVar20 = iStack_7c;
            if (iStack_7c < 0x28 || 0x3fff < uVar18) {
                iVar20 = 0;
            }
            iVar5 = sym._MshEncoderFlush(&iStack_148,iVar20 + iVar5);
            uVar14 = arg6 & 0xffffffff;
        } while (-1 < iVar5);
    }
    if (arg2 < uVar12 + 5) {
        return 0;
    }
    if ((4 < uStack_130._4_4_) && (puStack_138 != NULL)) {
        *puStack_138 = 0;
        *(puStack_138 + 1) = uVar12;
    }
    uVar18 = uVar12 + 5;
    uStack_130 = CONCAT44(uStack_130._4_4_,uVar18);
    if ((uVar18 <= uStack_130._4_4_) && (puStack_138 != NULL)) {
        sym.imp.memcpy(puStack_138 + 5,arg3,arg4);
        uVar18 = uStack_130;
    }
code_r0x00025d2a2d64:
    if (uVar18 < arg2) {
        puStack_138[uVar18] = 0xff;
        return uVar18 + 1;
    }
    return 0;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a1de8:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a1e4c;
    }
    uVar15 = 0;
    goto code_r0x00025d2a172c;
code_r0x00025d2a1e4c:
    uVar13 = uVar14;
    uVar15 = 0;
    goto code_r0x00025d2a172c;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a1e20:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar15 + uVar14)) {
            uVar15 = 0xffffffff;
            goto code_r0x00025d2a1f48;
        }
    }
    uVar15 = 0xffffffff;
code_r0x00025d2a172c:
    if (uVar13 == 0) {
code_r0x00025d2a17a8:
        uVar14 = *(arg3 + uVar30);
        uVar22 = uVar14 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f);
        uVar21 = uVar14 * -0x6834b3e24f000000 >> (uVar27 & 0x3f);
        uVar23 = uVar14 * 0x3779b100 >> 0x14;
        uVar15 = *(pvVar3 + uVar22 * 4);
        uVar25 = *(pvVar3 + uVar21 * 4);
        uVar17 = *(pvVar2 + uVar23 * 4);
        uVar28 = uVar29;
        uVar13 = uVar28 + 1;
        uVar29 = uVar13;
        if (uVar13 < uVar16) {
            iVar5 = ~uVar28 + uVar16;
            do {
                uVar19 = uVar29;
                *(s + (*(arg3 + uVar29) * 0x3779b100 >> 0x14) * 4) = uVar19;
                iVar6 = *(arg3 + uVar29);
                *(s_00 + (iVar6 * -0x6834b3e24f000000 >> (uVar27 & 0x3f)) * 4) = uVar19;
                *(s_00 + (iVar6 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4) = uVar19;
                uVar29 = uVar29 + 1;
                iVar5 = iVar5 + -1;
            } while (iVar5 != 0);
            uVar29 = uVar30;
        }
        uVar7 = *(arg3 + uVar15);
        uVar10 = *(arg3 + uVar25);
        uVar24 = *(arg3 + uVar17);
        *(pvVar2 + uVar23 * 4) = uVar16;
        *(pvVar3 + uVar21 * 4) = uVar16;
        *(pvVar3 + uVar22 * 4) = uVar16;
        if (((uVar7 ^ uVar14) & 0xffffffffffffff) == 0) {
            uVar25 = uVar16 - uVar15;
            uVar13 = uVar12 - uVar16;
            uVar14 = 7;
            do {
                uVar17 = uVar14 + 8;
                if (uVar13 < uVar17) {
                    if (uVar14 < uVar13) goto code_r0x00025d2a1e60;
                    goto code_r0x00025d2a1b68;
                }
                uVar21 = *(arg3 + uVar14 + uVar30);
                uVar22 = *(arg3 + uVar14 + uVar15);
                uVar14 = uVar17;
            } while (uVar21 == uVar22);
            uVar22 = uVar22 ^ uVar21;
            uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
            uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
            uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
            uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
            uVar14 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a1b68:
            uVar17 = uVar14;
            if (uVar17 != 0) {
                if (((uVar16 < uVar25 + 8) || (uVar13 = uVar16 - uStack_70, uVar13 < 1)) ||
                   (puVar1 = arg3 + (uVar16 - 8), uVar14 = *(puVar1 - uVar25) ^ *puVar1, uVar14 >> 0x38 != 0)) {
                    if (0x27 < uVar17) {
                        uVar15 = uVar25;
                        uVar13 = uVar17;
                        goto code_r0x00025d2a1738;
                    }
                    iVar5 = 0;
                    if (uVar25 != 0) {
                        iVar5 = 0x24 - LZCOUNT(uVar25 + 7);
                    }
                    uVar18 = uVar16 + 1;
                    uVar14 = uVar18;
                    if (*(arg3 + uVar18) == *(arg3 + (uVar18 - uStack_b8))) {
                        uVar23 = uVar12 - uVar18;
                        uVar13 = uVar16 + 3;
                        uVar15 = uVar13 - uStack_b8;
                        uVar30 = 2;
                        do {
                            uVar28 = uVar30 + 8;
                            if (uVar23 < uVar28) {
                                if (uVar30 < uVar23) goto code_r0x00025d2a1f58;
                                goto code_r0x00025d2a1c40;
                            }
                            uVar21 = *(arg3 + uVar30 + uVar14);
                            uVar22 = *(arg3 + uVar30 + (uVar18 - uStack_b8));
                            uVar15 = uVar15 + 8;
                            uVar13 = uVar13 + 8;
                            uVar30 = uVar28;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar30 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar30 = (uVar30 & 0xcccccccccccccccc) >> 2 | (uVar30 & 0x3333333333333333) << 2;
                        uVar30 = (uVar30 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar30 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar30 = (uVar30 & 0xff00ff00ff00ff00) >> 8 | (uVar30 & 0xff00ff00ff00ff) << 8;
                        uVar30 = (uVar30 & 0xffff0000ffff0000) >> 0x10 | (uVar30 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar28 + (LZCOUNT(uVar30 >> 0x20 | uVar30 << 0x20) >> 3)) - 8;
code_r0x00025d2a1c40:
                        uVar13 = uVar30;
                        if ((uVar13 == 0) || (iVar5 <= (uVar17 - uVar13) * 4 + 4)) goto code_r0x00025d2a1c58;
code_r0x00025d2a1cfc:
                        uVar15 = 0;
                        goto code_r0x00025d2a1738;
                    }
code_r0x00025d2a1c58:
                    uVar13 = *(s_00 + (*(arg3 + uVar14) * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4);
                    if (((*(arg3 + uVar13) ^ *(arg3 + uVar14)) & 0xffffffffffffff) == 0) {
                        uVar15 = uVar18 - uVar13;
                        uVar28 = uVar12 - uVar18;
                        uVar30 = 7;
                        uVar23 = uVar16;
                        do {
                            uVar23 = uVar23 + 8;
                            uVar4 = uVar30 + 8;
                            if (uVar28 < uVar4) {
                                if (uVar30 < uVar28) goto code_r0x00025d2a1f90;
                                goto code_r0x00025d2a1da4;
                            }
                            uVar21 = *(arg3 + uVar30 + uVar14);
                            uVar22 = *(arg3 + uVar30 + uVar13);
                            uVar30 = uVar4;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar4 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a1da4:
                        uVar13 = uVar30;
                        if (uVar13 != 0) {
                            iVar20 = 0;
                            if (uVar15 != 0) {
                                iVar20 = 0x24 - LZCOUNT(uVar15 + 7);
                            }
                            if (iVar20 + (uVar17 - uVar13) * 4 + 4 < iVar5) goto code_r0x00025d2a1738;
                        }
                    }
                    uVar18 = uVar16 + 2;
                    if (((*(arg3 + (uVar18 - uStack_b8)) ^ *(arg3 + uVar18)) & 0xffffff) == 0) {
                        uVar23 = uVar12 - uVar18;
                        uVar13 = uVar16 + 5;
                        uVar15 = uVar13 - uStack_b8;
                        uVar14 = 3;
                        do {
                            uVar28 = uVar14 + 8;
                            if (uVar23 < uVar28) {
                                if (uVar14 < uVar23) goto code_r0x00025d2a1fcc;
                                goto code_r0x00025d2a1ce4;
                            }
                            uVar22 = *(arg3 + uVar14 + uVar18);
                            uVar30 = *(arg3 + uVar14 + (uVar18 - uStack_b8));
                            uVar15 = uVar15 + 8;
                            uVar13 = uVar13 + 8;
                            uVar14 = uVar28;
                        } while (uVar22 == uVar30);
                        uVar30 = uVar30 ^ uVar22;
                        uVar14 = (uVar30 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar30 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar14 = (uVar28 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a1ce4:
                        uVar13 = uVar14;
                        if (uVar13 != 0) {
                            if ((uVar17 - uVar13) * 4 + 8 < iVar5) goto code_r0x00025d2a1cfc;
                        }
                    }
                }
                else {
                    uVar18 = LZCOUNT(uVar14 | 1) >> 3;
                    if (uVar13 <= uVar18) {
                        uVar18 = uVar13;
                    }
                    uVar17 = uVar18 + uVar17;
                    uVar16 = uVar16 - uVar18;
                }
                uVar18 = uVar16;
                uVar13 = uVar17;
                uVar15 = uVar25;
                if (uVar13 != 0) goto code_r0x00025d2a1738;
            }
        }
        else if (((uVar10 ^ uVar14) & 0xffffffffff) == 0) {
            uVar13 = uVar12 - uVar16;
            uVar14 = 5;
            do {
                uVar15 = uVar14 + 8;
                if (uVar13 < uVar15) {
                    if (uVar14 < uVar13) goto code_r0x00025d2a1ed4;
                    goto code_r0x00025d2a1b44;
                }
                uVar21 = *(arg3 + uVar14 + uVar30);
                uVar22 = *(arg3 + uVar14 + uVar25);
                uVar14 = uVar15;
            } while (uVar21 == uVar22);
            uVar22 = uVar22 ^ uVar21;
            uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
            uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
            uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
            uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
            uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a1b44:
            uVar13 = uVar14;
            if (5 < uVar13) {
                uVar13 = 6;
            }
            uVar13 = *(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_ + uVar13 * 4);
code_r0x00025d2a1b60:
            uVar25 = uVar16 - uVar25;
            if (uVar25 < uVar13) goto code_r0x00025d2a1b68;
        }
        else if (((uVar24 ^ uVar14) & 0xffffff) == 0) {
            uVar13 = uVar12 - uVar16;
            uVar14 = 3;
            do {
                uVar15 = uVar14 + 8;
                if (uVar13 < uVar15) {
                    if (uVar14 < uVar13) goto code_r0x00025d2a1f14;
                    goto code_r0x00025d2a18a4;
                }
                uVar21 = *(arg3 + uVar14 + uVar30);
                uVar22 = *(arg3 + uVar14 + uVar17);
                uVar14 = uVar15;
            } while (uVar21 == uVar22);
            uVar22 = uVar22 ^ uVar21;
            uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
            uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
            uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
            uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
            uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a18a4:
            uVar13 = uVar14;
            if (5 < uVar13) {
                uVar13 = 6;
            }
            uVar13 = *(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_ + uVar13 * 4);
            uVar25 = uVar17;
            goto code_r0x00025d2a1b60;
        }
        uVar18 = uVar18 + (uVar18 - uStack_70 >> 8);
        uVar29 = uVar18;
        uVar13 = uVar18 + 1;
        uVar18 = uStack_78._4_4_;
        iVar5 = uStack_70;
    }
    else {
code_r0x00025d2a1738:
        uVar16 = 4;
        if (uVar15 < 1) {
            uVar16 = -uVar15;
        }
        uStack_a8 = uVar15;
        uVar19 = *(auStack_c8 + (uVar16 + 4) * 4);
        iVar6 = uVar16 * 4;
        uVar24 = *(auStack_c8 + iVar6);
        *(auStack_c0 + iVar6 + 4) = *(auStack_c0 + iVar6);
        *(auStack_c8 + iVar6 + 4) = uVar24;
        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar19);
        uVar14 = uStack_70 & 0xffffffff;
        uVar17 = uVar18 - uStack_70;
        iVar5 = uStack_70;
        if (uVar17 != 0) {
            if (uVar17 == 1) {
                iVar5 = uStack_70 + 1;
                uStack_70 = CONCAT44(uStack_70._4_4_,iVar5);
                uVar30 = uStack_108 & 0xffffffff;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                puStack_110[uVar30] = *(iStack_148 + uVar14);
                iStack_7c = iStack_7c + -1;
            }
            else {
                puVar11 = iStack_148 + uVar14;
                if (uStack_140 < uVar18 + 0xf) {
                    sym.imp.memcpy(puStack_110 + (uStack_108 & 0xffffffff),puVar11,uVar17);
                }
                else {
                    puVar8 = puStack_110 + (uStack_108 & 0xffffffff);
                    do {
                        puVar9 = puVar11 + 2;
                        uVar24 = *puVar11;
                        puVar8[1] = puVar11[1];
                        *puVar8 = uVar24;
                        puVar8 = puVar8 + 2;
                        puVar11 = puVar9;
                    } while (puVar9 < iStack_148 + uVar18);
                }
                iVar5 = uStack_70 + uVar17;
                iStack_7c = iStack_7c - uVar17;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar17);
            }
        }
        iVar5 = iVar5 + uVar13;
        uStack_70 = CONCAT44(uStack_70._4_4_,iVar5);
        if (uVar15 < 1) {
            uVar15 = 7;
        }
        else {
            uVar15 = uVar15 + 7;
            uVar25 = 0x1c - LZCOUNT(uVar15);
            *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar15 & 7 | uVar25 * '\b';
            uVar14 = uStack_d8 & 0xffffffff;
            uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
            *(iStack_d0 + uVar14 * 4) = (uVar15 >> 3 & (-1 << (uVar25 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar25 & 0x1f));
            iStack_7c = iStack_7c + -5;
            uVar15 = 0x1f;
        }
        uVar25 = uVar17 - 3;
        if (2 < uVar17) {
            uVar17 = uVar25;
            if (0xfe < uVar25) {
                uVar17 = 0xff;
            }
            uVar23 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar17;
            iVar20 = iStack_7c + -1;
            if (0xfe < uVar25) {
                *(iStack_100 + uVar23) = uVar25;
                uVar23 = uStack_f8 + 5;
                iVar20 = iStack_7c + -5;
            }
            iStack_7c = iVar20;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar23);
            uVar17 = 3;
        }
        uVar25 = uVar13 - 2;
        uVar23 = uVar25 - uVar15;
        if (uVar15 <= uVar25) {
            uVar25 = uVar23;
            if (0xfe < uVar23) {
                uVar25 = 0xff;
            }
            uVar28 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar25;
            iVar20 = iStack_7c + -1;
            if (0xfe < uVar23) {
                *(iStack_100 + uVar28) = uVar23;
                uVar28 = uStack_f8 + 5;
                iVar20 = iStack_7c + -5;
            }
            iStack_7c = iVar20;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar28);
            uVar25 = uVar15;
        }
        uVar14 = uStack_e8 & 0xffffffff;
        uVar15 = uStack_e8 + 1;
        uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar15);
        *(iStack_f0 + uVar14) = uVar17 * '@' + (uVar16 << 3) + uVar25;
        if (uVar15 <= uStack_f8) {
            uVar15 = uStack_f8;
        }
        iVar20 = iStack_7c + -1;
        if (0x3fff < uVar15) {
            iVar20 = 0;
        }
        iStack_7c = iStack_7c + -1;
        uStack_78 = CONCAT44(iVar20 + iVar5,uStack_78);
        uVar13 = uVar13 + uVar18;
        uVar18 = iVar20 + iVar5;
    }
    uVar30 = uVar13;
    uVar15 = uVar13 + 9;
    if (uVar18 <= uVar13 || uVar12 < uVar15) goto code_r0x00025d2a2c7c;
    goto code_r0x00025d2a1610;
code_r0x00025d2a1e98:
    if (*(arg3 + uVar16 + uVar14) == *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a1eb0;
    uVar15 = 0xfffffffe;
code_r0x00025d2a1f48:
    uVar13 = uVar14;
    goto code_r0x00025d2a172c;
code_r0x00025d2a1eb0:
    uVar14 = uVar14 + 1;
    if (uVar13 == uVar14) goto code_r0x00025d2a1ebc;
    goto code_r0x00025d2a1e98;
code_r0x00025d2a1ebc:
    uVar15 = 0xfffffffe;
    goto code_r0x00025d2a172c;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a1e60:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a1b68;
    }
    uVar14 = uVar13;
    goto code_r0x00025d2a1b68;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a1ed4:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar25 + uVar14)) goto code_r0x00025d2a1b44;
    }
    uVar14 = uVar13;
    goto code_r0x00025d2a1b44;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a1f14:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar17 + uVar14)) goto code_r0x00025d2a18a4;
    }
    uVar14 = uVar13;
    goto code_r0x00025d2a18a4;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar15 = uVar15 + 1;
        uVar13 = uVar13 + 1;
        if (uVar23 == uVar30) break;
code_r0x00025d2a1f58:
        if (*(arg3 + uVar13) != *(arg3 + uVar15)) goto code_r0x00025d2a1c40;
    }
    uVar30 = uVar23;
    goto code_r0x00025d2a1c40;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar23 = uVar23 + 1;
        if (uVar28 == uVar30) break;
code_r0x00025d2a1f90:
        if (*(arg3 + uVar23) != *(arg3 + uVar13 + uVar30)) goto code_r0x00025d2a1da4;
    }
    uVar30 = uVar28;
    goto code_r0x00025d2a1da4;
    while( true ) {
        uVar14 = uVar14 + 1;
        uVar15 = uVar15 + 1;
        uVar13 = uVar13 + 1;
        if (uVar23 == uVar14) break;
code_r0x00025d2a1fcc:
        if (*(arg3 + uVar13) != *(arg3 + uVar15)) goto code_r0x00025d2a1ce4;
    }
    uVar14 = uVar23;
    goto code_r0x00025d2a1ce4;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a20c4:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a2128;
    }
    uVar15 = 0;
    goto code_r0x00025d2a24b0;
code_r0x00025d2a2128:
    uVar13 = uVar14;
    uVar15 = 0;
    goto code_r0x00025d2a24b0;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a20fc:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar15 + uVar14)) {
            uVar15 = 0xffffffff;
            goto code_r0x00025d2a2224;
        }
    }
    uVar15 = 0xffffffff;
code_r0x00025d2a24b0:
    if (uVar13 != 0) {
        goto code_r0x00025d2a24b8;
    }
code_r0x00025d2a2528:
    uVar14 = *(arg3 + uVar30);
    uVar22 = uVar14 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f);
    uVar21 = uVar14 * -0x6834b3e24f000000 >> (uVar27 & 0x3f);
    uVar23 = uVar14 * 0x3779b100 >> 0x14;
    uVar15 = *(pvVar3 + uVar22 * 4);
    uVar25 = *(pvVar3 + uVar21 * 4);
    uVar17 = *(pvVar2 + uVar23 * 4);
    uVar28 = uVar29;
    uVar13 = uVar28 + 1;
    uVar29 = uVar13;
    if (uVar13 < uVar16) {
        iVar5 = ~uVar28 + uVar16;
        do {
            uVar19 = uVar29;
            *(s + (*(arg3 + uVar29) * 0x3779b100 >> 0x14) * 4) = uVar19;
            iVar6 = *(arg3 + uVar29);
            *(s_00 + (iVar6 * -0x6834b3e24f000000 >> (uVar27 & 0x3f)) * 4) = uVar19;
            *(s_00 + (iVar6 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4) = uVar19;
            uVar29 = uVar29 + 1;
            iVar5 = iVar5 + -1;
        } while (iVar5 != 0);
        uVar29 = uVar30;
    }
    uVar10 = *(arg3 + uVar15);
    uVar7 = *(arg3 + uVar25);
    uVar24 = *(arg3 + uVar17);
    *(pvVar2 + uVar23 * 4) = uVar16;
    *(pvVar3 + uVar21 * 4) = uVar16;
    *(pvVar3 + uVar22 * 4) = uVar16;
    if (((uVar10 ^ uVar14) & 0xffffffffffffff) == 0) {
        uVar25 = uVar16 - uVar15;
        uVar13 = uVar12 - uVar16;
        uVar14 = 7;
        do {
            uVar17 = uVar14 + 8;
            if (uVar13 < uVar17) {
                if (uVar14 < uVar13) goto code_r0x00025d2a213c;
                goto code_r0x00025d2a28e8;
            }
            uVar21 = *(arg3 + uVar14 + uVar30);
            uVar22 = *(arg3 + uVar14 + uVar15);
            uVar14 = uVar17;
        } while (uVar21 == uVar22);
        uVar22 = uVar22 ^ uVar21;
        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a28e8:
        uVar17 = uVar14;
        if (uVar17 != 0) {
            if (((uVar16 < uVar25 + 8) || (uVar13 = uVar16 - uStack_70, uVar13 < 1)) ||
               (puVar1 = arg3 + (uVar16 - 8), uVar14 = *(puVar1 - uVar25) ^ *puVar1, uVar14 >> 0x38 != 0)) {
                if (uVar17 < 0x28) {
                    iVar5 = 0;
                    if (uVar25 != 0) {
                        iVar5 = 0x24 - LZCOUNT(uVar25 + 7);
                    }
                    uVar18 = uVar16 + 1;
                    uVar14 = uVar18;
                    if (*(arg3 + uVar18) == *(arg3 + (uVar18 - uStack_b8))) {
                        uVar23 = uVar12 - uVar18;
                        uVar13 = uVar16 + 3;
                        uVar15 = uVar13 - uStack_b8;
                        uVar30 = 2;
                        do {
                            uVar28 = uVar30 + 8;
                            if (uVar23 < uVar28) {
                                if (uVar30 < uVar23) goto code_r0x00025d2a2234;
                                goto code_r0x00025d2a29c4;
                            }
                            uVar21 = *(arg3 + uVar30 + uVar14);
                            uVar22 = *(arg3 + uVar30 + (uVar18 - uStack_b8));
                            uVar15 = uVar15 + 8;
                            uVar13 = uVar13 + 8;
                            uVar30 = uVar28;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar30 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar30 = (uVar30 & 0xcccccccccccccccc) >> 2 | (uVar30 & 0x3333333333333333) << 2;
                        uVar30 = (uVar30 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar30 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar30 = (uVar30 & 0xff00ff00ff00ff00) >> 8 | (uVar30 & 0xff00ff00ff00ff) << 8;
                        uVar30 = (uVar30 & 0xffff0000ffff0000) >> 0x10 | (uVar30 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar28 + (LZCOUNT(uVar30 >> 0x20 | uVar30 << 0x20) >> 3)) - 8;
code_r0x00025d2a29c4:
                        uVar13 = uVar30;
                        if ((uVar13 != 0) && ((uVar17 - uVar13) * 4 + 4 < iVar5)) {
                            uVar15 = 0;
                            goto code_r0x00025d2a24b8;
                        }
                    }
                    uVar30 = *(arg3 + uVar14);
                    uVar22 = uVar30 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f);
                    uVar21 = uVar30 * -0x6834b3e24f000000 >> (uVar27 & 0x3f);
                    uVar4 = uVar30 * 0x3779b100 >> 0x14;
                    uVar23 = *(pvVar3 + uVar22 * 4);
                    uVar28 = *(pvVar3 + uVar21 * 4);
                    uVar15 = *(pvVar2 + uVar4 * 4);
                    iVar20 = uVar29;
                    uVar13 = iVar20 + 1;
                    uVar29 = uVar13;
                    if (uVar13 < uVar18) {
                        iVar20 = uVar16 - iVar20;
                        do {
                            uVar19 = uVar29;
                            *(s + (*(arg3 + uVar29) * 0x3779b100 >> 0x14) * 4) = uVar19;
                            iVar6 = *(arg3 + uVar29);
                            *(s_00 + (iVar6 * -0x6834b3e24f000000 >> (uVar27 & 0x3f)) * 4) = uVar19;
                            *(s_00 + (iVar6 * -0x66a26834b3e24f00 >> (uVar27 & 0x3f)) * 4) = uVar19;
                            uVar29 = uVar29 + 1;
                            iVar20 = iVar20 + -1;
                        } while (iVar20 != 0);
                        uVar29 = uVar14;
                    }
                    uVar10 = *(arg3 + uVar23);
                    uVar7 = *(arg3 + uVar28);
                    uVar24 = *(arg3 + uVar15);
                    *(pvVar2 + uVar4 * 4) = uVar18;
                    *(pvVar3 + uVar21 * 4) = uVar18;
                    *(pvVar3 + uVar22 * 4) = uVar18;
                    if (((uVar10 ^ uVar30) & 0xffffffffffffff) == 0) {
                        uVar15 = uVar18 - uVar23;
                        uVar28 = uVar12 - uVar18;
                        uVar30 = 7;
                        uVar13 = uVar16;
                        do {
                            uVar13 = uVar13 + 8;
                            uVar4 = uVar30 + 8;
                            if (uVar28 < uVar4) {
                                if (uVar30 < uVar28) goto code_r0x00025d2a226c;
                                goto code_r0x00025d2a2bec;
                            }
                            uVar21 = *(arg3 + uVar30 + uVar14);
                            uVar22 = *(arg3 + uVar30 + uVar23);
                            uVar30 = uVar4;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar4 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a2bec:
                        uVar13 = uVar30;
                        if (uVar13 != 0) {
                            iVar20 = 0;
                            if (uVar15 != 0) {
                                iVar20 = 0x24 - LZCOUNT(uVar15 + 7);
                            }
                            if (iVar20 + (uVar17 - uVar13) * 4 + 4 < iVar5) goto code_r0x00025d2a24b8;
                        }
                    }
                    else if (((uVar7 ^ uVar30) & 0xffffffffff) == 0) {
                        uVar15 = uVar12 - uVar18;
                        uVar13 = uVar16 + 6;
                        uVar30 = 5;
                        do {
                            uVar23 = uVar30 + 8;
                            if (uVar15 < uVar23) {
                                if (uVar30 < uVar15) goto code_r0x00025d2a22e0;
                                goto code_r0x00025d2a2bc8;
                            }
                            uVar21 = *(arg3 + uVar30 + uVar14);
                            uVar22 = *(arg3 + uVar30 + uVar28);
                            uVar13 = uVar13 + 8;
                            uVar30 = uVar23;
                        } while (uVar21 == uVar22);
                        uVar22 = uVar22 ^ uVar21;
                        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar23 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a2bc8:
                        uVar13 = uVar30;
                        if (5 < uVar13) {
                            uVar13 = 6;
                        }
                        uVar15 = uVar18 - uVar28;
                        if (uVar15 < *(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_ + uVar13 * 4))
                        goto code_r0x00025d2a2bec;
                    }
                    else if (((uVar24 ^ uVar30) & 0xffffff) == 0) {
                        uVar23 = uVar12 - uVar18;
                        uVar13 = uVar16 + 4;
                        uVar30 = 3;
                        do {
                            uVar28 = uVar30 + 8;
                            if (uVar23 < uVar28) {
                                if (uVar30 < uVar23) goto code_r0x00025d2a231c;
                                goto code_r0x00025d2a2ae8;
                            }
                            uVar22 = *(arg3 + uVar30 + uVar18);
                            uVar14 = *(arg3 + uVar30 + uVar15);
                            uVar13 = uVar13 + 8;
                            uVar30 = uVar28;
                        } while (uVar22 == uVar14);
                        uVar14 = uVar14 ^ uVar22;
                        uVar14 = (uVar14 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar14 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar30 = (uVar28 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a2ae8:
                        uVar13 = uVar30;
                        if (5 < uVar13) {
                            uVar13 = 6;
                        }
                        uVar15 = uVar18 - uVar15;
                        if (uVar15 < *(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_ + uVar13 * 4))
                        goto code_r0x00025d2a2bec;
                    }
                    uVar18 = uVar16 + 2;
                    if (((*(arg3 + (uVar18 - uStack_b8)) ^ *(arg3 + uVar18)) & 0xffffff) == 0) {
                        uVar23 = uVar12 - uVar18;
                        uVar13 = uVar16 + 5;
                        uVar15 = uVar13 - uStack_b8;
                        uVar14 = 3;
                        do {
                            uVar28 = uVar14 + 8;
                            if (uVar23 < uVar28) {
                                if (uVar14 < uVar23) goto code_r0x00025d2a22a8;
                                goto code_r0x00025d2a2098;
                            }
                            uVar22 = *(arg3 + uVar14 + uVar18);
                            uVar30 = *(arg3 + uVar14 + (uVar18 - uStack_b8));
                            uVar15 = uVar15 + 8;
                            uVar13 = uVar13 + 8;
                            uVar14 = uVar28;
                        } while (uVar22 == uVar30);
                        uVar30 = uVar30 ^ uVar22;
                        uVar14 = (uVar30 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar30 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar14 = (uVar28 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a2098:
                        uVar13 = uVar14;
                        if ((uVar13 != 0) && ((uVar17 - uVar13) * 4 + 8 < iVar5)) {
                            uVar15 = 0;
                            goto code_r0x00025d2a24b8;
                        }
                    }
                    uVar13 = uVar17;
                    uVar18 = uVar16;
                    goto code_r0x00025d2a2c48;
                }
                uVar15 = uVar25;
                uVar13 = uVar17;
            }
            else {
                uVar18 = LZCOUNT(uVar14 | 1) >> 3;
                if (uVar13 <= uVar18) {
                    uVar18 = uVar13;
                }
                uVar13 = uVar18 + uVar17;
                uVar18 = uVar16 - uVar18;
code_r0x00025d2a2c48:
                uVar15 = uVar25;
                if (uVar13 == 0) goto code_r0x00025d2a2c58;
            }
code_r0x00025d2a24b8:
            uVar16 = 4;
            if (uVar15 < 1) {
                uVar16 = -uVar15;
            }
            uStack_a8 = uVar15;
            uVar19 = *(auStack_c8 + (uVar16 + 4) * 4);
            iVar6 = uVar16 * 4;
            uVar24 = *(auStack_c8 + iVar6);
            *(auStack_c0 + iVar6 + 4) = *(auStack_c0 + iVar6);
            *(auStack_c8 + iVar6 + 4) = uVar24;
            uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar19);
            uVar14 = uStack_70 & 0xffffffff;
            uVar17 = uVar18 - uStack_70;
            iVar5 = uStack_70;
            if (uVar17 != 0) {
                if (uVar17 == 1) {
                    iVar5 = uStack_70 + 1;
                    uStack_70 = CONCAT44(uStack_70._4_4_,iVar5);
                    uVar30 = uStack_108 & 0xffffffff;
                    uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                    puStack_110[uVar30] = *(iStack_148 + uVar14);
                    iStack_7c = iStack_7c + -1;
                }
                else {
                    puVar11 = iStack_148 + uVar14;
                    if (uStack_140 < uVar18 + 0xf) {
                        sym.imp.memcpy(puStack_110 + (uStack_108 & 0xffffffff),puVar11,uVar17);
                    }
                    else {
                        puVar8 = puStack_110 + (uStack_108 & 0xffffffff);
                        do {
                            puVar9 = puVar11 + 2;
                            uVar24 = *puVar11;
                            puVar8[1] = puVar11[1];
                            *puVar8 = uVar24;
                            puVar8 = puVar8 + 2;
                            puVar11 = puVar9;
                        } while (puVar9 < iStack_148 + uVar18);
                    }
                    iVar5 = uStack_70 + uVar17;
                    iStack_7c = iStack_7c - uVar17;
                    uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar17);
                }
            }
            iVar5 = iVar5 + uVar13;
            uStack_70 = CONCAT44(uStack_70._4_4_,iVar5);
            if (uVar15 < 1) {
                uVar15 = 7;
            }
            else {
                uVar15 = uVar15 + 7;
                uVar25 = 0x1c - LZCOUNT(uVar15);
                *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar15 & 7 | uVar25 * '\b';
                uVar14 = uStack_d8 & 0xffffffff;
                uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
                *(iStack_d0 + uVar14 * 4) =
                     (uVar15 >> 3 & (-1 << (uVar25 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar25 & 0x1f));
                iStack_7c = iStack_7c + -5;
                uVar15 = 0x1f;
            }
            uVar25 = uVar17 - 3;
            if (2 < uVar17) {
                uVar17 = uVar25;
                if (0xfe < uVar25) {
                    uVar17 = 0xff;
                }
                uVar23 = uStack_f8 + 1;
                *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar17;
                iVar20 = iStack_7c + -1;
                if (0xfe < uVar25) {
                    *(iStack_100 + uVar23) = uVar25;
                    uVar23 = uStack_f8 + 5;
                    iVar20 = iStack_7c + -5;
                }
                iStack_7c = iVar20;
                uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar23);
                uVar17 = 3;
            }
            uVar25 = uVar13 - 2;
            uVar23 = uVar25 - uVar15;
            if (uVar15 <= uVar25) {
                uVar25 = uVar23;
                if (0xfe < uVar23) {
                    uVar25 = 0xff;
                }
                uVar28 = uStack_f8 + 1;
                *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar25;
                iVar20 = iStack_7c + -1;
                if (0xfe < uVar23) {
                    *(iStack_100 + uVar28) = uVar23;
                    uVar28 = uStack_f8 + 5;
                    iVar20 = iStack_7c + -5;
                }
                iStack_7c = iVar20;
                uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar28);
                uVar25 = uVar15;
            }
            uVar14 = uStack_e8 & 0xffffffff;
            uVar15 = uStack_e8 + 1;
            uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar15);
            *(iStack_f0 + uVar14) = uVar17 * '@' + (uVar16 << 3) + uVar25;
            if (uVar15 <= uStack_f8) {
                uVar15 = uStack_f8;
            }
            iVar20 = iStack_7c + -1;
            if (0x3fff < uVar15) {
                iVar20 = 0;
            }
            iStack_7c = iStack_7c + -1;
            uStack_78 = CONCAT44(iVar20 + iVar5,uStack_78);
            uVar13 = uVar13 + uVar18;
            uVar18 = iVar20 + iVar5;
            goto code_r0x00025d2a2c6c;
        }
    }
    else if (((uVar7 ^ uVar14) & 0xffffffffff) == 0) {
        uVar13 = uVar12 - uVar16;
        uVar14 = 5;
        do {
            uVar15 = uVar14 + 8;
            if (uVar13 < uVar15) {
                if (uVar14 < uVar13) goto code_r0x00025d2a21b0;
                goto code_r0x00025d2a28c4;
            }
            uVar21 = *(arg3 + uVar14 + uVar30);
            uVar22 = *(arg3 + uVar14 + uVar25);
            uVar14 = uVar15;
        } while (uVar21 == uVar22);
        uVar22 = uVar22 ^ uVar21;
        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a28c4:
        uVar13 = uVar14;
        if (5 < uVar13) {
            uVar13 = 6;
        }
        uVar13 = *(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_ + uVar13 * 4);
code_r0x00025d2a28e0:
        uVar25 = uVar16 - uVar25;
        if (uVar25 < uVar13) goto code_r0x00025d2a28e8;
    }
    else if (((uVar24 ^ uVar14) & 0xffffff) == 0) {
        uVar13 = uVar12 - uVar16;
        uVar14 = 3;
        do {
            uVar15 = uVar14 + 8;
            if (uVar13 < uVar15) {
                if (uVar14 < uVar13) goto code_r0x00025d2a21f0;
                goto code_r0x00025d2a2624;
            }
            uVar21 = *(arg3 + uVar14 + uVar30);
            uVar22 = *(arg3 + uVar14 + uVar17);
            uVar14 = uVar15;
        } while (uVar21 == uVar22);
        uVar22 = uVar22 ^ uVar21;
        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00025d2a2624:
        uVar13 = uVar14;
        if (5 < uVar13) {
            uVar13 = 6;
        }
        uVar13 = *(sym.MshFilterMatch_unsigned_int__unsigned_int___clone_maxDistance_ + uVar13 * 4);
        uVar25 = uVar17;
        goto code_r0x00025d2a28e0;
    }
code_r0x00025d2a2c58:
    uVar18 = uVar18 + (uVar18 - uStack_70 >> 8);
    uVar29 = uVar18;
    uVar13 = uVar18 + 1;
    uVar18 = uStack_78._4_4_;
    iVar5 = uStack_70;
code_r0x00025d2a2c6c:
    uVar30 = uVar13;
    uVar15 = uVar13 + 9;
    if (uVar18 <= uVar13 || uVar12 < uVar15) goto code_r0x00025d2a2c7c;
    goto code_r0x00025d2a2394;
code_r0x00025d2a2174:
    if (*(arg3 + uVar16 + uVar14) == *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a218c;
    uVar15 = 0xfffffffe;
code_r0x00025d2a2224:
    uVar13 = uVar14;
    goto code_r0x00025d2a24b0;
code_r0x00025d2a218c:
    uVar14 = uVar14 + 1;
    if (uVar13 == uVar14) goto code_r0x00025d2a2198;
    goto code_r0x00025d2a2174;
code_r0x00025d2a2198:
    uVar15 = 0xfffffffe;
    goto code_r0x00025d2a24b0;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a213c:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a28e8;
    }
    uVar14 = uVar13;
    goto code_r0x00025d2a28e8;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a21b0:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar25 + uVar14)) goto code_r0x00025d2a28c4;
    }
    uVar14 = uVar13;
    goto code_r0x00025d2a28c4;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00025d2a21f0:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar17 + uVar14)) goto code_r0x00025d2a2624;
    }
    uVar14 = uVar13;
    goto code_r0x00025d2a2624;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar15 = uVar15 + 1;
        uVar13 = uVar13 + 1;
        if (uVar23 == uVar30) break;
code_r0x00025d2a2234:
        if (*(arg3 + uVar13) != *(arg3 + uVar15)) goto code_r0x00025d2a29c4;
    }
    uVar30 = uVar23;
    goto code_r0x00025d2a29c4;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar13 = uVar13 + 1;
        if (uVar28 == uVar30) break;
code_r0x00025d2a226c:
        if (*(arg3 + uVar13) != *(arg3 + uVar23 + uVar30)) goto code_r0x00025d2a2bec;
    }
    uVar30 = uVar28;
    goto code_r0x00025d2a2bec;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar13 = uVar13 + 1;
        if (uVar15 == uVar30) break;
code_r0x00025d2a22e0:
        if (*(arg3 + uVar13) != *(arg3 + uVar28 + uVar30)) goto code_r0x00025d2a2bc8;
    }
    uVar30 = uVar15;
    goto code_r0x00025d2a2bc8;
    while( true ) {
        uVar30 = uVar30 + 1;
        uVar13 = uVar13 + 1;
        if (uVar23 == uVar30) break;
code_r0x00025d2a231c:
        if (*(arg3 + uVar13) != *(arg3 + uVar15 + uVar30)) goto code_r0x00025d2a2ae8;
    }
    uVar30 = uVar23;
    goto code_r0x00025d2a2ae8;
    while( true ) {
        uVar14 = uVar14 + 1;
        uVar15 = uVar15 + 1;
        uVar13 = uVar13 + 1;
        if (uVar23 == uVar14) break;
code_r0x00025d2a22a8:
        if (*(arg3 + uVar13) != *(arg3 + uVar15)) goto code_r0x00025d2a2098;
    }
    uVar14 = uVar23;
    goto code_r0x00025d2a2098;
    while (uVar14 = uVar14 + 1, uVar15 != uVar14) {
code_r0x00025d2a1174:
        if (*(arg3 + uVar18 + uVar14) != *(arg3 + uVar13 + uVar14)) goto code_r0x00025d2a126c;
    }
    uVar14 = uVar15;
code_r0x00025d2a126c:
    iVar5 = uVar14;
    if (iVar5 != 0) {
        uVar13 = 0;
        goto code_r0x00025d2a137c;
    }
code_r0x00025d2a1278:
    uVar14 = *(arg3 + uVar30);
    uVar22 = uVar14 * 0x5d97cb4c1db10000 >> (uVar27 & 0x3f);
    uVar15 = *(pvVar3 + uVar22 * 4);
    uVar16 = uVar29;
    uVar13 = uVar16 + 1;
    uVar29 = uVar13;
    if (uVar13 < uVar18) {
        iVar5 = ~uVar16 + uVar18;
        do {
            *(s_00 + (*(arg3 + uVar29) * 0x5d97cb4c1db10000 >> (uVar27 & 0x3f)) * 4) = uVar29;
            uVar29 = uVar29 + 1;
            iVar5 = iVar5 + -1;
        } while (iVar5 != 0);
        uVar29 = uVar30;
    }
    uVar21 = *(arg3 + uVar15);
    *(pvVar3 + uVar22 * 4) = uVar18;
    if (((uVar21 ^ uVar14) & 0xffffffffffff) == 0) {
        uVar13 = uVar18 - uVar15;
        uVar16 = uVar12 - uVar18;
        uVar14 = 6;
        do {
            uVar17 = uVar14 + 8;
            if (uVar16 < uVar17) {
                if (uVar14 < uVar16) goto code_r0x00025d2a11ac;
                goto code_r0x00025d2a1338;
            }
            uVar21 = *(arg3 + uVar14 + uVar30);
            uVar22 = *(arg3 + uVar14 + uVar15);
            uVar14 = uVar17;
        } while (uVar21 == uVar22);
        uVar22 = uVar22 ^ uVar21;
        uVar14 = (uVar22 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar22 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar17 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
        goto code_r0x00025d2a1338;
    }
code_r0x00025d2a12e0:
    uVar18 = uVar18 + (uVar18 - uStack_70 >> 8);
    uVar29 = uVar18;
    uVar18 = uVar18 + 1;
    uVar13 = uStack_78._4_4_;
    uVar14 = uStack_70;
code_r0x00025d2a15e0:
    iVar5 = uVar14;
    uVar30 = uVar18;
    uVar15 = uVar18 + 9;
    if (uVar13 <= uVar18 || uVar12 < uVar15) goto code_r0x00025d2a2c7c;
    goto code_r0x00025d2a1210;
    while (uVar14 = uVar14 + 1, uVar16 != uVar14) {
code_r0x00025d2a11ac:
        if (*(arg3 + uVar18 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x00025d2a1338;
    }
    uVar14 = uVar16;
code_r0x00025d2a1338:
    iVar5 = uVar14;
    if (iVar5 != 0) {
        if (((uVar13 + 8 <= uVar18) && (uVar15 = uVar18 - uStack_70, 0 < uVar15)) &&
           (puVar1 = arg3 + (uVar18 - 8), uVar14 = *(puVar1 - uVar13) ^ *puVar1, uVar14 >> 0x38 == 0)) {
            uVar16 = LZCOUNT(uVar14 | 1) >> 3;
            if (uVar15 <= uVar16) {
                uVar16 = uVar15;
            }
            uVar18 = uVar18 - uVar16;
            iVar5 = uVar16 + iVar5;
            if (iVar5 == 0) goto code_r0x00025d2a12e0;
        }
code_r0x00025d2a137c:
        uVar15 = 4;
        if (uVar13 < 1) {
            uVar15 = -uVar13;
        }
        uStack_a8 = uVar13;
        uVar19 = *(auStack_c8 + (uVar15 + 4) * 4);
        iVar6 = uVar15 * 4;
        uVar24 = *(auStack_c8 + iVar6);
        *(auStack_c0 + iVar6 + 4) = *(auStack_c0 + iVar6);
        *(auStack_c8 + iVar6 + 4) = uVar24;
        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar19);
        uVar14 = uStack_70 & 0xffffffff;
        uVar16 = uVar18 - uStack_70;
        iVar20 = uStack_70;
        if (uVar16 != 0) {
            if (uVar16 == 1) {
                iVar20 = uStack_70 + 1;
                uStack_70 = CONCAT44(uStack_70._4_4_,iVar20);
                uVar30 = uStack_108 & 0xffffffff;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                puStack_110[uVar30] = *(iStack_148 + uVar14);
                iStack_7c = iStack_7c + -1;
            }
            else {
                puVar11 = iStack_148 + uVar14;
                if (uStack_140 < uVar18 + 0xf) {
                    sym.imp.memcpy(puStack_110 + (uStack_108 & 0xffffffff),puVar11,uVar16);
                }
                else {
                    puVar8 = puStack_110 + (uStack_108 & 0xffffffff);
                    do {
                        puVar9 = puVar11 + 2;
                        uVar24 = *puVar11;
                        puVar8[1] = puVar11[1];
                        *puVar8 = uVar24;
                        puVar8 = puVar8 + 2;
                        puVar11 = puVar9;
                    } while (puVar9 < iStack_148 + uVar18);
                }
                iVar20 = uStack_70 + uVar16;
                iStack_7c = iStack_7c - uVar16;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar16);
            }
        }
        uVar17 = iVar20 + iVar5;
        uStack_70 = CONCAT44(uStack_70._4_4_,uVar17);
        if (uVar13 < 1) {
            uVar13 = 7;
        }
        else {
            uVar13 = uVar13 + 7;
            uVar25 = 0x1c - LZCOUNT(uVar13);
            *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar13 & 7 | uVar25 * '\b';
            uVar14 = uStack_d8 & 0xffffffff;
            uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
            *(iStack_d0 + uVar14 * 4) = (uVar13 >> 3 & (-1 << (uVar25 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar25 & 0x1f));
            iStack_7c = iStack_7c + -5;
            uVar13 = 0x1f;
        }
        uVar25 = uVar16 - 3;
        if (2 < uVar16) {
            uVar16 = uVar25;
            if (0xfe < uVar25) {
                uVar16 = 0xff;
            }
            uVar23 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar16;
            iVar20 = iStack_7c + -1;
            if (0xfe < uVar25) {
                *(iStack_100 + uVar23) = uVar25;
                uVar23 = uStack_f8 + 5;
                iVar20 = iStack_7c + -5;
            }
            iStack_7c = iVar20;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar23);
            uVar16 = 3;
        }
        uVar25 = iVar5 - 2;
        uVar23 = uVar25 - uVar13;
        if (uVar13 <= uVar25) {
            uVar25 = uVar23;
            if (0xfe < uVar23) {
                uVar25 = 0xff;
            }
            uVar28 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar25;
            iVar20 = iStack_7c + -1;
            if (0xfe < uVar23) {
                *(iStack_100 + uVar28) = uVar23;
                uVar28 = uStack_f8 + 5;
                iVar20 = iStack_7c + -5;
            }
            iStack_7c = iVar20;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar28);
            uVar25 = uVar13;
        }
        uVar14 = uStack_e8 & 0xffffffff;
        uVar13 = uStack_e8 + 1;
        uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar13);
        *(iStack_f0 + uVar14) = uVar16 * '@' + (uVar15 << 3) + uVar25;
        if (uVar13 <= uStack_f8) {
            uVar13 = uStack_f8;
        }
        iVar20 = iStack_7c + -1;
        if (0x3fff < uVar13) {
            iVar20 = 0;
        }
        iStack_7c = iStack_7c + -1;
        uStack_78 = CONCAT44(iVar20 + uVar17,uStack_78);
        uVar18 = iVar5 + uVar18;
        uVar13 = iVar20 + uVar17;
        uVar14 = uVar17;
        goto code_r0x00025d2a15e0;
    }
    goto code_r0x00025d2a12e0;
}

