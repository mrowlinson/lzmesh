
int64_t sym._HuffmanBufferDecodeIO(int64_t arg1,int64_t arg2,int64_t arg3,int64_t arg4,int64_t arg5,int64_t arg6)

{
    ulong *puVar1;
    uint32_t uVar2;
    ulong *puVar3;
    uint8_t uVar4;
    int iVar5;
    int iVar6;
    uint32_t uVar7;
    int64_t iVar8;
    uint64_t uVar9;
    uint32_t uVar10;
    uint32_t uVar11;
    uint64_t uVar12;
    char cVar13;
    char cVar14;
    char cVar15;
    uint8_t auStack_73 [11];
    int64_t iStack_68;
    
    iStack_68 = *_reloc.__stack_chk_guard;
    if (*(arg2 + 8) <= arg6 * 8) {
        iVar8 = 0;
        uVar2 = *(arg2 + 8) + LZCOUNT(*arg2);
        *(arg2 + 8) = uVar2;
        uVar9 = *(arg5 + (uVar2 >> 3)) >> (uVar2 & 7) | 0x8000000000000000;
        do {
            uVar4 = uVar9;
            uVar9 = uVar9 >> 3;
            auStack_73[iVar8] = uVar4 & 7;
            iVar8 = iVar8 + 1;
        } while (iVar8 != 0xb);
        *arg2 = uVar9;
        if (uVar2 <= arg6 * 8) {
            uVar2 = uVar2 + LZCOUNT(uVar9);
            uVar9 = *(arg5 + (uVar2 >> 3));
            *(arg2 + 8) = uVar2;
            uVar9 = uVar9 >> (uVar2 & 7);
            *arg2 = uVar9 >> 0x20 | 0x80000000;
            iVar6 = uVar9;
            if (iVar6 != 0) {
                cVar13 = POPCOUNT(uVar9 >> 8);
                cVar14 = POPCOUNT(uVar9 >> 0x10);
                cVar15 = POPCOUNT(uVar9 >> 0x18);
                puVar1 = arg1 + 0x810;
                puVar3 = puVar1;
                if (iVar6 != -1) {
                    puVar3 = arg1 + 0x910;
                }
                iVar5 = sym._HuffmanBufferDecodeWithLengths
                                  (arg1,arg2,puVar3,
                                   CONCAT41(CONCAT13(cVar15,CONCAT12(cVar14,CONCAT11(cVar13,POPCOUNT(uVar9)))) >> 8,
                                            POPCOUNT(uVar9) + cVar13 + cVar14 + cVar15) << 3,arg5,arg6,auStack_73,
                                   0xb);
                if ((iVar6 == -1) || (iVar5 < 0)) {
                    if (iVar5 != 0) goto code_r0x0001fa38;
                }
                else {
                    uVar12 = 0;
                    iVar6 = 0;
                    *(arg1 + 0x8f8) = 0;
                    *(arg1 + 0x8f0) = 0;
                    *(arg1 + 0x908) = 0;
                    *(arg1 + 0x900) = 0;
                    *(arg1 + 0x8d8) = 0;
                    *(arg1 + 0x8d0) = 0;
                    *(arg1 + 0x8e8) = 0;
                    *(arg1 + 0x8e0) = 0;
                    *(arg1 + 0x8b8) = 0;
                    *(arg1 + 0x8b0) = 0;
                    *(arg1 + 0x8c8) = 0;
                    *(arg1 + 0x8c0) = 0;
                    *(arg1 + 0x898) = 0;
                    *(arg1 + 0x890) = 0;
                    *(arg1 + 0x8a8) = 0;
                    *(arg1 + 0x8a0) = 0;
                    *(arg1 + 0x878) = 0;
                    *(arg1 + 0x870) = 0;
                    *(arg1 + 0x888) = 0;
                    *(arg1 + 0x880) = 0;
                    *(arg1 + 0x858) = 0;
                    *(arg1 + 0x850) = 0;
                    *(arg1 + 0x868) = 0;
                    *(arg1 + 0x860) = 0;
                    *(arg1 + 0x838) = 0;
                    *(arg1 + 0x830) = 0;
                    *(arg1 + 0x848) = 0;
                    *(arg1 + 0x840) = 0;
                    *(arg1 + 0x818) = 0;
                    *puVar1 = 0;
                    *(arg1 + 0x828) = 0;
                    *(arg1 + 0x820) = 0;
                    do {
                        uVar11 = uVar9;
                        uVar2 = (uVar11 & 0xaaaaaaaa) >> 1 | (uVar11 & 0x55555555) << 1;
                        uVar2 = (uVar2 & 0xcccccccc) >> 2 | (uVar2 & 0x33333333) << 2;
                        uVar2 = (uVar2 & 0xf0f0f0f0) >> 4 | (uVar2 & 0xf0f0f0f) << 4;
                        uVar2 = (uVar2 & 0xff00ff00) >> 8 | (uVar2 & 0xff00ff) << 8;
                        uVar7 = LZCOUNT(uVar2 >> 0x10 | uVar2 << 0x10);
                        uVar11 = uVar11 >> (uVar7 & 0x1f);
                        uVar2 = ~uVar11;
                        uVar2 = (uVar2 & 0xaaaaaaaa) >> 1 | (uVar2 & 0x55555555) << 1;
                        uVar2 = (uVar2 & 0xcccccccc) >> 2 | (uVar2 & 0x33333333) << 2;
                        uVar2 = (uVar2 & 0xf0f0f0f0) >> 4 | (uVar2 & 0xf0f0f0f) << 4;
                        uVar2 = (uVar2 & 0xff00ff00) >> 8 | (uVar2 & 0xff00ff) << 8;
                        uVar10 = LZCOUNT(uVar2 >> 0x10 | uVar2 << 0x10);
                        uVar11 = uVar11 >> (uVar10 & 0x1f);
                        uVar9 = uVar11;
                        uVar2 = iVar6 + uVar7 * 8;
                        sym.imp.memcpy(puVar1 + uVar2,arg1 + 0x910 + uVar12,uVar10 << 3);
                        uVar12 = uVar12 + uVar10 * 8;
                        iVar6 = uVar2 + uVar10 * 8;
                    } while (uVar11 != 0);
                }
                iVar6 = sym._HuffmanBufferDecodeWithLengths(arg1,arg2,arg3,arg4,arg5,arg6,puVar1,0x100);
                if (iVar6 == 0) goto code_r0x0001fa3c;
            }
        }
    }
code_r0x0001fa38:
    arg4 = 0;
code_r0x0001fa3c:
    if (*_reloc.__stack_chk_guard != iStack_68) {
    //WARNING: Subroutine does not return
        sym.imp.__stack_chk_fail();
    }
    return arg4;
}

