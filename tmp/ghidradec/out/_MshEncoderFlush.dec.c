// _MshEncoderFlush @25d2a2dc0

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void _MshEncoderFlush(long *param_1,uint param_2)

{
  ushort *puVar1;
  undefined1 *puVar2;
  undefined1 uVar3;
  ushort uVar4;
  short sVar5;
  short sVar6;
  short sVar7;
  undefined8 uVar8;
  undefined8 *puVar9;
  undefined8 *puVar10;
  uint uVar12;
  uint uVar13;
  uint uVar14;
  uint uVar15;
  uint uVar16;
  uint uVar17;
  char cVar18;
  uint uVar19;
  long lVar20;
  uint *puVar21;
  uint uVar22;
  ulong uVar23;
  long lVar24;
  uint *puVar25;
  uint uVar26;
  uint uVar27;
  uint uVar28;
  int iVar29;
  int iVar30;
  int iVar31;
  int iVar32;
  int iVar33;
  int iVar34;
  int iVar35;
  int iVar36;
  undefined8 local_150;
  uint auStack_148 [54];
  long local_70;
  undefined8 *puVar11;
  
  local_70 = *_DAT_2618d7af8;
  uVar19 = *(uint *)(param_1 + 0x1b);
  if (uVar19 < param_2) {
    *(undefined4 *)(param_1 + 0x14) = 0;
    *(long *)((long)param_1 + 0x8c) = param_1[0x11];
    *(long *)((long)param_1 + 0x84) = param_1[0x10];
    *(int *)(param_1 + 0x12) = (int)param_1[0x12];
    uVar22 = param_2 - uVar19;
    if (uVar22 == 0) {
LAB_25d2a2e5c:
      *(uint *)(param_1 + 0x1b) = uVar19 + 2;
      cVar18 = (char)uVar22 * '@';
    }
    else {
      if (uVar22 == 1) {
        *(uint *)(param_1 + 0x1b) = uVar19 + 1;
        uVar3 = *(undefined1 *)(*param_1 + (ulong)uVar19);
        uVar19 = *(uint *)(param_1 + 8);
        *(uint *)(param_1 + 8) = uVar19 + 1;
        *(undefined1 *)(param_1[7] + (ulong)uVar19) = uVar3;
        *(int *)((long)param_1 + 0xcc) = *(int *)((long)param_1 + 0xcc) + -1;
        uVar19 = *(uint *)(param_1 + 0x1b);
        goto LAB_25d2a2e5c;
      }
      lVar20 = *param_1;
      puVar10 = (undefined8 *)(lVar20 + (ulong)uVar19);
      if (*(uint *)(param_1 + 1) < param_2 + 0xf) {
        _memcpy((undefined8 *)(param_1[7] + (ulong)*(uint *)(param_1 + 8)),puVar10,(ulong)uVar22);
      }
      else {
        puVar9 = (undefined8 *)(param_1[7] + (ulong)*(uint *)(param_1 + 8));
        do {
          puVar11 = puVar10 + 2;
          uVar8 = *puVar10;
          puVar9[1] = puVar10[1];
          *puVar9 = uVar8;
          puVar9 = puVar9 + 2;
          puVar10 = puVar11;
        } while (puVar11 < (undefined8 *)(lVar20 + (ulong)param_2));
      }
      *(uint *)(param_1 + 8) = (int)param_1[8] + uVar22;
      *(uint *)((long)param_1 + 0xcc) = *(int *)((long)param_1 + 0xcc) - uVar22;
      *(uint *)(param_1 + 0x1b) = (int)param_1[0x1b] + uVar22 + 2;
      uVar19 = uVar22 - 3;
      if (uVar22 < 3) {
        cVar18 = -0x80;
      }
      else {
        uVar22 = uVar19;
        if (0xfe < uVar19) {
          uVar22 = 0xff;
        }
        uVar26 = *(uint *)(param_1 + 10);
        *(uint *)(param_1 + 10) = uVar26 + 1;
        *(char *)(param_1[9] + (ulong)uVar26) = (char)uVar22;
        *(int *)((long)param_1 + 0xcc) = *(int *)((long)param_1 + 0xcc) + -1;
        if (0xfe < uVar19) {
          *(uint *)(param_1[9] + (ulong)*(uint *)(param_1 + 10)) = uVar19;
          *(int *)(param_1 + 10) = (int)param_1[10] + 4;
          *(int *)((long)param_1 + 0xcc) = *(int *)((long)param_1 + 0xcc) + -4;
        }
        cVar18 = -0x40;
      }
    }
    uVar19 = *(uint *)(param_1 + 0xc);
    *(uint *)(param_1 + 0xc) = uVar19 + 1;
    *(char *)(param_1[0xb] + (ulong)uVar19) = cVar18;
    iVar29 = *(int *)((long)param_1 + 0xcc) + -1;
    *(int *)((long)param_1 + 0xcc) = iVar29;
    uVar19 = *(uint *)(param_1 + 0xc);
    uVar22 = *(uint *)(param_1 + 10);
    uVar26 = uVar19;
    if (uVar19 <= uVar22) {
      uVar26 = uVar22;
    }
    if (0x3fff < uVar26) {
      iVar29 = 0;
    }
    *(int *)((long)param_1 + 0xd4) = (int)param_1[0x1b] + iVar29;
  }
  else {
    uVar22 = *(uint *)(param_1 + 10);
    uVar19 = *(uint *)(param_1 + 0xc);
  }
  if (uVar22 + (int)param_1[8] + uVar19 + (int)param_1[0xe] * 5 >> 4 < 0xf41) {
    lVar20 = param_1[2];
    uVar19 = *(uint *)(param_1 + 3);
    uVar22 = *(uint *)((long)param_1 + 0x1c);
    *(uint *)(param_1 + 3) = uVar19 + 9;
    if (uVar19 + 9 <= uVar22 && lVar20 != 0) {
      puVar2 = (undefined1 *)(lVar20 + (ulong)uVar19);
      *puVar2 = 1;
      *(uint *)(puVar2 + 1) = param_2 - (int)param_1[0x1a];
      auStack_148[0x28] = 0;
      auStack_148[0x29] = 0;
      auStack_148[0x26] = 0;
      auStack_148[0x27] = 0;
      auStack_148[0x2c] = 0;
      auStack_148[0x2d] = 0;
      auStack_148[0x2a] = 0;
      auStack_148[0x2b] = 0;
      auStack_148[0x20] = 0;
      auStack_148[0x21] = 0;
      auStack_148[0x1e] = 0;
      auStack_148[0x1f] = 0;
      auStack_148[0x24] = 0;
      auStack_148[0x25] = 0;
      auStack_148[0x22] = 0;
      auStack_148[0x23] = 0;
      auStack_148[0x18] = 0;
      auStack_148[0x19] = 0;
      auStack_148[0x16] = 0;
      auStack_148[0x17] = 0;
      auStack_148[0x1c] = 0;
      auStack_148[0x1d] = 0;
      auStack_148[0x1a] = 0;
      auStack_148[0x1b] = 0;
      auStack_148[0x10] = 0;
      auStack_148[0x11] = 0;
      auStack_148[0xe] = 0;
      auStack_148[0xf] = 0;
      auStack_148[0x14] = 0;
      auStack_148[0x15] = 0;
      auStack_148[0x12] = 0;
      auStack_148[0x13] = 0;
      auStack_148[8] = 0;
      auStack_148[9] = 0;
      auStack_148[6] = 0;
      auStack_148[7] = 0;
      auStack_148[0xc] = 0;
      auStack_148[0xd] = 0;
      auStack_148[10] = 0;
      auStack_148[0xb] = 0;
      auStack_148[0] = 0;
      auStack_148[1] = 0;
      local_150 = 0;
      auStack_148[4] = 0;
      auStack_148[5] = 0;
      auStack_148[2] = 0;
      auStack_148[3] = 0;
      if (*(uint *)(param_1 + 6) < 0x100) {
LAB_25d2a2f38:
        param_1[0x11] = *(long *)((long)param_1 + 0xac);
        param_1[0x10] = *(long *)((long)param_1 + 0xa4);
        param_1[0x13] = *(long *)((long)param_1 + 0xbc);
        param_1[0x12] = *(long *)((long)param_1 + 0xb4);
        *(undefined4 *)(param_1 + 0x14) = *(undefined4 *)((long)param_1 + 0xc4);
        *puVar2 = 0;
        uVar12 = *(uint *)(puVar2 + 1);
        uVar26 = uVar12 + uVar19 + 5;
        *(uint *)(param_1 + 3) = uVar26;
        if (uVar26 <= uVar22 && lVar20 != 0) {
          _memcpy((void *)(lVar20 + (ulong)(uVar19 + 5)),
                  (void *)(*param_1 + (ulong)*(uint *)(param_1 + 0x1a)),(ulong)uVar12);
LAB_25d2a35b0:
          uVar8 = 0;
          uVar19 = (int)param_1[0x19] << 1;
          if (0xf3ef < uVar19) {
            uVar19 = 0xf3f0;
          }
          *(undefined4 *)(param_1 + 0xc) = 0;
          *(undefined4 *)(param_1 + 10) = 0;
          *(undefined4 *)(param_1 + 0xe) = 0;
          *(undefined4 *)(param_1 + 8) = 0;
          *(uint *)(param_1 + 0x19) = uVar19;
          *(uint *)((long)param_1 + 0xcc) = uVar19;
          *(uint *)(param_1 + 0x1a) = param_2;
          *(uint *)((long)param_1 + 0xd4) = uVar19 + param_2;
          *(uint *)(param_1 + 0x1b) = param_2;
          goto LAB_25d2a2f78;
        }
      }
      else {
        lVar20 = 0;
        iVar29 = 0;
        uVar26 = *(uint *)(param_1 + 6) - 0x20;
        uVar22 = uVar26 >> 3;
        iVar31 = uVar22 - 0x10;
        iVar32 = uVar22 * (int)_DAT_25d300370;
        iVar33 = uVar22 * (int)((ulong)_DAT_25d300370 >> 0x20);
        iVar34 = uVar22 * (int)_UNK_25d300378;
        iVar35 = uVar22 * (int)((ulong)_UNK_25d300378 >> 0x20);
        iVar30 = uVar22 * 4;
        do {
          *(int *)((long)auStack_148 + lVar20) = iVar32 << 3;
          *(int *)((long)auStack_148 + lVar20 + 0x18) = iVar33 << 3;
          *(int *)((long)auStack_148 + lVar20 + 0x30) = iVar34 << 3;
          *(int *)((long)auStack_148 + lVar20 + 0x48) = iVar35 << 3;
          *(int *)((long)auStack_148 + lVar20 + 4) = iVar29;
          *(uint *)((long)auStack_148 + lVar20 + 0x1c) = uVar22 + iVar29;
          *(uint *)((long)auStack_148 + lVar20 + 0x34) = uVar22 * 2 + iVar29;
          *(uint *)((long)auStack_148 + lVar20 + 0x4c) = uVar22 * 2 + (uVar26 >> 3) + iVar29;
          iVar36 = iVar35 + iVar31;
          lVar24 = lVar20 + 0x50;
          *(int *)((long)auStack_148 + lVar20 + 8) = iVar32 + iVar31;
          *(int *)((long)auStack_148 + lVar20 + 0x20) = iVar33 + iVar31;
          *(int *)((long)auStack_148 + lVar20 + 0x38) = iVar34 + iVar31;
          iVar32 = iVar32 + iVar30;
          iVar33 = iVar33 + iVar30;
          iVar34 = iVar34 + iVar30;
          iVar35 = iVar35 + iVar30;
          iVar29 = iVar29 + iVar30;
          lVar20 = lVar20 + 0x60;
          *(int *)((long)auStack_148 + lVar24) = iVar36;
        } while (lVar20 != 0xc0);
        uVar4 = _MshEncoderAppendStream(param_1,&local_150,param_1[7]);
        sVar5 = _MshEncoderAppendStream(param_1,&local_150,param_1[0xb],(int)param_1[0xc]);
        sVar6 = _MshEncoderAppendStream(param_1,&local_150,param_1[9],(int)param_1[10]);
        sVar7 = _MshEncoderAppendStream(param_1,&local_150,param_1[0xd],(int)param_1[0xe]);
        lVar20 = param_1[0xf];
        uVar22 = *(uint *)(param_1 + 0xe);
        if (uVar22 < 8) {
          uVar26 = 0;
        }
        else {
          uVar23 = 0;
          lVar24 = param_1[5];
          uVar12 = auStack_148[0];
          uVar13 = auStack_148[6];
          uVar14 = auStack_148[0xc];
          uVar15 = auStack_148[0x12];
          uVar16 = auStack_148[0x18];
          uVar17 = auStack_148[0x1e];
          uVar27 = auStack_148[0x24];
          uVar28 = auStack_148[0x2a];
          do {
            uVar26 = *(uint *)(lVar20 + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar12 >> 3)) =
                 ((ulong)uVar26 << (uVar12 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar12 >> 3)) &
                        (-1 << (uVar12 & 7) ^ 0xffffffffU));
            uVar12 = uVar12 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0] = uVar12;
            uVar26 = *(uint *)(lVar20 + 4 + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar13 >> 3)) =
                 ((ulong)uVar26 << (uVar13 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar13 >> 3)) &
                        (-1 << (uVar13 & 7) ^ 0xffffffffU));
            uVar13 = uVar13 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[6] = uVar13;
            uVar26 = *(uint *)(lVar20 + 8 + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar14 >> 3)) =
                 ((ulong)uVar26 << (uVar14 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar14 >> 3)) &
                        (-1 << (uVar14 & 7) ^ 0xffffffffU));
            uVar14 = uVar14 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0xc] = uVar14;
            uVar26 = *(uint *)(lVar20 + 0xc + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar15 >> 3)) =
                 ((ulong)uVar26 << (uVar15 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar15 >> 3)) &
                        (-1 << (uVar15 & 7) ^ 0xffffffffU));
            uVar15 = uVar15 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0x12] = uVar15;
            uVar26 = *(uint *)(lVar20 + 0x10 + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar16 >> 3)) =
                 ((ulong)uVar26 << (uVar16 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar16 >> 3)) &
                        (-1 << (uVar16 & 7) ^ 0xffffffffU));
            uVar16 = uVar16 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0x18] = uVar16;
            uVar26 = *(uint *)(lVar20 + 0x14 + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar17 >> 3)) =
                 ((ulong)uVar26 << (uVar17 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar17 >> 3)) &
                        (-1 << (uVar17 & 7) ^ 0xffffffffU));
            uVar17 = uVar17 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0x1e] = uVar17;
            uVar26 = *(uint *)(lVar20 + 0x18 + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar27 >> 3)) =
                 ((ulong)uVar26 << (uVar27 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar27 >> 3)) &
                        (-1 << (uVar27 & 7) ^ 0xffffffffU));
            uVar27 = uVar27 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0x24] = uVar27;
            uVar26 = *(uint *)(lVar20 + 0x1c + uVar23 * 4);
            *(ulong *)(lVar24 + (ulong)(uVar28 >> 3)) =
                 ((ulong)uVar26 << (uVar28 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar28 >> 3)) &
                        (-1 << (uVar28 & 7) ^ 0xffffffffU));
            uVar28 = uVar28 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            auStack_148[0x2a] = uVar28;
            iVar29 = (int)uVar23;
            uVar26 = iVar29 + 8;
            uVar23 = (ulong)uVar26;
          } while (iVar29 + 0x10U <= uVar22);
        }
        uVar23 = (ulong)(uVar22 - uVar26);
        if (uVar26 <= uVar22 && uVar22 - uVar26 != 0) {
          lVar24 = param_1[5];
          puVar21 = (uint *)(lVar20 + (ulong)uVar26 * 4);
          puVar25 = (uint *)((ulong)&local_150 | 8);
          do {
            uVar26 = *puVar21;
            uVar22 = *puVar25;
            *(ulong *)(lVar24 + (ulong)(uVar22 >> 3)) =
                 ((ulong)uVar26 << ((ulong)uVar22 & 7)) +
                 (ulong)(*(uint *)(lVar24 + (ulong)(uVar22 >> 3)) &
                        (-1 << ((ulong)uVar22 & 7) ^ 0xffffffffU));
            *puVar25 = uVar22 + (0x1fU - (int)LZCOUNT(uVar26) & 0xff);
            uVar23 = uVar23 - 1;
            puVar21 = puVar21 + 1;
            puVar25 = puVar25 + 6;
          } while (uVar23 != 0);
        }
        uVar26 = *(uint *)(param_1 + 3);
        uVar12 = uVar26 - uVar19;
        *(short *)(puVar2 + 5) = (short)uVar12;
        puVar21 = auStack_148 + 0xc;
        iVar29 = 0;
        iVar30 = 0;
        iVar31 = 0;
        iVar32 = 0;
        lVar20 = 8;
        do {
          iVar29 = puVar21[-0xc] + iVar29 + puVar21[-0xb] * -8;
          iVar30 = puVar21[-6] + iVar30 + puVar21[-5] * -8;
          iVar31 = *puVar21 + iVar31 + puVar21[1] * -8;
          iVar32 = puVar21[6] + iVar32 + puVar21[7] * -8;
          puVar21 = puVar21 + 0x18;
          lVar20 = lVar20 + -4;
        } while (lVar20 != 0);
        if (iVar29 + iVar30 + iVar31 + iVar32 == 0) {
LAB_25d2a3664:
          *(short *)(puVar2 + 7) = (short)uVar12;
          lVar20 = param_1[2];
          *(uint *)(param_1 + 3) = uVar26 + 10;
          uVar22 = *(uint *)((long)param_1 + 0x1c);
          if ((uVar22 < uVar26 + 10 || lVar20 == 0) ||
             (*(int *)(puVar2 + 1) <= (int)(uVar12 & 0xffff))) goto LAB_25d2a2f38;
          puVar1 = (ushort *)(lVar20 + (ulong)uVar26);
          *puVar1 = uVar4 | sVar5 << 3 | sVar6 << 6 | sVar7 << 9;
          puVar1[1] = (ushort)(int)param_1[0xc];
          puVar1[2] = (ushort)(int)param_1[10];
          puVar1[3] = (ushort)(int)param_1[8];
          puVar1[4] = (ushort)(int)param_1[0xe];
          *(long *)((long)param_1 + 0xbc) = param_1[0x13];
          *(long *)((long)param_1 + 0xb4) = param_1[0x12];
          *(int *)((long)param_1 + 0xc4) = (int)param_1[0x14];
          *(long *)((long)param_1 + 0xac) = param_1[0x11];
          *(long *)((long)param_1 + 0xa4) = param_1[0x10];
          goto LAB_25d2a35b0;
        }
        lVar20 = 0;
        uVar22 = 0;
        puVar21 = auStack_148 + 2;
        lVar24 = param_1[5];
        do {
          uVar26 = puVar21[-2] + 7 >> 3;
          uVar12 = uVar26 - puVar21[-1];
          if ((uVar26 < puVar21[-1]) || (*puVar21 < uVar26)) goto LAB_25d2a2f74;
          *(uint *)((long)auStack_148 + lVar20 + 0xb8) = uVar12;
          uVar22 = uVar12 | uVar22;
          puVar21 = puVar21 + 6;
          lVar20 = lVar20 + 4;
        } while (lVar20 != 0x20);
        if (uVar22 != 0) {
          lVar20 = 0;
          uVar26 = 0;
          puVar21 = (uint *)((ulong)&local_150 | 0xc);
          do {
            if (uVar26 < *puVar21) {
              uVar12 = *(uint *)((long)auStack_148 + lVar20 + 0xb8);
              _memmove((void *)(lVar24 + (ulong)uVar26),(void *)(lVar24 + (ulong)*puVar21),
                       (ulong)uVar12);
            }
            else {
              uVar12 = *(uint *)((long)auStack_148 + lVar20 + 0xb8);
            }
            uVar26 = uVar12 + uVar26;
            lVar20 = lVar20 + 4;
            puVar21 = puVar21 + 6;
          } while (lVar20 != 0x20);
          lVar20 = 0;
          iVar29 = 0x20 - (int)LZCOUNT(uVar22);
          uVar22 = uVar26 * 8;
          do {
            *(uint *)(lVar24 + (ulong)(uVar22 >> 3)) =
                 (*(uint *)(lVar24 + (ulong)(uVar22 >> 3)) &
                 (-1 << (ulong)(uVar22 & 7) ^ 0xffffffffU)) +
                 (*(int *)((long)auStack_148 + lVar20 + 0xb8) << (ulong)(uVar22 & 7));
            uVar22 = uVar22 + iVar29;
            lVar20 = lVar20 + 4;
          } while (lVar20 != 0x1c);
          uVar22 = iVar29 * 7 + 0xcU >> 3;
          if (uVar22 < 5) {
            uVar22 = 4;
          }
          uVar26 = uVar26 + uVar22;
          *(byte *)(lVar24 + (ulong)(uVar26 - 1)) =
               *(byte *)(lVar24 + (ulong)(uVar26 - 1)) | (char)iVar29 * '\b';
          if (uVar26 != 0) {
            lVar20 = param_1[2];
            uVar13 = *(uint *)(param_1 + 3);
            uVar22 = *(uint *)((long)param_1 + 0x1c);
            uVar12 = uVar13 + uVar26;
            *(uint *)(param_1 + 3) = uVar12;
            if (uVar22 < uVar12 || lVar20 == 0) goto LAB_25d2a2f38;
            _memcpy((void *)(lVar20 + (ulong)uVar13),(void *)param_1[5],(ulong)uVar26);
            uVar26 = *(uint *)(param_1 + 3);
            uVar12 = uVar26 - uVar19;
            goto LAB_25d2a3664;
          }
        }
      }
    }
  }
LAB_25d2a2f74:
  uVar8 = 0xffffffff;
LAB_25d2a2f78:
  if (*_DAT_2618d7af8 == local_70) {
    return;
  }
                    /* WARNING: Subroutine does not return */
  ___stack_chk_fail(uVar8);
}


