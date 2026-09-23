
void sym._HuffmanCreateTreeWithCounts(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5)

{
    int64_t iVar1;
    int64_t iVar2;
    uint16_t *puVar3;
    ulong *puVar4;
    uint32_t uVar5;
    uint32_t uVar6;
    uint8_t uVar7;
    uint16_t uVar8;
    bool bVar9;
    bool bVar10;
    char cVar11;
    uint64_t uVar12;
    uint32_t uVar13;
    int iVar14;
    int64_t iVar15;
    code *pcVar16;
    uint16_t *puVar17;
    int iVar18;
    uint64_t uVar19;
    int64_t iVar20;
    uint64_t uVar21;
    uint32_t uVar22;
    uint32_t uVar23;
    uint32_t uVar24;
    code *pcVar25;
    uint32_t uVar26;
    uint32_t uVar27;
    uint64_t uVar28;
    
    uVar12 = 0;
    uVar26 = 0;
    uVar28 = 0;
    iVar1 = arg1 + 0x200;
    puVar3 = arg1 + 0x1200;
    do {
        puVar3[uVar28] = uVar12;
        uVar24 = *(iVar1 + uVar12 * 4);
        uVar27 = uVar28;
        if (uVar24 != 0) {
            uVar27 = uVar27 + 1;
        }
        uVar28 = uVar27;
        uVar26 = uVar24 | uVar26;
        uVar12 = uVar12 + 1;
    } while ((arg3 & 0xffffffffU) != uVar12);
    iVar2 = arg1 + 0x600;
    if (uVar27 != 1) {
        *(arg1 + 0x16f8) = 0;
        *(arg1 + 0x16f0) = 0;
        pcVar25 = sym._lzvn_decode_buffer + arg1;
        *(arg1 + 0x16e8) = 0;
        *(arg1 + 0x16e0) = 0;
        puVar4 = arg1 + 0x1600;
        *(arg1 + 0x16d8) = 0;
        *(arg1 + 0x16d0) = 0;
        *(arg1 + 0x16c8) = 0;
        *(arg1 + 0x16c0) = 0;
        *(arg1 + 0x16b8) = 0;
        *(arg1 + 0x16b0) = 0;
        *(arg1 + 0x16a8) = 0;
        *(arg1 + 0x16a0) = 0;
        *(arg1 + 0x1698) = 0;
        *(arg1 + 0x1690) = 0;
        *(arg1 + 0x1688) = 0;
        *(arg1 + 0x1680) = 0;
        *(arg1 + 0x1678) = 0;
        *(arg1 + 0x1670) = 0;
        *(arg1 + 0x1668) = 0;
        *(arg1 + 0x1660) = 0;
        *(arg1 + 0x1658) = 0;
        *(arg1 + 0x1650) = 0;
        *(arg1 + 0x1648) = 0;
        *(arg1 + 0x1640) = 0;
        *(arg1 + 0x1638) = 0;
        *(arg1 + 0x1630) = 0;
        *(arg1 + 0x1628) = 0;
        *(arg1 + 0x1620) = 0;
        *(arg1 + 0x1618) = 0;
        *(arg1 + 0x1610) = 0;
        *(arg1 + 0x1608) = 0;
        *(arg1 + 0x1600) = 0;
        iVar20 = arg1 + 0x1601;
        *(arg1 + 0x1700) = 0;
        if (uVar27 != 0) {
            uVar12 = uVar28;
            puVar17 = puVar3;
            do {
                uVar19 = *(iVar1 + *puVar17 * 4);
                *(iVar20 + uVar19) = *(iVar20 + uVar19) + '\x01';
                uVar12 = uVar12 - 1;
                puVar17 = puVar17 + 1;
            } while (uVar12 != 0);
        }
        cVar11 = '\0';
        iVar15 = 0;
        do {
            cVar11 = *(arg1 + 0x1601 + iVar15) + cVar11;
            *(arg1 + 0x1601 + iVar15) = cVar11;
            iVar15 = iVar15 + 1;
        } while (iVar15 != 0x100);
        iVar18 = uVar27 << 1;
        sym.imp.memcpy(pcVar25,puVar3);
        if (uVar27 == 0) {
            if (uVar26 < 0x100) goto code_r0x0001ec7c;
            *(arg1 + 0x1700) = 0;
            *(arg1 + 0x16e8) = 0;
            *(arg1 + 0x16e0) = 0;
            *(arg1 + 0x16f8) = 0;
            *(arg1 + 0x16f0) = 0;
            *(arg1 + 0x16c8) = 0;
            *(arg1 + 0x16c0) = 0;
            *(arg1 + 0x16d8) = 0;
            *(arg1 + 0x16d0) = 0;
            *(arg1 + 0x16a8) = 0;
            *(arg1 + 0x16a0) = 0;
            *(arg1 + 0x16b8) = 0;
            *(arg1 + 0x16b0) = 0;
            *(arg1 + 0x1688) = 0;
            *(arg1 + 0x1680) = 0;
            *(arg1 + 0x1698) = 0;
            *(arg1 + 0x1690) = 0;
            *(arg1 + 0x1668) = 0;
            *(arg1 + 0x1660) = 0;
            *(arg1 + 0x1678) = 0;
            *(arg1 + 0x1670) = 0;
            *(arg1 + 0x1648) = 0;
            *(arg1 + 0x1640) = 0;
            *(arg1 + 0x1658) = 0;
            *(arg1 + 0x1650) = 0;
            *(arg1 + 0x1628) = 0;
            *(arg1 + 0x1620) = 0;
            *(arg1 + 0x1638) = 0;
            *(arg1 + 0x1630) = 0;
            *(arg1 + 0x1608) = 0;
            *puVar4 = 0;
            *(arg1 + 0x1618) = 0;
            *(arg1 + 0x1610) = 0;
        }
        else {
            uVar12 = uVar28;
            pcVar16 = pcVar25;
            do {
                uVar8 = *pcVar16;
                uVar19 = *(iVar1 + uVar8 * 4);
                uVar7 = *(puVar4 + uVar19);
                *(puVar4 + uVar19) = uVar7 + 1;
                puVar3[uVar7] = uVar8;
                uVar12 = uVar12 - 1;
                pcVar16 = pcVar16 + 2;
            } while (uVar12 != 0);
            if (uVar26 < 0x100) goto code_r0x0001ec7c;
            *(arg1 + 0x1700) = 0;
            *(arg1 + 0x16e8) = 0;
            *(arg1 + 0x16e0) = 0;
            *(arg1 + 0x16f8) = 0;
            *(arg1 + 0x16f0) = 0;
            *(arg1 + 0x16c8) = 0;
            *(arg1 + 0x16c0) = 0;
            *(arg1 + 0x16d8) = 0;
            *(arg1 + 0x16d0) = 0;
            *(arg1 + 0x16a8) = 0;
            *(arg1 + 0x16a0) = 0;
            *(arg1 + 0x16b8) = 0;
            *(arg1 + 0x16b0) = 0;
            *(arg1 + 0x1688) = 0;
            *(arg1 + 0x1680) = 0;
            *(arg1 + 0x1698) = 0;
            *(arg1 + 0x1690) = 0;
            *(arg1 + 0x1668) = 0;
            *(arg1 + 0x1660) = 0;
            *(arg1 + 0x1678) = 0;
            *(arg1 + 0x1670) = 0;
            *(arg1 + 0x1648) = 0;
            *(arg1 + 0x1640) = 0;
            *(arg1 + 0x1658) = 0;
            *(arg1 + 0x1650) = 0;
            *(arg1 + 0x1628) = 0;
            *(arg1 + 0x1620) = 0;
            *(arg1 + 0x1638) = 0;
            *(arg1 + 0x1630) = 0;
            *(arg1 + 0x1608) = 0;
            *puVar4 = 0;
            *(arg1 + 0x1618) = 0;
            *(arg1 + 0x1610) = 0;
            uVar12 = uVar28;
            puVar17 = puVar3;
            do {
                uVar19 = *(iVar1 + *puVar17 * 4 + 1);
                *(iVar20 + uVar19) = *(iVar20 + uVar19) + '\x01';
                uVar12 = uVar12 - 1;
                puVar17 = puVar17 + 1;
            } while (uVar12 != 0);
        }
        cVar11 = '\0';
        iVar15 = 0;
        do {
            cVar11 = *(arg1 + 0x1601 + iVar15) + cVar11;
            *(arg1 + 0x1601 + iVar15) = cVar11;
            iVar15 = iVar15 + 1;
        } while (iVar15 != 0x100);
        sym.imp.memcpy(pcVar25,puVar3,iVar18);
        if (uVar27 == 0) {
            if (uVar26 >> 0x10 == 0) goto code_r0x0001ec7c;
            *(arg1 + 0x1700) = 0;
            *(arg1 + 0x16e8) = 0;
            *(arg1 + 0x16e0) = 0;
            *(arg1 + 0x16f8) = 0;
            *(arg1 + 0x16f0) = 0;
            *(arg1 + 0x16c8) = 0;
            *(arg1 + 0x16c0) = 0;
            *(arg1 + 0x16d8) = 0;
            *(arg1 + 0x16d0) = 0;
            *(arg1 + 0x16a8) = 0;
            *(arg1 + 0x16a0) = 0;
            *(arg1 + 0x16b8) = 0;
            *(arg1 + 0x16b0) = 0;
            *(arg1 + 0x1688) = 0;
            *(arg1 + 0x1680) = 0;
            *(arg1 + 0x1698) = 0;
            *(arg1 + 0x1690) = 0;
            *(arg1 + 0x1668) = 0;
            *(arg1 + 0x1660) = 0;
            *(arg1 + 0x1678) = 0;
            *(arg1 + 0x1670) = 0;
            *(arg1 + 0x1648) = 0;
            *(arg1 + 0x1640) = 0;
            *(arg1 + 0x1658) = 0;
            *(arg1 + 0x1650) = 0;
            *(arg1 + 0x1628) = 0;
            *(arg1 + 0x1620) = 0;
            *(arg1 + 0x1638) = 0;
            *(arg1 + 0x1630) = 0;
            *(arg1 + 0x1608) = 0;
            *puVar4 = 0;
            *(arg1 + 0x1618) = 0;
            *(arg1 + 0x1610) = 0;
        }
        else {
            uVar12 = uVar28;
            pcVar16 = pcVar25;
            do {
                uVar8 = *pcVar16;
                uVar19 = *(iVar1 + uVar8 * 4 + 1);
                uVar7 = *(puVar4 + uVar19);
                *(puVar4 + uVar19) = uVar7 + 1;
                puVar3[uVar7] = uVar8;
                uVar12 = uVar12 - 1;
                pcVar16 = pcVar16 + 2;
            } while (uVar12 != 0);
            if (uVar26 >> 0x10 == 0) goto code_r0x0001ec7c;
            *(arg1 + 0x1700) = 0;
            *(arg1 + 0x16e8) = 0;
            *(arg1 + 0x16e0) = 0;
            *(arg1 + 0x16f8) = 0;
            *(arg1 + 0x16f0) = 0;
            *(arg1 + 0x16c8) = 0;
            *(arg1 + 0x16c0) = 0;
            *(arg1 + 0x16d8) = 0;
            *(arg1 + 0x16d0) = 0;
            *(arg1 + 0x16a8) = 0;
            *(arg1 + 0x16a0) = 0;
            *(arg1 + 0x16b8) = 0;
            *(arg1 + 0x16b0) = 0;
            *(arg1 + 0x1688) = 0;
            *(arg1 + 0x1680) = 0;
            *(arg1 + 0x1698) = 0;
            *(arg1 + 0x1690) = 0;
            *(arg1 + 0x1668) = 0;
            *(arg1 + 0x1660) = 0;
            *(arg1 + 0x1678) = 0;
            *(arg1 + 0x1670) = 0;
            *(arg1 + 0x1648) = 0;
            *(arg1 + 0x1640) = 0;
            *(arg1 + 0x1658) = 0;
            *(arg1 + 0x1650) = 0;
            *(arg1 + 0x1628) = 0;
            *(arg1 + 0x1620) = 0;
            *(arg1 + 0x1638) = 0;
            *(arg1 + 0x1630) = 0;
            *(arg1 + 0x1608) = 0;
            *puVar4 = 0;
            *(arg1 + 0x1618) = 0;
            *(arg1 + 0x1610) = 0;
            uVar12 = uVar28;
            puVar17 = puVar3;
            do {
                uVar19 = *(iVar1 + *puVar17 * 4 + 2);
                *(iVar20 + uVar19) = *(iVar20 + uVar19) + '\x01';
                uVar12 = uVar12 - 1;
                puVar17 = puVar17 + 1;
            } while (uVar12 != 0);
        }
        cVar11 = '\0';
        iVar15 = 0;
        do {
            cVar11 = *(arg1 + 0x1601 + iVar15) + cVar11;
            *(arg1 + 0x1601 + iVar15) = cVar11;
            iVar15 = iVar15 + 1;
        } while (iVar15 != 0x100);
        sym.imp.memcpy(pcVar25,puVar3,iVar18);
        if (uVar27 == 0) {
            if (uVar26 >> 0x18 == 0) goto code_r0x0001ec7c;
            *(arg1 + 0x1700) = 0;
            *(arg1 + 0x16e8) = 0;
            *(arg1 + 0x16e0) = 0;
            *(arg1 + 0x16f8) = 0;
            *(arg1 + 0x16f0) = 0;
            *(arg1 + 0x16c8) = 0;
            *(arg1 + 0x16c0) = 0;
            *(arg1 + 0x16d8) = 0;
            *(arg1 + 0x16d0) = 0;
            *(arg1 + 0x16a8) = 0;
            *(arg1 + 0x16a0) = 0;
            *(arg1 + 0x16b8) = 0;
            *(arg1 + 0x16b0) = 0;
            *(arg1 + 0x1688) = 0;
            *(arg1 + 0x1680) = 0;
            *(arg1 + 0x1698) = 0;
            *(arg1 + 0x1690) = 0;
            *(arg1 + 0x1668) = 0;
            *(arg1 + 0x1660) = 0;
            *(arg1 + 0x1678) = 0;
            *(arg1 + 0x1670) = 0;
            *(arg1 + 0x1648) = 0;
            *(arg1 + 0x1640) = 0;
            *(arg1 + 0x1658) = 0;
            *(arg1 + 0x1650) = 0;
            *(arg1 + 0x1628) = 0;
            *(arg1 + 0x1620) = 0;
            *(arg1 + 0x1638) = 0;
            *(arg1 + 0x1630) = 0;
            *(arg1 + 0x1608) = 0;
            *puVar4 = 0;
            *(arg1 + 0x1618) = 0;
            *(arg1 + 0x1610) = 0;
        }
        else {
            uVar12 = uVar28;
            pcVar16 = pcVar25;
            do {
                uVar8 = *pcVar16;
                uVar19 = *(iVar1 + uVar8 * 4 + 2);
                uVar7 = *(puVar4 + uVar19);
                *(puVar4 + uVar19) = uVar7 + 1;
                puVar3[uVar7] = uVar8;
                uVar12 = uVar12 - 1;
                pcVar16 = pcVar16 + 2;
            } while (uVar12 != 0);
            if (uVar26 >> 0x18 == 0) goto code_r0x0001ec7c;
            *(arg1 + 0x1700) = 0;
            *(arg1 + 0x16e8) = 0;
            *(arg1 + 0x16e0) = 0;
            *(arg1 + 0x16f8) = 0;
            *(arg1 + 0x16f0) = 0;
            *(arg1 + 0x16c8) = 0;
            *(arg1 + 0x16c0) = 0;
            *(arg1 + 0x16d8) = 0;
            *(arg1 + 0x16d0) = 0;
            *(arg1 + 0x16a8) = 0;
            *(arg1 + 0x16a0) = 0;
            *(arg1 + 0x16b8) = 0;
            *(arg1 + 0x16b0) = 0;
            *(arg1 + 0x1688) = 0;
            *(arg1 + 0x1680) = 0;
            *(arg1 + 0x1698) = 0;
            *(arg1 + 0x1690) = 0;
            *(arg1 + 0x1668) = 0;
            *(arg1 + 0x1660) = 0;
            *(arg1 + 0x1678) = 0;
            *(arg1 + 0x1670) = 0;
            *(arg1 + 0x1648) = 0;
            *(arg1 + 0x1640) = 0;
            *(arg1 + 0x1658) = 0;
            *(arg1 + 0x1650) = 0;
            *(arg1 + 0x1628) = 0;
            *(arg1 + 0x1620) = 0;
            *(arg1 + 0x1638) = 0;
            *(arg1 + 0x1630) = 0;
            *(arg1 + 0x1608) = 0;
            *puVar4 = 0;
            *(arg1 + 0x1618) = 0;
            *(arg1 + 0x1610) = 0;
            uVar12 = uVar28;
            puVar17 = puVar3;
            do {
                uVar19 = *(iVar1 + *puVar17 * 4 + 3);
                *(iVar20 + uVar19) = *(iVar20 + uVar19) + '\x01';
                uVar12 = uVar12 - 1;
                puVar17 = puVar17 + 1;
            } while (uVar12 != 0);
        }
        cVar11 = '\0';
        iVar20 = 0;
        do {
            cVar11 = *(arg1 + 0x1601 + iVar20) + cVar11;
            *(arg1 + 0x1601 + iVar20) = cVar11;
            iVar20 = iVar20 + 1;
        } while (iVar20 != 0x100);
        sym.imp.memcpy(pcVar25,puVar3,iVar18);
        if (uVar27 != 0) {
            uVar12 = uVar28;
            do {
                uVar8 = *pcVar25;
                uVar19 = *(iVar1 + uVar8 * 4 + 3);
                uVar7 = *(puVar4 + uVar19);
                *(puVar4 + uVar19) = uVar7 + 1;
                puVar3[uVar7] = uVar8;
                uVar12 = uVar12 - 1;
                pcVar25 = pcVar25 + 2;
            } while (uVar12 != 0);
        }
    }
code_r0x0001ec7c:
    iVar20 = arg1 + 0xe00;
    puVar3[uVar27] = 0x1ff;
    *(arg1 + 0x9fc) = 0xffffffff;
    uVar26 = 0x22 - LZCOUNT(uVar27);
    if (arg4 <= uVar26) {
        uVar26 = arg4;
    }
    uVar24 = (arg5 >> (uVar26 & 0x1f)) + 1;
    do {
        if (uVar27 == 0) {
            uVar19 = 0x100;
            uVar12 = 0x100;
        }
        else {
            uVar12 = uVar28;
            puVar17 = puVar3;
            do {
                if (uVar24 <= *(iVar1 + *puVar17 * 4)) break;
                *(iVar1 + *puVar17 * 4) = uVar24;
                uVar12 = uVar12 - 1;
                puVar17 = puVar17 + 1;
            } while (uVar12 != 0);
            uVar21 = 0;
            uVar12 = 0x100;
            uVar19 = 0x100;
            do {
                *(iVar1 + uVar19 * 4) = 0xffffffff;
                uVar13 = uVar12;
                uVar23 = uVar21;
                if (*(iVar1 + uVar12 * 4) < *(iVar1 + puVar3[uVar21] * 4)) {
                    uVar5 = uVar13 + 1;
                    uVar22 = uVar13;
                }
                else {
                    uVar22 = puVar3[uVar21];
                    uVar23 = uVar23 + 1;
                    uVar5 = uVar13;
                }
                uVar13 = *(iVar1 + puVar3[uVar23] * 4);
                uVar6 = *(iVar1 + uVar5 * 4);
                bVar9 = uVar6 <= uVar13;
                bVar10 = uVar13 == uVar6;
                uVar13 = uVar5;
                if (!bVar9 || bVar10) {
                    uVar13 = puVar3[uVar23];
                }
                if (bVar9 && !bVar10) {
                    uVar5 = uVar5 + 1;
                }
                uVar12 = uVar5;
                *(iVar1 + uVar19 * 4) = *(iVar1 + uVar13 * 4) + *(iVar1 + uVar22 * 4);
                if (!bVar9 || bVar10) {
                    uVar23 = uVar23 + 1;
                }
                uVar21 = uVar23;
                *(iVar2 + uVar19 * 4) = uVar22 + uVar13 * 0x10000;
                uVar19 = uVar19 + 1;
            } while (uVar23 < uVar27);
        }
        if (uVar12 + 2U <= uVar19) {
            iVar18 = uVar12 * 0x10001 + 1;
            do {
                *(iVar2 + uVar19 * 4) = iVar18;
                uVar23 = uVar19 + 1;
                uVar19 = uVar23;
                iVar14 = uVar12;
                uVar12 = iVar14 + 2;
                iVar18 = iVar18 + 0x20002;
            } while (iVar14 + 4U <= uVar23);
        }
        sym.imp.bzero(iVar20);
        *(iVar20 + uVar12) = 0;
        uVar23 = uVar12;
        while( true ) {
            if (uVar23 < 0x100) {
    //WARNING: Could not recover jumptable at 0x0005b0dc. Too many branches
    //WARNING: Treating indirect jump as call
                (*_reloc.memcpy)(arg2,iVar20,arg3 & 0xffffffffU);
                return;
            }
            if (uVar26 <= *(iVar20 + uVar12)) break;
            puVar17 = iVar2 + uVar12 * 4;
            cVar11 = *(iVar20 + uVar12) + 1;
            *(iVar20 + *puVar17) = cVar11;
            *(iVar20 + puVar17[1]) = cVar11;
            uVar23 = uVar12 - 1;
            uVar12 = uVar23;
        }
        uVar24 = uVar24 << 1;
    } while( true );
}

