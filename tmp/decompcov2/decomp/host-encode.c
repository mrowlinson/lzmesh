
//WARNING: Removing unreachable block (ram,0x000191754a98)

int fcn.191752b40(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6)

{
    uint32_t uVar1;
    int64_t iVar2;
    uint32_t uVar3;
    int iVar4;
    uint64_t uVar5;
    ulong *puVar6;
    uint64_t uVar7;
    ulong *puVar8;
    ulong *puVar9;
    uint32_t uVar10;
    uint32_t uVar11;
    uint32_t uVar12;
    uint32_t uVar13;
    uint64_t uVar14;
    uint32_t uVar15;
    uint32_t uVar16;
    uint uVar17;
    uint64_t uVar18;
    uint64_t uVar19;
    uint32_t uVar20;
    int64_t iVar21;
    ulong uVar22;
    uint64_t uVar23;
    int iVar24;
    uint64_t uVar25;
    uint32_t uVar26;
    int64_t iVar27;
    uint64_t uVar28;
    uchar *puVar29;
    uint64_t uVar30;
    uint64_t uVar31;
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
    puVar29 = uStack_128 + 0x2200;
    iStack_f0 = uStack_128 + 0x11800;
    iStack_100 = uStack_128 + 0x15800;
    iStack_e0 = uStack_128 + 0x19820;
    iStack_d0 = uStack_128 + 0x1d820;
    iStack_120 = uStack_128 + 0x2d820;
    auStack_c0 = *0x1917acc08;
    auStack_c8 = *0x1917acc00;
    uStack_b0 = *0x1917acc18;
    uStack_b8 = *0x1917acc10;
    uStack_a8 = 1;
    uStack_84 = 1;
    uStack_9c = *0x1917acc08;
    uStack_98 = *0x1917acc08 >> 0x20;
    uStack_a4 = *0x1917acc00;
    uStack_a0 = *0x1917acc00 >> 0x20;
    uStack_8c = *0x1917acc18;
    uStack_88 = *0x1917acc18 >> 0x20;
    uStack_94 = *0x1917acc10;
    uStack_90 = *0x1917acc10 >> 0x20;
    uStack_78 = 0x400000000000;
    uStack_80 = 0x4000;
    iStack_7c = 0x4000;
    uVar13 = arg6;
    uVar16 = 0x12;
    if (8 < uVar13) {
        uVar16 = 0x15;
    }
    uVar11 = 0x24 - LZCOUNT(uVar12 + 1);
    if (uVar11 <= uVar16) {
        uVar16 = uVar11;
    }
    iVar27 = uStack_128 + 0x4eda0;
    iVar21 = uStack_128 + 0x52da0;
    iVar2 = iVar27;
    if (uVar13 < 2) {
        iVar2 = 0;
        iVar21 = uStack_128 + 0x4ed8c;
    }
    uVar28 = iVar21 + 0x1fU & 0xffffffffffffffe0;
    uVar7 = 0;
    if (uVar13 != 0) {
        uVar7 = uVar28;
    }
    uVar14 = arg6;
    iStack_148 = arg3;
    puStack_138 = arg1;
    puStack_110 = puVar29;
    if (arg3 != 0) {
        if (iVar2 != 0) {
            func_0x0001980ec090(iVar27,0x4000);
            uVar14 = arg6 & 0xffffffff;
        }
        if (uVar7 != 0) {
            func_0x0001980ec090(uVar28,4L << (uVar16 & 0x3f));
            uVar14 = arg6 & 0xffffffff;
        }
    }
    if (arg4 == 0) {
        uVar28 = 0;
code_r0x0001917549d0:
        if (uVar28 <= uVar12) goto code_r0x000191754a3c;
    }
    else {
        uVar25 = 0;
        uVar30 = 0x40 - uVar16;
        uStack_70 = CONCAT44(uStack_70._4_4_,1);
        uStack_108 = CONCAT44(uStack_108._4_4_,1);
        *puVar29 = *arg3;
        uVar31 = 1;
        do {
            if (uVar12 < uVar31 + 9U) {
code_r0x0001917549b4:
                uVar7 = fcn.191754a9c(&iStack_148,arg4);
                uVar28 = uStack_130 & 0xffffffff;
                if ((uVar7 >> 0x1f & 1) == 0) goto code_r0x0001917549d0;
                break;
            }
            iVar4 = uVar14;
            if (4 < iVar4) {
                if (iVar4 == 5) {
code_r0x000191752dd0:
                    uVar10 = uVar31;
                    uVar11 = uVar10 - uStack_b8;
                    uVar13 = *(arg3 + uVar31);
                    uVar16 = uVar10;
                    if (((*(arg3 + uVar11) ^ uVar13) & 0xffff) == 0) {
                        uVar13 = uVar12 - uVar10;
                        uVar14 = 2;
                        do {
                            uVar15 = uVar14 + 8;
                            if (uVar13 < uVar15) {
                                if (uVar14 < uVar13) goto code_r0x0001917535bc;
                                goto code_r0x000191753620;
                            }
                            uVar18 = *(arg3 + uVar14 + uVar31);
                            uVar19 = *(arg3 + uVar14 + uVar11);
                            uVar14 = uVar15;
                        } while (uVar18 == uVar19);
                        uVar11 = 0;
                        uVar19 = uVar19 ^ uVar18;
                        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar13 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
                        goto code_r0x000191752eec;
                    }
                    uVar11 = uVar10 - uStack_b8._4_4_;
                    if (uVar13 == *(arg3 + uVar11)) {
                        uVar13 = uVar12 - uVar10;
                        uVar14 = 4;
                        do {
                            uVar26 = uVar14;
                            uVar15 = uVar26 + 8;
                            if (uVar13 < uVar15) {
                                if (uVar26 < uVar13) goto code_r0x0001917535f4;
                                goto code_r0x000191752e44;
                            }
                            uVar18 = *(arg3 + uVar14 + uVar31);
                            uVar19 = *(arg3 + uVar14 + uVar11);
                            uVar14 = uVar15;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar26 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191752e44:
                        uVar13 = uVar26;
                        uVar11 = 0xffffffff;
                        goto code_r0x000191752eec;
                    }
                    uVar11 = uVar10 - uStack_b0;
                    if (uVar13 == *(arg3 + uVar11)) {
                        uVar13 = uVar12 - uVar10;
                        uVar14 = 4;
                        do {
                            uVar26 = uVar14;
                            uVar15 = uVar26 + 8;
                            if (uVar13 < uVar15) {
                                if (uVar26 < uVar13) goto code_r0x00019175366c;
                                goto code_r0x000191752ee8;
                            }
                            uVar18 = *(arg3 + uVar14 + uVar31);
                            uVar19 = *(arg3 + uVar14 + uVar11);
                            uVar14 = uVar15;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar26 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191752ee8:
                        uVar13 = uVar26;
                        uVar11 = 0xfffffffe;
                        goto code_r0x000191752eec;
                    }
                    goto code_r0x000191752f6c;
                }
                if (iVar4 != 9) {
                    return 0;
                }
code_r0x000191753b68:
                uVar10 = uVar31;
                uVar11 = uVar10 - uStack_b8;
                uVar13 = *(arg3 + uVar31);
                uVar16 = uVar10;
                if (((*(arg3 + uVar11) ^ uVar13) & 0xffff) == 0) {
                    uVar13 = uVar12 - uVar10;
                    uVar14 = 2;
                    do {
                        uVar15 = uVar14 + 8;
                        if (uVar13 < uVar15) {
                            if (uVar14 < uVar13) goto code_r0x000191753890;
                            goto code_r0x0001917538f4;
                        }
                        uVar18 = *(arg3 + uVar14 + uVar31);
                        uVar19 = *(arg3 + uVar14 + uVar11);
                        uVar14 = uVar15;
                    } while (uVar18 == uVar19);
                    uVar11 = 0;
                    uVar19 = uVar19 ^ uVar18;
                    uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar13 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
                    goto code_r0x000191753c84;
                }
                uVar11 = uVar10 - uStack_b8._4_4_;
                if (uVar13 == *(arg3 + uVar11)) {
                    uVar13 = uVar12 - uVar10;
                    uVar14 = 4;
                    do {
                        uVar26 = uVar14;
                        uVar15 = uVar26 + 8;
                        if (uVar13 < uVar15) {
                            if (uVar26 < uVar13) goto code_r0x0001917538c8;
                            goto code_r0x000191753bdc;
                        }
                        uVar18 = *(arg3 + uVar14 + uVar31);
                        uVar19 = *(arg3 + uVar14 + uVar11);
                        uVar14 = uVar15;
                    } while (uVar18 == uVar19);
                    uVar19 = uVar19 ^ uVar18;
                    uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar26 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753bdc:
                    uVar13 = uVar26;
                    uVar11 = 0xffffffff;
                    goto code_r0x000191753c84;
                }
                uVar11 = uVar10 - uStack_b0;
                if (uVar13 == *(arg3 + uVar11)) {
                    uVar13 = uVar12 - uVar10;
                    uVar14 = 4;
                    do {
                        uVar26 = uVar14;
                        uVar15 = uVar26 + 8;
                        if (uVar13 < uVar15) {
                            if (uVar26 < uVar13) goto code_r0x000191753940;
                            goto code_r0x000191753c80;
                        }
                        uVar18 = *(arg3 + uVar14 + uVar31);
                        uVar19 = *(arg3 + uVar14 + uVar11);
                        uVar14 = uVar15;
                    } while (uVar18 == uVar19);
                    uVar19 = uVar19 ^ uVar18;
                    uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar26 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753c80:
                    uVar13 = uVar26;
                    uVar11 = 0xfffffffe;
                    goto code_r0x000191753c84;
                }
                goto code_r0x000191753d00;
            }
            if (iVar4 != 0) {
                if (iVar4 != 1) {
                    return 0;
                }
code_r0x00019175453c:
                uVar16 = uVar31;
                uVar13 = uVar16 - uStack_b8;
                if (*(arg3 + uVar31) == *(arg3 + uVar13)) {
                    uVar11 = uVar12 - uVar16;
                    uVar14 = 2;
                    do {
                        uVar10 = uVar14 + 8;
                        if (uVar11 < uVar10) {
                            if (uVar14 < uVar11) goto code_r0x00019175448c;
                            goto code_r0x000191754598;
                        }
                        uVar18 = *(arg3 + uVar14 + uVar31);
                        uVar19 = *(arg3 + uVar14 + uVar13);
                        uVar14 = uVar10;
                    } while (uVar18 == uVar19);
                    uVar19 = uVar19 ^ uVar18;
                    uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                    uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                    uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                    uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                    uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                    uVar14 = (uVar10 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
                    goto code_r0x000191754598;
                }
                goto code_r0x000191754610;
            }
            uVar31 = iStack_7c + uStack_70;
            uVar11 = iStack_7c + uStack_70 + 9;
            iVar4 = uStack_70;
code_r0x00019175493c:
            if (uVar12 < uVar11) goto code_r0x0001917549b4;
            uVar16 = uStack_e8;
            if (uStack_e8 <= uStack_f8) {
                uVar16 = uStack_f8;
            }
            iVar24 = iStack_7c;
            if (iStack_7c < 0x28 || 0x3fff < uVar16) {
                iVar24 = 0;
            }
            iVar4 = fcn.191754a9c(&iStack_148,iVar24 + iVar4);
            uVar14 = arg6 & 0xffffffff;
        } while (-1 < iVar4);
    }
    uVar28 = uVar12 + 5;
    if (arg2 < uVar12 + 5) {
        return 0;
    }
    if ((4 < uStack_130._4_4_) && (puStack_138 != NULL)) {
        *puStack_138 = 0;
        *(puStack_138 + 1) = uVar12;
        uVar28 = uVar12 + 5;
    }
    uStack_130 = CONCAT44(uStack_130._4_4_,uVar28);
    if ((uVar28 <= uStack_130._4_4_) && (puStack_138 != NULL)) {
        func_0x0001980ec180(puStack_138 + 5,arg3,arg4);
        uVar28 = uStack_130 & 0xffffffff;
    }
code_r0x000191754a3c:
    if (uVar28 < arg2) {
        puStack_138[uVar28] = 0xff;
        return uVar28 + 1;
    }
    return 0;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x0001917535bc:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar11 + uVar14)) goto code_r0x000191753620;
    }
    uVar11 = 0;
    goto code_r0x000191752eec;
code_r0x000191753620:
    uVar13 = uVar14;
    uVar11 = 0;
    goto code_r0x000191752eec;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x0001917535f4:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar11 + uVar14)) {
            uVar11 = 0xffffffff;
            goto code_r0x00019175371c;
        }
    }
    uVar11 = 0xffffffff;
code_r0x000191752eec:
    if (uVar13 == 0) {
code_r0x000191752f6c:
        uVar14 = *(arg3 + uVar31);
        uVar19 = uVar14 * -0x66a26834b3e24f00 >> (uVar30 & 0x3f);
        uVar18 = uVar14 * -0x6834b3e24f000000 >> (uVar30 & 0x3f);
        uVar20 = uVar14 * 0x3779b100 >> 0x14;
        uVar11 = *(uVar7 + uVar19 * 4);
        uVar26 = *(uVar7 + uVar18 * 4);
        uVar15 = *(iVar2 + uVar20 * 4);
        uVar13 = uVar25 + 1;
        uVar25 = uVar13;
        if (uVar13 < uVar10) {
            do {
                uVar17 = uVar25;
                *(iVar27 + (*(arg3 + uVar25) * 0x3779b100 >> 0x14) * 4) = uVar17;
                iVar21 = *(arg3 + uVar25);
                *(uVar28 + (iVar21 * -0x6834b3e24f000000 >> (uVar30 & 0x3f)) * 4) = uVar17;
                *(uVar28 + (iVar21 * -0x66a26834b3e24f00 >> (uVar30 & 0x3f)) * 4) = uVar17;
                uVar25 = uVar25 + 1;
            } while (uVar10 != uVar25);
            uVar25 = uVar31;
        }
        uVar5 = *(arg3 + uVar11);
        uVar23 = *(arg3 + uVar26);
        uVar22 = *(arg3 + uVar15);
        *(iVar2 + uVar20 * 4) = uVar10;
        *(uVar7 + uVar18 * 4) = uVar10;
        *(uVar7 + uVar19 * 4) = uVar10;
        if (((uVar5 ^ uVar14) & 0xffffffffffffff) == 0) {
            uVar26 = uVar10 - uVar11;
            uVar13 = uVar12 - uVar10;
            uVar14 = 7;
            do {
                uVar15 = uVar14 + 8;
                if (uVar13 < uVar15) {
                    if (uVar14 < uVar13) goto code_r0x000191753634;
                    goto code_r0x000191753338;
                }
                uVar18 = *(arg3 + uVar14 + uVar31);
                uVar19 = *(arg3 + uVar14 + uVar11);
                uVar14 = uVar15;
            } while (uVar18 == uVar19);
            uVar19 = uVar19 ^ uVar18;
            uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
            uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
            uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
            uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
            uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753338:
            uVar15 = uVar14;
            if (uVar15 != 0) {
                if (((uVar10 < uVar26 + 8) || (uVar13 = uVar10 - uStack_70, uVar13 < 1)) ||
                   (uVar14 = *((arg3 - uVar26) + (uVar10 - 8)) ^ *(arg3 + (uVar10 - 8)), uVar14 >> 0x38 != 0)) {
                    if (0x27 < uVar15) {
                        uVar11 = uVar26;
                        uVar13 = uVar15;
                        goto code_r0x000191752ef4;
                    }
                    iVar4 = 0;
                    if (uVar26 != 0) {
                        iVar4 = 0x24 - LZCOUNT(uVar26 + 7);
                    }
                    uVar16 = uVar10 + 1;
                    uVar14 = uVar16;
                    if (*(arg3 + uVar16) == *(arg3 + (uVar16 - uStack_b8))) {
                        uVar20 = uVar12 - uVar16;
                        uVar13 = uVar10 + 3;
                        uVar11 = uVar13 - uStack_b8;
                        uVar31 = 2;
                        do {
                            uVar1 = uVar31 + 8;
                            if (uVar20 < uVar1) {
                                if (uVar31 < uVar20) goto code_r0x00019175372c;
                                goto code_r0x000191753414;
                            }
                            uVar18 = *(arg3 + uVar31 + uVar14);
                            uVar19 = *(arg3 + uVar31 + (uVar16 - uStack_b8));
                            uVar11 = uVar11 + 8;
                            uVar13 = uVar13 + 8;
                            uVar31 = uVar1;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar31 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar31 = (uVar31 & 0xcccccccccccccccc) >> 2 | (uVar31 & 0x3333333333333333) << 2;
                        uVar31 = (uVar31 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar31 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar31 = (uVar31 & 0xff00ff00ff00ff00) >> 8 | (uVar31 & 0xff00ff00ff00ff) << 8;
                        uVar31 = (uVar31 & 0xffff0000ffff0000) >> 0x10 | (uVar31 & 0xffff0000ffff) << 0x10;
                        uVar31 = (uVar1 + (LZCOUNT(uVar31 >> 0x20 | uVar31 << 0x20) >> 3)) - 8;
code_r0x000191753414:
                        uVar13 = uVar31;
                        if ((uVar13 == 0) || (iVar4 <= (uVar15 - uVar13) * 4 + 4)) goto code_r0x00019175342c;
code_r0x0001917534d4:
                        uVar11 = 0;
                        goto code_r0x000191752ef4;
                    }
code_r0x00019175342c:
                    uVar13 = *(uVar28 + (*(arg3 + uVar14) * -0x66a26834b3e24f00 >> (uVar30 & 0x3f)) * 4);
                    if (((*(arg3 + uVar13) ^ *(arg3 + uVar14)) & 0xffffffffffffff) == 0) {
                        uVar11 = uVar16 - uVar13;
                        uVar1 = uVar12 - uVar16;
                        uVar31 = 7;
                        uVar20 = uVar10;
                        do {
                            uVar20 = uVar20 + 8;
                            uVar3 = uVar31 + 8;
                            if (uVar1 < uVar3) {
                                if (uVar31 < uVar1) goto code_r0x000191753764;
                                goto code_r0x000191753578;
                            }
                            uVar18 = *(arg3 + uVar31 + uVar14);
                            uVar19 = *(arg3 + uVar31 + uVar13);
                            uVar31 = uVar3;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar31 = (uVar3 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753578:
                        uVar13 = uVar31;
                        if (uVar13 != 0) {
                            iVar24 = 0;
                            if (uVar11 != 0) {
                                iVar24 = 0x24 - LZCOUNT(uVar11 + 7);
                            }
                            if (iVar24 + (uVar15 - uVar13) * 4 + 4 < iVar4) goto code_r0x000191752ef4;
                        }
                    }
                    uVar16 = uVar10 + 2;
                    if (((*(arg3 + (uVar16 - uStack_b8)) ^ *(arg3 + uVar16)) & 0xffffff) == 0) {
                        uVar20 = uVar12 - uVar16;
                        uVar13 = uVar10 + 5;
                        uVar11 = uVar13 - uStack_b8;
                        uVar14 = 3;
                        do {
                            uVar1 = uVar14 + 8;
                            if (uVar20 < uVar1) {
                                if (uVar14 < uVar20) goto code_r0x0001917537a0;
                                goto code_r0x0001917534bc;
                            }
                            uVar19 = *(arg3 + uVar14 + uVar16);
                            uVar31 = *(arg3 + uVar14 + (uVar16 - uStack_b8));
                            uVar11 = uVar11 + 8;
                            uVar13 = uVar13 + 8;
                            uVar14 = uVar1;
                        } while (uVar19 == uVar31);
                        uVar31 = uVar31 ^ uVar19;
                        uVar14 = (uVar31 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar31 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar14 = (uVar1 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x0001917534bc:
                        uVar13 = uVar14;
                        if (uVar13 != 0) {
                            if ((uVar15 - uVar13) * 4 + 8 < iVar4) goto code_r0x0001917534d4;
                        }
                    }
                }
                else {
                    uVar16 = LZCOUNT(uVar14 | 1) >> 3;
                    if (uVar13 <= uVar16) {
                        uVar16 = uVar13;
                    }
                    uVar15 = uVar16 + uVar15;
                    uVar10 = uVar10 - uVar16;
                }
                uVar16 = uVar10;
                uVar13 = uVar15;
                uVar11 = uVar26;
                if (uVar13 != 0) goto code_r0x000191752ef4;
            }
        }
        else if (((uVar23 ^ uVar14) & 0xffffffffff) == 0) {
            uVar13 = uVar12 - uVar10;
            uVar14 = 5;
            do {
                uVar11 = uVar14 + 8;
                if (uVar13 < uVar11) {
                    if (uVar14 < uVar13) goto code_r0x0001917536a8;
                    goto code_r0x000191753314;
                }
                uVar18 = *(arg3 + uVar14 + uVar31);
                uVar19 = *(arg3 + uVar14 + uVar26);
                uVar14 = uVar11;
            } while (uVar18 == uVar19);
            uVar19 = uVar19 ^ uVar18;
            uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
            uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
            uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
            uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
            uVar14 = (uVar11 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753314:
            uVar13 = uVar14;
            if (5 < uVar13) {
                uVar13 = 6;
            }
            uVar13 = *(uVar13 * 4 + 0x1917acc24);
code_r0x000191753330:
            uVar26 = uVar10 - uVar26;
            if (uVar26 < uVar13) goto code_r0x000191753338;
        }
        else if (((uVar22 ^ uVar14) & 0xffffff) == 0) {
            uVar13 = uVar12 - uVar10;
            uVar14 = 3;
            do {
                uVar11 = uVar14 + 8;
                if (uVar13 < uVar11) {
                    if (uVar14 < uVar13) goto code_r0x0001917536e8;
                    goto code_r0x000191753058;
                }
                uVar18 = *(arg3 + uVar14 + uVar31);
                uVar19 = *(arg3 + uVar14 + uVar15);
                uVar14 = uVar11;
            } while (uVar18 == uVar19);
            uVar19 = uVar19 ^ uVar18;
            uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
            uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
            uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
            uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
            uVar14 = (uVar11 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753058:
            uVar13 = uVar14;
            if (5 < uVar13) {
                uVar13 = 6;
            }
            uVar13 = *(uVar13 * 4 + 0x1917acc24);
            uVar26 = uVar15;
            goto code_r0x000191753330;
        }
        uVar16 = uVar16 + (uVar16 - uStack_70 >> 8);
        uVar25 = uVar16;
        uVar13 = uVar16 + 1;
        uVar16 = uStack_78._4_4_;
        iVar4 = uStack_70;
    }
    else {
code_r0x000191752ef4:
        uVar10 = 4;
        if (uVar11 < 1) {
            uVar10 = -uVar11;
        }
        uStack_a8 = uVar11;
        uVar17 = *(auStack_c8 + (uVar10 + 4) * 4);
        iVar21 = uVar10 * 4;
        uVar22 = *(auStack_c8 + iVar21);
        *(auStack_c0 + iVar21 + 4) = *(auStack_c0 + iVar21);
        *(auStack_c8 + iVar21 + 4) = uVar22;
        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar17);
        uVar14 = uStack_70 & 0xffffffff;
        uVar15 = uVar16 - uStack_70;
        iVar4 = uStack_70;
        if (uVar15 != 0) {
            if (uVar15 == 1) {
                iVar4 = uStack_70 + 1;
                uStack_70 = CONCAT44(uStack_70._4_4_,iVar4);
                uVar31 = uStack_108 & 0xffffffff;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                puStack_110[uVar31] = *(iStack_148 + uVar14);
                iStack_7c = iStack_7c + -1;
            }
            else {
                puVar9 = iStack_148 + uVar14;
                if (uStack_140 < uVar16 + 0xf) {
                    func_0x0001980ec180(puStack_110 + (uStack_108 & 0xffffffff),puVar9,uVar15);
                }
                else {
                    puVar6 = puStack_110 + (uStack_108 & 0xffffffff);
                    do {
                        puVar8 = puVar9 + 2;
                        uVar22 = *puVar9;
                        puVar6[1] = puVar9[1];
                        *puVar6 = uVar22;
                        puVar6 = puVar6 + 2;
                        puVar9 = puVar8;
                    } while (puVar8 < iStack_148 + uVar16);
                }
                iVar4 = uStack_70 + uVar15;
                iStack_7c = iStack_7c - uVar15;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar15);
            }
        }
        iVar4 = iVar4 + uVar13;
        uStack_70 = CONCAT44(uStack_70._4_4_,iVar4);
        if (uVar11 < 1) {
            uVar11 = 7;
        }
        else {
            uVar11 = uVar11 + 7;
            uVar26 = 0x1c - LZCOUNT(uVar11);
            *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar11 & 7 | (uVar26 & 0x1f) << 3;
            uVar14 = uStack_d8 & 0xffffffff;
            uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
            *(iStack_d0 + uVar14 * 4) = (uVar11 >> 3 & (-1 << (uVar26 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar26 & 0x1f));
            iStack_7c = iStack_7c + -5;
            uVar11 = 0x1f;
        }
        uVar26 = uVar15 - 3;
        if (2 < uVar15) {
            uVar15 = uVar26;
            if (0xfe < uVar26) {
                uVar15 = 0xff;
            }
            uVar20 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar15;
            iVar24 = iStack_7c + -1;
            if (0xfe < uVar26) {
                *(iStack_100 + uVar20) = uVar26;
                uVar20 = uStack_f8 + 5;
                iVar24 = iStack_7c + -5;
            }
            iStack_7c = iVar24;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar20);
            uVar15 = 3;
        }
        uVar26 = uVar13 - 2;
        uVar20 = uVar26 - uVar11;
        if (uVar11 <= uVar26) {
            uVar26 = uVar20;
            if (0xfe < uVar20) {
                uVar26 = 0xff;
            }
            uVar1 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar26;
            iVar24 = iStack_7c + -1;
            if (0xfe < uVar20) {
                *(iStack_100 + uVar1) = uVar20;
                uVar1 = uStack_f8 + 5;
                iVar24 = iStack_7c + -5;
            }
            iStack_7c = iVar24;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar1);
            uVar26 = uVar11;
        }
        uVar14 = uStack_e8 & 0xffffffff;
        uVar11 = uStack_e8 + 1;
        uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar11);
        *(iStack_f0 + uVar14) = uVar15 * '@' + (uVar10 << 3) + uVar26;
        if (uVar11 <= uStack_f8) {
            uVar11 = uStack_f8;
        }
        iVar24 = iStack_7c + -1;
        if (0x3fff < uVar11) {
            iVar24 = 0;
        }
        iStack_7c = iStack_7c + -1;
        uStack_78 = CONCAT44(iVar24 + iVar4,uStack_78);
        uVar13 = uVar13 + uVar16;
        uVar16 = iVar24 + iVar4;
    }
    uVar31 = uVar13;
    uVar11 = uVar13 + 9;
    if (uVar16 <= uVar13 || uVar12 < uVar11) goto code_r0x00019175493c;
    goto code_r0x000191752dd0;
code_r0x00019175366c:
    if (*(arg3 + uVar10 + uVar14) == *(arg3 + uVar11 + uVar14)) goto code_r0x000191753684;
    uVar11 = 0xfffffffe;
code_r0x00019175371c:
    uVar13 = uVar14;
    goto code_r0x000191752eec;
code_r0x000191753684:
    uVar14 = uVar14 + 1;
    if (uVar13 == uVar14) goto code_r0x000191753690;
    goto code_r0x00019175366c;
code_r0x000191753690:
    uVar11 = 0xfffffffe;
    goto code_r0x000191752eec;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x000191753634:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar11 + uVar14)) goto code_r0x000191753338;
    }
    uVar14 = uVar13;
    goto code_r0x000191753338;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x0001917536a8:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar26 + uVar14)) goto code_r0x000191753314;
    }
    uVar14 = uVar13;
    goto code_r0x000191753314;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x0001917536e8:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x000191753058;
    }
    uVar14 = uVar13;
    goto code_r0x000191753058;
    while( true ) {
        uVar31 = uVar31 + 1;
        uVar11 = uVar11 + 1;
        uVar13 = uVar13 + 1;
        if (uVar20 == uVar31) break;
code_r0x00019175372c:
        if (*(arg3 + uVar13) != *(arg3 + uVar11)) goto code_r0x000191753414;
    }
    uVar31 = uVar20;
    goto code_r0x000191753414;
    while( true ) {
        uVar31 = uVar31 + 1;
        uVar20 = uVar20 + 1;
        if (uVar1 == uVar31) break;
code_r0x000191753764:
        if (*(arg3 + uVar20) != *(arg3 + uVar13 + uVar31)) goto code_r0x000191753578;
    }
    uVar31 = uVar1;
    goto code_r0x000191753578;
    while( true ) {
        uVar14 = uVar14 + 1;
        uVar11 = uVar11 + 1;
        uVar13 = uVar13 + 1;
        if (uVar20 == uVar14) break;
code_r0x0001917537a0:
        if (*(arg3 + uVar13) != *(arg3 + uVar11)) goto code_r0x0001917534bc;
    }
    uVar14 = uVar20;
    goto code_r0x0001917534bc;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x000191753890:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar11 + uVar14)) goto code_r0x0001917538f4;
    }
    uVar11 = 0;
    goto code_r0x000191753c84;
code_r0x0001917538f4:
    uVar13 = uVar14;
    uVar11 = 0;
    goto code_r0x000191753c84;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x0001917538c8:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar11 + uVar14)) {
            uVar11 = 0xffffffff;
            goto code_r0x0001917539f0;
        }
    }
    uVar11 = 0xffffffff;
code_r0x000191753c84:
    if (uVar13 != 0) {
        goto code_r0x000191753c8c;
    }
code_r0x000191753d00:
    uVar14 = *(arg3 + uVar31);
    uVar19 = uVar14 * -0x66a26834b3e24f00 >> (uVar30 & 0x3f);
    uVar18 = uVar14 * -0x6834b3e24f000000 >> (uVar30 & 0x3f);
    uVar20 = uVar14 * 0x3779b100 >> 0x14;
    uVar11 = *(uVar7 + uVar19 * 4);
    uVar26 = *(uVar7 + uVar18 * 4);
    uVar15 = *(iVar2 + uVar20 * 4);
    uVar13 = uVar25 + 1;
    uVar25 = uVar13;
    if (uVar13 < uVar10) {
        do {
            uVar17 = uVar25;
            *(iVar27 + (*(arg3 + uVar25) * 0x3779b100 >> 0x14) * 4) = uVar17;
            iVar21 = *(arg3 + uVar25);
            *(uVar28 + (iVar21 * -0x6834b3e24f000000 >> (uVar30 & 0x3f)) * 4) = uVar17;
            *(uVar28 + (iVar21 * -0x66a26834b3e24f00 >> (uVar30 & 0x3f)) * 4) = uVar17;
            uVar25 = uVar25 + 1;
        } while (uVar10 != uVar25);
        uVar25 = uVar31;
    }
    uVar5 = *(arg3 + uVar11);
    uVar23 = *(arg3 + uVar26);
    uVar22 = *(arg3 + uVar15);
    *(iVar2 + uVar20 * 4) = uVar10;
    *(uVar7 + uVar18 * 4) = uVar10;
    *(uVar7 + uVar19 * 4) = uVar10;
    if (((uVar5 ^ uVar14) & 0xffffffffffffff) == 0) {
        uVar26 = uVar10 - uVar11;
        uVar13 = uVar12 - uVar10;
        uVar14 = 7;
        do {
            uVar15 = uVar14 + 8;
            if (uVar13 < uVar15) {
                if (uVar14 < uVar13) goto code_r0x000191753908;
                goto code_r0x0001917540cc;
            }
            uVar18 = *(arg3 + uVar14 + uVar31);
            uVar19 = *(arg3 + uVar14 + uVar11);
            uVar14 = uVar15;
        } while (uVar18 == uVar19);
        uVar19 = uVar19 ^ uVar18;
        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x0001917540cc:
        uVar15 = uVar14;
        if (uVar15 != 0) {
            if (((uVar10 < uVar26 + 8) || (uVar13 = uVar10 - uStack_70, uVar13 < 1)) ||
               (uVar14 = *((arg3 - uVar26) + (uVar10 - 8)) ^ *(arg3 + (uVar10 - 8)), uVar14 >> 0x38 != 0)) {
                if (uVar15 < 0x28) {
                    iVar4 = 0;
                    if (uVar26 != 0) {
                        iVar4 = 0x24 - LZCOUNT(uVar26 + 7);
                    }
                    uVar16 = uVar10 + 1;
                    uVar14 = uVar16;
                    if (*(arg3 + uVar16) == *(arg3 + (uVar16 - uStack_b8))) {
                        uVar20 = uVar12 - uVar16;
                        uVar13 = uVar10 + 3;
                        uVar11 = uVar13 - uStack_b8;
                        uVar31 = 2;
                        do {
                            uVar1 = uVar31 + 8;
                            if (uVar20 < uVar1) {
                                if (uVar31 < uVar20) goto code_r0x000191753a00;
                                goto code_r0x0001917541a8;
                            }
                            uVar18 = *(arg3 + uVar31 + uVar14);
                            uVar19 = *(arg3 + uVar31 + (uVar16 - uStack_b8));
                            uVar11 = uVar11 + 8;
                            uVar13 = uVar13 + 8;
                            uVar31 = uVar1;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar31 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar31 = (uVar31 & 0xcccccccccccccccc) >> 2 | (uVar31 & 0x3333333333333333) << 2;
                        uVar31 = (uVar31 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar31 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar31 = (uVar31 & 0xff00ff00ff00ff00) >> 8 | (uVar31 & 0xff00ff00ff00ff) << 8;
                        uVar31 = (uVar31 & 0xffff0000ffff0000) >> 0x10 | (uVar31 & 0xffff0000ffff) << 0x10;
                        uVar31 = (uVar1 + (LZCOUNT(uVar31 >> 0x20 | uVar31 << 0x20) >> 3)) - 8;
code_r0x0001917541a8:
                        uVar13 = uVar31;
                        if ((uVar13 != 0) && ((uVar15 - uVar13) * 4 + 4 < iVar4)) {
                            uVar11 = 0;
                            goto code_r0x000191753c8c;
                        }
                    }
                    uVar31 = *(arg3 + uVar14);
                    uVar19 = uVar31 * -0x66a26834b3e24f00 >> (uVar30 & 0x3f);
                    uVar18 = uVar31 * -0x6834b3e24f000000 >> (uVar30 & 0x3f);
                    uVar3 = uVar31 * 0x3779b100 >> 0x14;
                    uVar20 = *(uVar7 + uVar19 * 4);
                    uVar1 = *(uVar7 + uVar18 * 4);
                    uVar11 = *(iVar2 + uVar3 * 4);
                    iVar24 = uVar25;
                    uVar13 = iVar24 + 1;
                    uVar25 = uVar13;
                    if (uVar13 < uVar16) {
                        iVar24 = uVar10 - iVar24;
                        do {
                            uVar17 = uVar25;
                            *(iVar27 + (*(arg3 + uVar25) * 0x3779b100 >> 0x14) * 4) = uVar17;
                            iVar21 = *(arg3 + uVar25);
                            *(uVar28 + (iVar21 * -0x6834b3e24f000000 >> (uVar30 & 0x3f)) * 4) = uVar17;
                            *(uVar28 + (iVar21 * -0x66a26834b3e24f00 >> (uVar30 & 0x3f)) * 4) = uVar17;
                            uVar25 = uVar25 + 1;
                            iVar24 = iVar24 + -1;
                        } while (iVar24 != 0);
                        uVar25 = uVar14;
                    }
                    uVar23 = *(arg3 + uVar20);
                    uVar5 = *(arg3 + uVar1);
                    uVar22 = *(arg3 + uVar11);
                    *(iVar2 + uVar3 * 4) = uVar16;
                    *(uVar7 + uVar18 * 4) = uVar16;
                    *(uVar7 + uVar19 * 4) = uVar16;
                    if (((uVar23 ^ uVar31) & 0xffffffffffffff) == 0) {
                        uVar11 = uVar16 - uVar20;
                        uVar1 = uVar12 - uVar16;
                        uVar31 = 7;
                        uVar13 = uVar10;
                        do {
                            uVar13 = uVar13 + 8;
                            uVar3 = uVar31 + 8;
                            if (uVar1 < uVar3) {
                                if (uVar31 < uVar1) goto code_r0x000191753a40;
                                goto code_r0x00019175436c;
                            }
                            uVar18 = *(arg3 + uVar31 + uVar14);
                            uVar19 = *(arg3 + uVar31 + uVar20);
                            uVar31 = uVar3;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar31 = (uVar3 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x00019175436c:
code_r0x0001917543ec:
                        uVar13 = uVar31;
                        if (uVar13 != 0) {
                            iVar24 = 0;
                            if (uVar11 != 0) {
                                iVar24 = 0x24 - LZCOUNT(uVar11 + 7);
                            }
                            if (iVar24 + (uVar15 - uVar13) * 4 + 4 < iVar4) goto code_r0x000191753c8c;
                        }
                    }
                    else if (((uVar5 ^ uVar31) & 0xffffffffff) == 0) {
                        uVar11 = uVar12 - uVar16;
                        uVar13 = uVar10 + 6;
                        uVar31 = 5;
                        do {
                            uVar20 = uVar31 + 8;
                            if (uVar11 < uVar20) {
                                if (uVar31 < uVar11) goto code_r0x000191753ab4;
                                goto code_r0x0001917543c8;
                            }
                            uVar18 = *(arg3 + uVar31 + uVar14);
                            uVar19 = *(arg3 + uVar31 + uVar1);
                            uVar13 = uVar13 + 8;
                            uVar31 = uVar20;
                        } while (uVar18 == uVar19);
                        uVar19 = uVar19 ^ uVar18;
                        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar31 = (uVar20 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x0001917543c8:
                        uVar13 = uVar31;
                        if (5 < uVar13) {
                            uVar13 = 6;
                        }
                        uVar11 = uVar16 - uVar1;
                        if (uVar11 < *(uVar13 * 4 + 0x1917acc24)) goto code_r0x0001917543ec;
                    }
                    else if (((uVar22 ^ uVar31) & 0xffffff) == 0) {
                        uVar20 = uVar12 - uVar16;
                        uVar13 = uVar10 + 4;
                        uVar31 = 3;
                        do {
                            uVar1 = uVar31 + 8;
                            if (uVar20 < uVar1) {
                                if (uVar31 < uVar20) goto code_r0x000191753af0;
                                goto code_r0x0001917542d4;
                            }
                            uVar19 = *(arg3 + uVar31 + uVar16);
                            uVar14 = *(arg3 + uVar31 + uVar11);
                            uVar13 = uVar13 + 8;
                            uVar31 = uVar1;
                        } while (uVar19 == uVar14);
                        uVar14 = uVar14 ^ uVar19;
                        uVar14 = (uVar14 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar14 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar31 = (uVar1 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x0001917542d4:
                        uVar13 = uVar31;
                        if (5 < uVar13) {
                            uVar13 = 6;
                        }
                        uVar11 = uVar16 - uVar11;
                        if (uVar11 < *(uVar13 * 4 + 0x1917acc24)) goto code_r0x0001917543ec;
                    }
                    uVar16 = uVar10 + 2;
                    if (((*(arg3 + (uVar16 - uStack_b8)) ^ *(arg3 + uVar16)) & 0xffffff) == 0) {
                        uVar20 = uVar12 - uVar16;
                        uVar13 = uVar10 + 5;
                        uVar11 = uVar13 - uStack_b8;
                        uVar14 = 3;
                        do {
                            uVar1 = uVar14 + 8;
                            if (uVar20 < uVar1) {
                                if (uVar14 < uVar20) goto code_r0x000191753a7c;
                                goto code_r0x000191753860;
                            }
                            uVar19 = *(arg3 + uVar14 + uVar16);
                            uVar31 = *(arg3 + uVar14 + (uVar16 - uStack_b8));
                            uVar11 = uVar11 + 8;
                            uVar13 = uVar13 + 8;
                            uVar14 = uVar1;
                        } while (uVar19 == uVar31);
                        uVar31 = uVar31 ^ uVar19;
                        uVar14 = (uVar31 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar31 & 0x5555555555555555) << 1;
                        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
                        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
                        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
                        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
                        uVar14 = (uVar1 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753860:
                        uVar13 = uVar14;
                        if ((uVar13 != 0) && ((uVar15 - uVar13) * 4 + 8 < iVar4)) {
                            uVar11 = 0;
                            goto code_r0x000191753c8c;
                        }
                    }
                    uVar13 = uVar15;
                    uVar16 = uVar10;
                    goto code_r0x00019175444c;
                }
                uVar11 = uVar26;
                uVar13 = uVar15;
            }
            else {
                uVar16 = LZCOUNT(uVar14 | 1) >> 3;
                if (uVar13 <= uVar16) {
                    uVar16 = uVar13;
                }
                uVar13 = uVar16 + uVar15;
                uVar16 = uVar10 - uVar16;
code_r0x00019175444c:
                uVar11 = uVar26;
                if (uVar13 == 0) goto code_r0x000191754458;
            }
code_r0x000191753c8c:
            uVar10 = 4;
            if (uVar11 < 1) {
                uVar10 = -uVar11;
            }
            uStack_a8 = uVar11;
            uVar17 = *(auStack_c8 + (uVar10 + 4) * 4);
            iVar21 = uVar10 * 4;
            uVar22 = *(auStack_c8 + iVar21);
            *(auStack_c0 + iVar21 + 4) = *(auStack_c0 + iVar21);
            *(auStack_c8 + iVar21 + 4) = uVar22;
            uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar17);
            uVar14 = uStack_70 & 0xffffffff;
            uVar15 = uVar16 - uStack_70;
            iVar4 = uStack_70;
            if (uVar15 != 0) {
                if (uVar15 == 1) {
                    iVar4 = uStack_70 + 1;
                    uStack_70 = CONCAT44(uStack_70._4_4_,iVar4);
                    uVar31 = uStack_108 & 0xffffffff;
                    uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                    puStack_110[uVar31] = *(iStack_148 + uVar14);
                    iStack_7c = iStack_7c + -1;
                }
                else {
                    puVar9 = iStack_148 + uVar14;
                    if (uStack_140 < uVar16 + 0xf) {
                        func_0x0001980ec180(puStack_110 + (uStack_108 & 0xffffffff),puVar9,uVar15);
                    }
                    else {
                        puVar6 = puStack_110 + (uStack_108 & 0xffffffff);
                        do {
                            puVar8 = puVar9 + 2;
                            uVar22 = *puVar9;
                            puVar6[1] = puVar9[1];
                            *puVar6 = uVar22;
                            puVar6 = puVar6 + 2;
                            puVar9 = puVar8;
                        } while (puVar8 < iStack_148 + uVar16);
                    }
                    iVar4 = uStack_70 + uVar15;
                    iStack_7c = iStack_7c - uVar15;
                    uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar15);
                }
            }
            iVar4 = iVar4 + uVar13;
            uStack_70 = CONCAT44(uStack_70._4_4_,iVar4);
            if (uVar11 < 1) {
                uVar11 = 7;
            }
            else {
                uVar11 = uVar11 + 7;
                uVar26 = 0x1c - LZCOUNT(uVar11);
                *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar11 & 7 | (uVar26 & 0x1f) << 3;
                uVar14 = uStack_d8 & 0xffffffff;
                uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
                *(iStack_d0 + uVar14 * 4) =
                     (uVar11 >> 3 & (-1 << (uVar26 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar26 & 0x1f));
                iStack_7c = iStack_7c + -5;
                uVar11 = 0x1f;
            }
            uVar26 = uVar15 - 3;
            if (2 < uVar15) {
                uVar15 = uVar26;
                if (0xfe < uVar26) {
                    uVar15 = 0xff;
                }
                uVar20 = uStack_f8 + 1;
                *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar15;
                iVar24 = iStack_7c + -1;
                if (0xfe < uVar26) {
                    *(iStack_100 + uVar20) = uVar26;
                    uVar20 = uStack_f8 + 5;
                    iVar24 = iStack_7c + -5;
                }
                iStack_7c = iVar24;
                uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar20);
                uVar15 = 3;
            }
            uVar26 = uVar13 - 2;
            uVar20 = uVar26 - uVar11;
            if (uVar11 <= uVar26) {
                uVar26 = uVar20;
                if (0xfe < uVar20) {
                    uVar26 = 0xff;
                }
                uVar1 = uStack_f8 + 1;
                *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar26;
                iVar24 = iStack_7c + -1;
                if (0xfe < uVar20) {
                    *(iStack_100 + uVar1) = uVar20;
                    uVar1 = uStack_f8 + 5;
                    iVar24 = iStack_7c + -5;
                }
                iStack_7c = iVar24;
                uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar1);
                uVar26 = uVar11;
            }
            uVar14 = uStack_e8 & 0xffffffff;
            uVar11 = uStack_e8 + 1;
            uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar11);
            *(iStack_f0 + uVar14) = uVar15 * '@' + (uVar10 << 3) + uVar26;
            if (uVar11 <= uStack_f8) {
                uVar11 = uStack_f8;
            }
            iVar24 = iStack_7c + -1;
            if (0x3fff < uVar11) {
                iVar24 = 0;
            }
            iStack_7c = iStack_7c + -1;
            uStack_78 = CONCAT44(iVar24 + iVar4,uStack_78);
            uVar13 = uVar13 + uVar16;
            uVar16 = iVar24 + iVar4;
            goto code_r0x00019175446c;
        }
    }
    else if (((uVar23 ^ uVar14) & 0xffffffffff) == 0) {
        uVar13 = uVar12 - uVar10;
        uVar14 = 5;
        do {
            uVar11 = uVar14 + 8;
            if (uVar13 < uVar11) {
                if (uVar14 < uVar13) goto code_r0x00019175397c;
                goto code_r0x0001917540a8;
            }
            uVar18 = *(arg3 + uVar14 + uVar31);
            uVar19 = *(arg3 + uVar14 + uVar26);
            uVar14 = uVar11;
        } while (uVar18 == uVar19);
        uVar19 = uVar19 ^ uVar18;
        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar11 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x0001917540a8:
        uVar13 = uVar14;
        if (5 < uVar13) {
            uVar13 = 6;
        }
        uVar13 = *(uVar13 * 4 + 0x1917acc24);
code_r0x0001917540c4:
        uVar26 = uVar10 - uVar26;
        if (uVar26 < uVar13) goto code_r0x0001917540cc;
    }
    else if (((uVar22 ^ uVar14) & 0xffffff) == 0) {
        uVar13 = uVar12 - uVar10;
        uVar14 = 3;
        do {
            uVar11 = uVar14 + 8;
            if (uVar13 < uVar11) {
                if (uVar14 < uVar13) goto code_r0x0001917539bc;
                goto code_r0x000191753dec;
            }
            uVar18 = *(arg3 + uVar14 + uVar31);
            uVar19 = *(arg3 + uVar14 + uVar15);
            uVar14 = uVar11;
        } while (uVar18 == uVar19);
        uVar19 = uVar19 ^ uVar18;
        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar11 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
code_r0x000191753dec:
        uVar13 = uVar14;
        if (5 < uVar13) {
            uVar13 = 6;
        }
        uVar13 = *(uVar13 * 4 + 0x1917acc24);
        uVar26 = uVar15;
        goto code_r0x0001917540c4;
    }
code_r0x000191754458:
    uVar16 = uVar16 + (uVar16 - uStack_70 >> 8);
    uVar25 = uVar16;
    uVar13 = uVar16 + 1;
    uVar16 = uStack_78._4_4_;
    iVar4 = uStack_70;
code_r0x00019175446c:
    uVar31 = uVar13;
    uVar11 = uVar13 + 9;
    if (uVar16 <= uVar13 || uVar12 < uVar11) goto code_r0x00019175493c;
    goto code_r0x000191753b68;
code_r0x000191753940:
    if (*(arg3 + uVar10 + uVar14) == *(arg3 + uVar11 + uVar14)) goto code_r0x000191753958;
    uVar11 = 0xfffffffe;
code_r0x0001917539f0:
    uVar13 = uVar14;
    goto code_r0x000191753c84;
code_r0x000191753958:
    uVar14 = uVar14 + 1;
    if (uVar13 == uVar14) goto code_r0x000191753964;
    goto code_r0x000191753940;
code_r0x000191753964:
    uVar11 = 0xfffffffe;
    goto code_r0x000191753c84;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x000191753908:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar11 + uVar14)) goto code_r0x0001917540cc;
    }
    uVar14 = uVar13;
    goto code_r0x0001917540cc;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x00019175397c:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar26 + uVar14)) goto code_r0x0001917540a8;
    }
    uVar14 = uVar13;
    goto code_r0x0001917540a8;
    while (uVar14 = uVar14 + 1, uVar13 != uVar14) {
code_r0x0001917539bc:
        if (*(arg3 + uVar10 + uVar14) != *(arg3 + uVar15 + uVar14)) goto code_r0x000191753dec;
    }
    uVar14 = uVar13;
    goto code_r0x000191753dec;
    while( true ) {
        uVar31 = uVar31 + 1;
        uVar11 = uVar11 + 1;
        uVar13 = uVar13 + 1;
        if (uVar20 == uVar31) break;
code_r0x000191753a00:
        if (*(arg3 + uVar13) != *(arg3 + uVar11)) goto code_r0x0001917541a8;
    }
    uVar31 = uVar20;
    goto code_r0x0001917541a8;
    while( true ) {
        uVar31 = uVar31 + 1;
        uVar13 = uVar13 + 1;
        if (uVar1 == uVar31) break;
code_r0x000191753a40:
        if (*(arg3 + uVar13) != *(arg3 + uVar20 + uVar31)) goto code_r0x0001917543ec;
    }
    uVar31 = uVar1;
    goto code_r0x0001917543ec;
    while( true ) {
        uVar31 = uVar31 + 1;
        uVar13 = uVar13 + 1;
        if (uVar11 == uVar31) break;
code_r0x000191753ab4:
        if (*(arg3 + uVar13) != *(arg3 + uVar1 + uVar31)) goto code_r0x0001917543c8;
    }
    uVar31 = uVar11;
    goto code_r0x0001917543c8;
    while( true ) {
        uVar31 = uVar31 + 1;
        uVar13 = uVar13 + 1;
        if (uVar20 == uVar31) break;
code_r0x000191753af0:
        if (*(arg3 + uVar13) != *(arg3 + uVar11 + uVar31)) goto code_r0x0001917542d4;
    }
    uVar31 = uVar20;
    goto code_r0x0001917542d4;
    while( true ) {
        uVar14 = uVar14 + 1;
        uVar11 = uVar11 + 1;
        uVar13 = uVar13 + 1;
        if (uVar20 == uVar14) break;
code_r0x000191753a7c:
        if (*(arg3 + uVar13) != *(arg3 + uVar11)) goto code_r0x000191753860;
    }
    uVar14 = uVar20;
    goto code_r0x000191753860;
    while (uVar14 = uVar14 + 1, uVar11 != uVar14) {
code_r0x00019175448c:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar13 + uVar14)) goto code_r0x000191754598;
    }
    uVar14 = uVar11;
code_r0x000191754598:
    iVar4 = uVar14;
    if (iVar4 != 0) {
        uVar13 = 0;
        goto code_r0x0001917545a0;
    }
code_r0x000191754610:
    uVar14 = *(arg3 + uVar31);
    uVar19 = uVar14 * 0x5d97cb4c1db10000 >> (uVar30 & 0x3f);
    uVar11 = *(uVar7 + uVar19 * 4);
    uVar13 = uVar25 + 1;
    uVar25 = uVar13;
    if (uVar13 < uVar16) {
        do {
            *(uVar28 + (*(arg3 + uVar25) * 0x5d97cb4c1db10000 >> (uVar30 & 0x3f)) * 4) = uVar25;
            uVar25 = uVar25 + 1;
        } while (uVar16 != uVar25);
        uVar25 = uVar31;
    }
    uVar18 = *(arg3 + uVar11);
    *(uVar7 + uVar19 * 4) = uVar16;
    if (((uVar18 ^ uVar14) & 0xffffffffffff) == 0) {
        uVar13 = uVar16 - uVar11;
        uVar10 = uVar12 - uVar16;
        uVar14 = 6;
        do {
            uVar15 = uVar14 + 8;
            if (uVar10 < uVar15) {
                if (uVar14 < uVar10) goto code_r0x0001917544c4;
                goto code_r0x0001917546bc;
            }
            uVar18 = *(arg3 + uVar14 + uVar31);
            uVar19 = *(arg3 + uVar14 + uVar11);
            uVar14 = uVar15;
        } while (uVar18 == uVar19);
        uVar19 = uVar19 ^ uVar18;
        uVar14 = (uVar19 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar19 & 0x5555555555555555) << 1;
        uVar14 = (uVar14 & 0xcccccccccccccccc) >> 2 | (uVar14 & 0x3333333333333333) << 2;
        uVar14 = (uVar14 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar14 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar14 = (uVar14 & 0xff00ff00ff00ff00) >> 8 | (uVar14 & 0xff00ff00ff00ff) << 8;
        uVar14 = (uVar14 & 0xffff0000ffff0000) >> 0x10 | (uVar14 & 0xffff0000ffff) << 0x10;
        uVar14 = (uVar15 + (LZCOUNT(uVar14 >> 0x20 | uVar14 << 0x20) >> 3)) - 8;
        goto code_r0x0001917546bc;
    }
code_r0x000191754664:
    uVar16 = uVar16 + (uVar16 - uStack_70 >> 8);
    uVar25 = uVar16;
    uVar16 = uVar16 + 1;
    uVar13 = uStack_78._4_4_;
    uVar14 = uStack_70;
code_r0x00019175492c:
    uVar31 = uVar16;
    uVar11 = uVar16 + 9;
    iVar4 = uVar14;
    if (uVar13 <= uVar16 || uVar12 < uVar11) goto code_r0x00019175493c;
    goto code_r0x00019175453c;
    while (uVar14 = uVar14 + 1, uVar10 != uVar14) {
code_r0x0001917544c4:
        if (*(arg3 + uVar16 + uVar14) != *(arg3 + uVar11 + uVar14)) goto code_r0x0001917546bc;
    }
    uVar14 = uVar10;
code_r0x0001917546bc:
    iVar4 = uVar14;
    if (iVar4 != 0) {
        if (((uVar13 + 8 <= uVar16) && (uVar11 = uVar16 - uStack_70, 0 < uVar11)) &&
           (uVar14 = *((arg3 - uVar13) + (uVar16 - 8)) ^ *(arg3 + (uVar16 - 8)), uVar14 >> 0x38 == 0)) {
            uVar10 = LZCOUNT(uVar14 | 1) >> 3;
            if (uVar11 <= uVar10) {
                uVar10 = uVar11;
            }
            uVar16 = uVar16 - uVar10;
            iVar4 = uVar10 + iVar4;
            if (iVar4 == 0) goto code_r0x000191754664;
        }
code_r0x0001917545a0:
        uVar11 = 4;
        if (uVar13 < 1) {
            uVar11 = -uVar13;
        }
        uStack_a8 = uVar13;
        uVar17 = *(auStack_c8 + (uVar11 + 4) * 4);
        iVar21 = uVar11 * 4;
        uVar22 = *(auStack_c8 + iVar21);
        *(auStack_c0 + iVar21 + 4) = *(auStack_c0 + iVar21);
        *(auStack_c8 + iVar21 + 4) = uVar22;
        uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar17);
        uVar14 = uStack_70 & 0xffffffff;
        uVar10 = uVar16 - uStack_70;
        iVar24 = uStack_70;
        if (uVar10 != 0) {
            if (uVar10 == 1) {
                iVar24 = uStack_70 + 1;
                uStack_70 = CONCAT44(uStack_70._4_4_,iVar24);
                uVar31 = uStack_108 & 0xffffffff;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + 1);
                puStack_110[uVar31] = *(iStack_148 + uVar14);
                iStack_7c = iStack_7c + -1;
            }
            else {
                puVar9 = iStack_148 + uVar14;
                if (uStack_140 < uVar16 + 0xf) {
                    func_0x0001980ec180(puStack_110 + (uStack_108 & 0xffffffff),puVar9,uVar10);
                }
                else {
                    puVar6 = puStack_110 + (uStack_108 & 0xffffffff);
                    do {
                        puVar8 = puVar9 + 2;
                        uVar22 = *puVar9;
                        puVar6[1] = puVar9[1];
                        *puVar6 = uVar22;
                        puVar6 = puVar6 + 2;
                        puVar9 = puVar8;
                    } while (puVar8 < iStack_148 + uVar16);
                }
                iVar24 = uStack_70 + uVar10;
                iStack_7c = iStack_7c - uVar10;
                uStack_108 = CONCAT44(uStack_108._4_4_,uStack_108 + uVar10);
            }
        }
        uVar15 = iVar24 + iVar4;
        uStack_70 = CONCAT44(uStack_70._4_4_,uVar15);
        if (uVar13 < 1) {
            uVar13 = 7;
        }
        else {
            uVar13 = uVar13 + 7;
            uVar26 = 0x1c - LZCOUNT(uVar13);
            *(iStack_e0 + (uStack_d8 & 0xffffffff)) = uVar13 & 7 | (uVar26 & 0x1f) << 3;
            uVar14 = uStack_d8 & 0xffffffff;
            uStack_d8 = CONCAT44(uStack_d8._4_4_,uStack_d8 + 1);
            *(iStack_d0 + uVar14 * 4) = (uVar13 >> 3 & (-1 << (uVar26 & 0x1f) ^ 0xffffffffU)) + (1 << (uVar26 & 0x1f));
            iStack_7c = iStack_7c + -5;
            uVar13 = 0x1f;
        }
        uVar26 = uVar10 - 3;
        if (2 < uVar10) {
            uVar10 = uVar26;
            if (0xfe < uVar26) {
                uVar10 = 0xff;
            }
            uVar20 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar10;
            iVar24 = iStack_7c + -1;
            if (0xfe < uVar26) {
                *(iStack_100 + uVar20) = uVar26;
                uVar20 = uStack_f8 + 5;
                iVar24 = iStack_7c + -5;
            }
            iStack_7c = iVar24;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar20);
            uVar10 = 3;
        }
        uVar26 = iVar4 - 2;
        uVar20 = uVar26 - uVar13;
        if (uVar13 <= uVar26) {
            uVar26 = uVar20;
            if (0xfe < uVar20) {
                uVar26 = 0xff;
            }
            uVar1 = uStack_f8 + 1;
            *(iStack_100 + (uStack_f8 & 0xffffffff)) = uVar26;
            iVar24 = iStack_7c + -1;
            if (0xfe < uVar20) {
                *(iStack_100 + uVar1) = uVar20;
                uVar1 = uStack_f8 + 5;
                iVar24 = iStack_7c + -5;
            }
            iStack_7c = iVar24;
            uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar1);
            uVar26 = uVar13;
        }
        uVar14 = uStack_e8 & 0xffffffff;
        uVar13 = uStack_e8 + 1;
        uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar13);
        *(iStack_f0 + uVar14) = uVar10 * '@' + (uVar11 << 3) + uVar26;
        if (uVar13 <= uStack_f8) {
            uVar13 = uStack_f8;
        }
        iVar24 = iStack_7c + -1;
        if (0x3fff < uVar13) {
            iVar24 = 0;
        }
        iStack_7c = iStack_7c + -1;
        uStack_78 = CONCAT44(iVar24 + uVar15,uStack_78);
        uVar16 = iVar4 + uVar16;
        uVar13 = iVar24 + uVar15;
        uVar14 = uVar15;
        goto code_r0x00019175492c;
    }
    goto code_r0x000191754664;
}

