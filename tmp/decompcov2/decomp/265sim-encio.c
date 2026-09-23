
ulong sym._HuffmanBufferEncodeIO(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5)

{
    uint8_t *puVar1;
    uint8_t uVar2;
    uint32_t uVar3;
    bool bVar4;
    int iVar5;
    ulong uVar6;
    int64_t iVar7;
    uint64_t uVar8;
    uint32_t uVar9;
    uint8_t *puVar10;
    int64_t iVar11;
    int *piVar12;
    int iVar13;
    uint64_t uVar14;
    uint32_t uVar15;
    int iVar16;
    ulong uVar17;
    ulong uVar18;
    ulong uVar19;
    ulong uVar20;
    ulong uVar21;
    ulong uVar22;
    ulong uVar23;
    ulong uVar24;
    ulong uVar25;
    ulong uVar26;
    ulong uVar27;
    ulong uVar28;
    ulong uVar29;
    ulong uVar30;
    ulong uVar31;
    ulong uVar32;
    ulong uVar33;
    ulong uVar34;
    ulong uVar35;
    ulong uVar36;
    ulong uVar37;
    ulong uVar38;
    ulong uVar39;
    uint8_t auStack_80 [16];
    uchar var_bp_70h [7];
    int32_t var_69h;
    
    _var_bp_70h = *_reloc.__stack_chk_guard;
    iVar11 = arg1 + 0x200;
    sym._CountsCreateWithBuffer(iVar11,arg4,arg5,0x100);
    iVar13 = arg5;
    if (*(iVar11 + *arg4 * 4) == iVar13) {
        uVar6 = 1;
    }
    else {
        if (iVar13 + 0x49U < iVar13 << 3) {
            sym._HuffmanCreateTreeWithCounts(arg1,arg1,0x100,10,arg5);
            iVar7 = 0;
            iVar16 = 0;
            uVar22 = *(arg2 + 0x88);
            uVar6 = *(arg2 + 0x80);
            uVar34 = *(arg2 + 0x98);
            uVar28 = *(arg2 + 0x90);
            uVar23 = *(arg2 + 0xa8);
            uVar17 = *(arg2 + 0xa0);
            uVar35 = *(arg2 + 0xb8);
            uVar29 = *(arg2 + 0xb0);
            uVar24 = *(arg2 + 0x48);
            uVar18 = *(arg2 + 0x40);
            uVar36 = *(arg2 + 0x58);
            uVar30 = *(arg2 + 0x50);
            uVar25 = *(arg2 + 0x68);
            uVar19 = *(arg2 + 0x60);
            uVar37 = *(arg2 + 0x78);
            uVar31 = *(arg2 + 0x70);
            uVar26 = *(arg2 + 8);
            uVar20 = *arg2;
            uVar38 = *(arg2 + 0x18);
            uVar32 = *(arg2 + 0x10);
            uVar27 = *(arg2 + 0x28);
            uVar21 = *(arg2 + 0x20);
            uVar39 = *(arg2 + 0x38);
            uVar33 = *(arg2 + 0x30);
            do {
                iVar16 = *(arg2 + iVar7 + 8) + iVar16 + *(arg2 + iVar7 + 0xc) * -8;
                iVar7 = iVar7 + 0x18;
            } while (iVar7 != 0xc0);
            uVar8 = 0;
            uVar15 = 0;
            uVar14 = 0;
            puVar1 = arg1 + 0x100;
            uVar9 = 1;
            do {
                if (*(arg1 + uVar8) != 0) {
                    *(puVar1 + uVar14) = *(arg1 + uVar8);
                    uVar14 = uVar14 + 8;
                    uVar15 = uVar15 | uVar9;
                }
                uVar9 = uVar9 << 1;
                bVar4 = uVar8 < 0xf8;
                uVar8 = uVar8 + 8;
            } while (bVar4);
            if (uVar15 != 0) {
                sym._CountsCreateWithBuffer(iVar11,puVar1,uVar14,0xb);
                uVar2 = *puVar1;
                if (*(iVar11 + uVar2 * 4) == uVar14) {
                    auStack_80[0] = 0;
                    auStack_80[1] = 0;
                    auStack_80[2] = 0;
                    auStack_80[3] = 0;
                    auStack_80[4] = 0;
                    auStack_80[5] = 0;
                    auStack_80[6] = 0;
                    auStack_80[7] = 0;
                    auStack_80[8] = 0;
                    auStack_80[9] = 0;
                    auStack_80[10] = 0;
                    puVar10 = auStack_80;
                    puVar10[uVar2] = 1;
                    if (uVar2 == 0) {
                        puVar10 = auStack_80 + 1;
                    }
                    *puVar10 = 1;
                }
                else {
                    sym._HuffmanCreateTreeWithCounts(arg1,auStack_80,0xb,5,uVar14);
                }
                iVar11 = 0;
                uVar9 = *(arg2 + 8);
                do {
                    uVar3 = uVar9;
                    *(arg3 + (uVar3 >> 3)) =
                         (auStack_80[iVar11] << (uVar3 & 7)) +
                         (*(arg3 + (uVar3 >> 3)) & (-1 << (uVar3 & 7) ^ 0xffffffffU));
                    uVar9 = uVar3 + 3;
                    iVar11 = iVar11 + 1;
                } while (iVar11 != 0xb);
                *(arg3 + (uVar9 >> 3)) =
                     (uVar15 << (uVar9 & 7)) + (*(arg3 + (uVar9 >> 3)) & (-1 << (uVar9 & 7) ^ 0xffffffffU));
                *(arg2 + 8) = uVar3 + 0x23;
                iVar5 = sym._HuffmanBufferEncodeWithLenghts(arg1,arg2,arg3,puVar1,uVar14,auStack_80,0xb);
                if ((iVar5 == 0) &&
                   (iVar5 = sym._HuffmanBufferEncodeWithLenghts(arg1,arg2,arg3,arg4,arg5,arg1,0x100), iVar5 == 0)
                   ) {
                    iVar5 = 0;
                    piVar12 = arg2 + 0xc;
                    iVar11 = 8;
                    do {
                        iVar5 = piVar12[-1] + iVar5 + *piVar12 * -8;
                        piVar12 = piVar12 + 6;
                        iVar11 = iVar11 + -1;
                    } while (iVar11 != 0);
                    if (iVar5 - iVar16 < iVar13 << 3) {
                        uVar6 = 0;
                        goto code_r0x0001e644;
                    }
                }
            }
            *(arg2 + 0x88) = uVar22;
            *(arg2 + 0x80) = uVar6;
            *(arg2 + 0x98) = uVar34;
            *(arg2 + 0x90) = uVar28;
            *(arg2 + 0xa8) = uVar23;
            *(arg2 + 0xa0) = uVar17;
            *(arg2 + 0xb8) = uVar35;
            *(arg2 + 0xb0) = uVar29;
            *(arg2 + 0x48) = uVar24;
            *(arg2 + 0x40) = uVar18;
            *(arg2 + 0x58) = uVar36;
            *(arg2 + 0x50) = uVar30;
            *(arg2 + 0x68) = uVar25;
            *(arg2 + 0x60) = uVar19;
            *(arg2 + 0x78) = uVar37;
            *(arg2 + 0x70) = uVar31;
            *(arg2 + 8) = uVar26;
            *arg2 = uVar20;
            *(arg2 + 0x18) = uVar38;
            *(arg2 + 0x10) = uVar32;
            *(arg2 + 0x28) = uVar27;
            *(arg2 + 0x20) = uVar21;
            *(arg2 + 0x38) = uVar39;
            *(arg2 + 0x30) = uVar33;
        }
        uVar6 = 0xffffffff;
    }
code_r0x0001e644:
    if (*_reloc.__stack_chk_guard == _var_bp_70h) {
        return uVar6;
    }
    //WARNING: Subroutine does not return
    sym.imp.__stack_chk_fail();
}

