// _msh_decode_buffer @25d29ffac

/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

ulong _msh_decode_buffer(byte *param_1,ulong param_2,long param_3,ulong param_4,long param_5)

{
  char *pcVar1;
  ushort *puVar2;
  byte *pbVar3;
  uint uVar4;
  uint *puVar5;
  byte *pbVar6;
  byte bVar7;
  char cVar8;
  code cVar9;
  code cVar10;
  code cVar11;
  ushort uVar12;
  ushort uVar13;
  ushort uVar14;
  byte bVar15;
  uint uVar16;
  bool bVar17;
  int iVar18;
  ulong uVar19;
  uint uVar20;
  ulong uVar21;
  ulong uVar22;
  ulong uVar23;
  ulong uVar24;
  ulong uVar25;
  uint uVar26;
  uint *puVar27;
  ulong uVar28;
  uint uVar29;
  ulong uVar30;
  undefined8 *puVar31;
  uint *puVar32;
  uint *puVar33;
  long lVar34;
  uint *puVar35;
  uint uVar36;
  byte *pbVar37;
  uint uVar38;
  uint uVar39;
  uint uVar40;
  ulong uVar41;
  ulong *puVar42;
  uint uVar43;
  byte *pbVar44;
  uint *puVar45;
  ulong uVar46;
  ulong uVar47;
  ulong uVar48;
  uint *puVar49;
  uint *puVar51;
  ulong uVar52;
  uint *puVar53;
  int iVar54;
  ulong uVar55;
  undefined8 uVar56;
  undefined1 local_170 [8];
  undefined1 auStack_168 [8];
  undefined8 local_160;
  undefined8 uStack_158;
  uint local_150;
  undefined4 local_14c;
  undefined8 uStack_148;
  undefined4 uStack_140;
  undefined4 uStack_13c;
  undefined8 uStack_138;
  undefined4 uStack_130;
  undefined4 local_12c;
  undefined8 uStack_128;
  undefined4 uStack_120;
  undefined4 uStack_11c;
  undefined4 uStack_118;
  uint uStack_114;
  undefined8 uStack_110;
  undefined8 local_108;
  ulong local_100;
  ulong local_f0;
  undefined8 uStack_e8;
  ulong local_e0;
  uint local_d8 [2];
  ulong local_d0;
  undefined8 uStack_c8;
  ulong local_c0;
  undefined8 local_b8;
  ulong local_b0;
  undefined8 uStack_a8;
  ulong local_a0;
  undefined8 local_98;
  ulong local_90;
  undefined8 uStack_88;
  ulong local_80;
  undefined8 local_78;
  long local_70;
  uint *puVar50;
  
  local_70 = *_DAT_2618d7af8;
  puVar35 = (uint *)CONCAT44(uStack_138._4_4_,(undefined4)uStack_138);
  puVar49 = (uint *)CONCAT44(uStack_148._4_4_,(undefined4)uStack_148);
  puVar53 = (uint *)CONCAT44(uStack_128._4_4_,(undefined4)uStack_128);
  if ((param_4 | param_2) >> 0x1f == 0) {
    uStack_114 = 0;
    uStack_118 = 0;
    local_12c = 0;
    uStack_128 = (uint *)0x0;
    local_108 = 0;
    uStack_110 = 0;
    uStack_130 = 0;
    uStack_13c = 0;
    uStack_138 = (uint *)0x0;
    uStack_140 = 0;
    local_14c = 0;
    uStack_148 = (uint *)0x0;
    local_150 = 1;
    auStack_168 = (undefined1  [8])_UNK_25d300320;
    local_170 = (undefined1  [8])_DAT_25d300318;
    uStack_158 = _UNK_25d300330;
    local_160 = _DAT_25d300328;
    uStack_120 = (undefined4)param_3;
    uStack_11c = (undefined4)((ulong)param_3 >> 0x20);
    puVar35 = (uint *)0x0;
    puVar49 = (uint *)0x0;
    puVar53 = (uint *)0x0;
    if (param_2 != 0) {
      uVar36 = 0;
      puVar33 = (uint *)(param_5 + 0x1fU & 0xffffffffffffffe0);
      uVar55 = 0;
LAB_25d2a005c:
      uVar29 = (uint)param_4;
      puVar35 = uStack_138;
      puVar49 = uStack_148;
      puVar53 = uStack_128;
      if (uVar29 <= uVar36) goto LAB_25d2a0d18;
      pcVar1 = (char *)(param_3 + (ulong)uVar36);
      cVar8 = *pcVar1;
      uVar30 = uVar55;
      if (cVar8 == -1) goto LAB_25d2a0d68;
      uVar39 = uVar36 + 5;
      if ((uVar29 < uVar39) || (uVar38 = *(uint *)(pcVar1 + 1), (int)uVar38 < 1))
      goto LAB_25d2a0d18;
      iVar54 = (int)uVar55;
      uVar20 = (uint)param_2;
      if (cVar8 == '\0') {
        uVar36 = uVar29 - uVar39;
        if (uVar20 - iVar54 <= uVar29 - uVar39) {
          uVar36 = uVar20 - iVar54;
        }
        if (uVar36 <= uVar38) {
          uVar38 = uVar36;
        }
        _memcpy(param_1 + uVar55,(void *)(param_3 + (ulong)uVar39),(ulong)uVar38);
        uVar36 = uVar38 + uVar39;
        uVar38 = uVar38 + iVar54;
        goto LAB_25d2a0230;
      }
      if (param_4 < (ulong)uVar36 + 9) goto LAB_25d2a0d18;
      uVar13 = *(ushort *)(pcVar1 + 5);
      uVar39 = uVar36 + uVar13;
      local_108 = CONCAT44(local_108._4_4_,uVar39);
      uVar14 = *(ushort *)(pcVar1 + 7);
      uVar4 = uVar36 + uVar14;
      uStack_118 = (undefined4)((ulong)uVar36 + 9);
      uVar30 = 0;
      uStack_114 = uVar4;
      if (((cVar8 != '\x01') || (uVar29 < uVar4 + 0xb)) || (uVar30 = 0, uVar13 < 9))
      goto LAB_25d2a0d68;
      uVar29 = (uint)uVar13;
      uVar36 = (uint)uVar14;
      if ((uVar14 <= uVar29 && uVar29 != uVar36) || (uVar38 <= uVar36)) goto LAB_25d2a0d68;
      puVar2 = (ushort *)(param_3 + (ulong)uVar4);
      uVar13 = puVar2[1];
      if ((uVar13 == 0) ||
         ((uVar14 = puVar2[4], uVar38 < uVar13 || uVar13 < uVar14 || (uVar38 < puVar2[2]))))
      goto LAB_25d2a0d18;
      uVar12 = puVar2[3];
      if (uVar38 < uVar12) goto LAB_25d2a0d18;
      uVar41 = (param_5 + 0x1fU | 0x1c) + (ulong)uVar14 * 4 & 0xffffffffffffffe0;
      uVar30 = uVar14 + uVar41 + 0x1f;
      uVar47 = uVar30 & 0xffffffffffffffe0;
      uVar30 = (uVar30 | 0x1f) + (ulong)puVar2[2];
      puVar45 = (uint *)(uVar30 & 0xffffffffffffffe0);
      uStack_130 = (undefined4)uVar41;
      local_12c = (undefined4)(uVar41 >> 0x20);
      puVar27 = (uint *)((uVar30 | 0x1f) + (ulong)(uint)uVar12 & 0xffffffffffffffe0);
      uStack_140 = (undefined4)uVar47;
      uStack_13c = (undefined4)(uVar47 >> 0x20);
      local_100 = (ulong)((long)puVar27 + (ulong)uVar13 + 0x1f) & 0xffffffffffffffe0;
      puVar35 = puVar45;
      puVar49 = puVar27;
      puVar53 = puVar33;
      if (0x10000 < (long)((local_100 - param_5) + 0xa10)) goto LAB_25d2a0d18;
      uStack_88 = 0;
      local_90 = 0;
      local_78 = 0;
      local_80 = 0;
      uStack_a8 = 0;
      local_b0 = 0;
      local_98 = 0;
      local_a0 = 0;
      uStack_c8 = 0;
      local_d0 = 0;
      local_b8 = 0;
      local_c0 = 0;
      uStack_e8 = 0;
      local_f0 = 0;
      local_d8[0] = 0;
      local_d8[1] = 0;
      local_e0 = 0;
      uVar36 = uVar36 - uVar29;
      uVar30 = 0;
      if (uVar36 != 0) {
        uVar30 = (ulong)uVar39;
      }
      uStack_110 = param_3 + uVar30;
      uStack_138 = puVar45;
      uStack_148 = puVar27;
      uStack_128 = puVar33;
      if (uVar36 == 0) {
        lVar34 = 8;
        puVar31 = &uStack_e8;
        do {
          puVar31[-1] = 0xffffffffffffffff;
          *puVar31 = 0;
          puVar31 = puVar31 + 2;
          lVar34 = lVar34 + -1;
        } while (lVar34 != 0);
        uVar38 = 0;
LAB_25d2a02f8:
        uStack_e8 = 0;
        local_108 = CONCAT44(uVar38,uVar39);
        iVar18 = _MshDecoderFetchStream(local_170,&local_f0,puVar45,uVar12,*puVar2 & 7);
        if (-1 < iVar18) {
          iVar18 = _MshDecoderFetchStream(local_170,&local_f0,uStack_148,puVar2[1],*puVar2 >> 3 & 7)
          ;
          if (-1 < iVar18) {
            iVar18 = _MshDecoderFetchStream
                               (local_170,&local_f0,CONCAT44(uStack_13c,uStack_140),puVar2[2],
                                *puVar2 >> 6 & 7);
            if (-1 < iVar18) {
              iVar18 = _MshDecoderFetchStream
                                 (local_170,&local_f0,CONCAT44(local_12c,uStack_130),puVar2[4],
                                  *puVar2 >> 9 & 7);
              if (-1 < iVar18) {
                uVar13 = puVar2[4];
                if (uVar13 != 0) {
                  if ((uint)(local_108._4_4_ * 8) < (uint)uStack_e8) goto LAB_25d2a0d60;
                  uVar29 = local_108._4_4_ * 8;
                  uVar39 = uVar13 & 0xfff0 | 8;
                  puVar35 = uStack_128 + 8;
                  uVar30 = 8;
                  uVar36 = (uint)uStack_e8;
                  while( true ) {
                    uVar36 = uVar36 + (int)LZCOUNT(local_f0);
                    uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar36);
                    uVar41 = *(ulong *)(uStack_110 + (ulong)(uVar36 >> 3)) >> (uVar36 & 7);
                    local_f0 = uVar41 | 0x8000000000000000;
                    if (uVar29 < local_d8[0]) goto LAB_25d2a0d60;
                    uVar38 = local_d8[0] + (int)LZCOUNT(local_e0);
                    local_d8[0] = uVar38;
                    uVar24 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_e0 = uVar24 | 0x8000000000000000;
                    if (uVar29 < (uint)uStack_c8) goto LAB_25d2a0d60;
                    uVar38 = (uint)uStack_c8 + (int)LZCOUNT(local_d0);
                    uStack_c8 = CONCAT44(uStack_c8._4_4_,uVar38);
                    uVar22 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_d0 = uVar22 | 0x8000000000000000;
                    if (uVar29 < (uint)local_b8) goto LAB_25d2a0d60;
                    uVar38 = (uint)local_b8 + (int)LZCOUNT(local_c0);
                    local_b8 = CONCAT44(local_b8._4_4_,uVar38);
                    uVar21 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_c0 = uVar21 | 0x8000000000000000;
                    if (uVar29 < (uint)uStack_a8) goto LAB_25d2a0d60;
                    uVar38 = (uint)uStack_a8 + (int)LZCOUNT(local_b0);
                    uStack_a8 = CONCAT44(uStack_a8._4_4_,uVar38);
                    uVar19 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_b0 = uVar19 | 0x8000000000000000;
                    if (uVar29 < (uint)local_98) goto LAB_25d2a0d60;
                    uVar38 = (uint)local_98 + (int)LZCOUNT(local_a0);
                    local_98 = CONCAT44(local_98._4_4_,uVar38);
                    uVar48 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_a0 = uVar48 | 0x8000000000000000;
                    if (uVar29 < (uint)uStack_88) goto LAB_25d2a0d60;
                    uVar38 = (uint)uStack_88 + (int)LZCOUNT(local_90);
                    uStack_88 = CONCAT44(uStack_88._4_4_,uVar38);
                    uVar46 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_90 = uVar46 | 0x8000000000000000;
                    if (uVar29 < (uint)local_78) goto LAB_25d2a0d60;
                    uVar38 = (uint)local_78 + (int)LZCOUNT(local_80);
                    local_78 = CONCAT44(local_78._4_4_,uVar38);
                    uVar52 = *(ulong *)(uStack_110 + (ulong)(uVar38 >> 3)) >> (uVar38 & 7);
                    local_80 = uVar52 | 0x8000000000000000;
                    if (uVar13 < uVar30) break;
                    pbVar44 = (byte *)(CONCAT44(local_12c,uStack_130) + uVar30);
                    bVar7 = pbVar44[-8] >> 3;
                    uVar28 = local_f0 >> (ulong)bVar7;
                    local_f0 = uVar28;
                    puVar35[-8] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-8] & 7) +
                                  ((uint)uVar41 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-7] >> 3;
                    uVar25 = local_e0 >> (ulong)bVar7;
                    local_e0 = uVar25;
                    puVar35[-7] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-7] & 7) +
                                  ((uint)uVar24 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-6] >> 3;
                    uVar23 = local_d0 >> (ulong)bVar7;
                    local_d0 = uVar23;
                    puVar35[-6] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-6] & 7) +
                                  ((uint)uVar22 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-5] >> 3;
                    uVar24 = local_c0 >> (ulong)bVar7;
                    local_c0 = uVar24;
                    puVar35[-5] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-5] & 7) +
                                  ((uint)uVar21 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-4] >> 3;
                    uVar41 = local_b0 >> (ulong)bVar7;
                    local_b0 = uVar41;
                    puVar35[-4] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-4] & 7) +
                                  ((uint)uVar19 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-3] >> 3;
                    uVar19 = local_a0 >> (ulong)bVar7;
                    local_a0 = uVar19;
                    puVar35[-3] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-3] & 7) +
                                  ((uint)uVar48 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-2] >> 3;
                    uVar21 = local_90 >> (ulong)bVar7;
                    local_90 = uVar21;
                    puVar35[-2] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-2] & 7) +
                                  ((uint)uVar46 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[-1] >> 3;
                    uVar22 = local_80 >> (ulong)bVar7;
                    local_80 = uVar22;
                    puVar35[-1] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[-1] & 7) +
                                  ((uint)uVar52 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    if ((ulong)uVar13 < uVar30 + 8) goto LAB_25d2a0868;
                    bVar7 = *pbVar44 >> 3;
                    local_f0 = uVar28 >> (ulong)bVar7;
                    *puVar35 = ((8 << (ulong)bVar7 & 0xfffffff8U | *pbVar44 & 7) +
                               ((uint)uVar28 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[1] >> 3;
                    local_e0 = uVar25 >> (ulong)bVar7;
                    puVar35[1] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[1] & 7) +
                                 ((uint)uVar25 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[2] >> 3;
                    local_d0 = uVar23 >> (ulong)bVar7;
                    puVar35[2] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[2] & 7) +
                                 ((uint)uVar23 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[3] >> 3;
                    local_c0 = uVar24 >> (ulong)bVar7;
                    puVar35[3] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[3] & 7) +
                                 ((uint)uVar24 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[4] >> 3;
                    local_b0 = uVar41 >> (ulong)bVar7;
                    puVar35[4] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[4] & 7) +
                                 ((uint)uVar41 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[5] >> 3;
                    local_a0 = uVar19 >> (ulong)bVar7;
                    puVar35[5] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[5] & 7) +
                                 ((uint)uVar19 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[6] >> 3;
                    local_90 = uVar21 >> (ulong)bVar7;
                    puVar35[6] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[6] & 7) +
                                 ((uint)uVar21 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    bVar7 = pbVar44[7] >> 3;
                    local_80 = uVar22 >> (ulong)bVar7;
                    puVar35[7] = ((8 << (ulong)bVar7 & 0xfffffff8U | pbVar44[7] & 7) +
                                 ((uint)uVar22 & (-1 << (ulong)bVar7 ^ 0xffffffffU)) * 8) - 7;
                    uVar30 = uVar30 + 0x10;
                    puVar35 = puVar35 + 0x10;
                    if (uVar29 < uVar36) goto LAB_25d2a0d60;
                  }
                  uVar39 = (int)uVar30 - 8;
LAB_25d2a0868:
                  uVar36 = uVar13 - uVar39;
                  uVar30 = (ulong)uVar36;
                  if (uVar39 <= uVar13 && uVar36 != 0) {
                    puVar35 = uStack_128 + uVar39;
                    pbVar44 = (byte *)(CONCAT44(local_12c,uStack_130) + (ulong)uVar39);
                    puVar42 = &local_f0;
                    do {
                      bVar7 = *pbVar44;
                      bVar15 = bVar7 >> 3;
                      uVar41 = *puVar42;
                      *puVar42 = uVar41 >> (ulong)bVar15;
                      *puVar35 = ((8 << (ulong)bVar15 & 0xfffffff8U | bVar7 & 7) +
                                 ((uint)uVar41 & (-1 << (ulong)bVar15 ^ 0xffffffffU)) * 8) - 7;
                      uVar30 = uVar30 - 1;
                      puVar35 = puVar35 + 1;
                      pbVar44 = pbVar44 + 1;
                      puVar42 = puVar42 + 2;
                    } while (uVar30 != 0);
                  }
                }
                uVar13 = puVar2[1];
                uVar38 = *(int *)(pcVar1 + 1) + iVar54;
                uVar29 = uVar38;
                if (uVar20 <= uVar38) {
                  uVar29 = uVar20;
                }
                uVar39 = 0;
                if (0xe < uVar29) {
                  uVar39 = uVar29 - 0xf;
                }
                puVar32 = uStack_138;
                if (iVar54 == 0) {
                  puVar32 = (uint *)((long)uStack_138 + 1);
                  uVar36 = *uStack_138;
                  uStack_138._0_4_ = SUB84(puVar32,0);
                  uStack_138._4_4_ = (undefined4)((ulong)puVar32 >> 0x20);
                  *param_1 = (byte)uVar36;
                  uVar55 = 1;
                }
                puVar5 = (uint *)((long)uStack_148 + (ulong)uVar13);
                uStack_138 = puVar32;
                if (uVar13 != 0 && uStack_128 < puVar5) {
                  uVar36 = uVar4 + 10;
                  puVar51 = (uint *)CONCAT44(uStack_13c,uStack_140);
                  puVar50 = uStack_148;
                  puVar53 = uStack_128;
                  do {
                    puVar49 = (uint *)((long)puVar50 + 1);
                    bVar7 = (byte)*puVar50;
                    local_150 = *puVar53;
                    if (puVar5 <= puVar51) break;
                    uVar4 = bVar7 >> 3 & 3;
                    bVar17 = (int)((ulong)bVar7 & 0x20) != 0;
                    if (bVar17) {
                      uVar4 = 4;
                    }
                    uVar26 = 7;
                    if (bVar17) {
                      uVar26 = 0x1f;
                    }
                    uVar40 = (bVar7 >> 6) - 3;
                    uVar43 = *puVar51;
                    if (uVar40 == 0) {
                      puVar51 = (uint *)((long)puVar51 + 1);
                      uVar40 = (uint)(byte)uVar43;
                    }
                    puVar35 = puVar51;
                    if (uVar40 == 0xff) {
                      puVar35 = puVar51 + 1;
                      uVar40 = *puVar51;
                    }
                    uVar43 = (uVar26 & bVar7) - uVar26;
                    uVar16 = *puVar35;
                    if (uVar43 == 0) {
                      puVar35 = (uint *)((long)puVar35 + 1);
                      uVar43 = (uint)(byte)uVar16;
                    }
                    puVar51 = puVar35;
                    if (uVar43 == 0xff) {
                      puVar51 = puVar35 + 1;
                      uVar43 = *puVar35;
                    }
                    uVar40 = uVar40 + 3;
                    lVar34 = (ulong)uVar4 * 4;
                    uVar4 = *(uint *)((long)&local_160 + lVar34);
                    uVar30 = (ulong)uVar4;
                    uVar56 = *(undefined8 *)(local_170 + lVar34);
                    *(undefined8 *)(auStack_168 + lVar34 + 4) =
                         *(undefined8 *)(auStack_168 + lVar34);
                    *(undefined8 *)(local_170 + lVar34 + 4) = uVar56;
                    local_160 = CONCAT44(local_160._4_4_,uVar4);
                    puVar35 = (uint *)((long)puVar32 + (ulong)uVar40);
                    if (puVar5 <= puVar35) break;
                    puVar53 = (uint *)((long)puVar53 + (((ulong)bVar7 & 0x20) >> 3));
                    uVar26 = uVar26 + uVar43 + 2;
                    iVar54 = (int)uVar55;
                    uVar43 = uVar40 + iVar54;
                    pbVar44 = param_1 + uVar55;
                    if ((ulong)uVar43 + (ulong)uVar26 < (ulong)uVar39) {
                      uVar56 = *(undefined8 *)puVar32;
                      *(undefined8 *)(pbVar44 + 8) = *(undefined8 *)(puVar32 + 2);
                      *(undefined8 *)pbVar44 = uVar56;
                      pbVar6 = param_1 + uVar43;
                      while (pbVar44 = pbVar44 + 0x10, pbVar44 < pbVar6) {
                        uVar56 = *(undefined8 *)(puVar32 + 4);
                        *(undefined8 *)(pbVar44 + 8) = *(undefined8 *)(puVar32 + 6);
                        *(undefined8 *)pbVar44 = uVar56;
                        puVar32 = puVar32 + 4;
                      }
                      if (uVar43 <= uVar4 - 1) break;
                      if (uVar4 < 0x10) {
                        cVar9 = MshCopyFirst16[uVar30];
                        cVar10 = MshCopyFirst16[uVar30];
                        pbVar44 = pbVar6 + -uVar30;
                        *(undefined8 *)pbVar6 = *(undefined8 *)pbVar44;
                        if (uVar4 < 8) {
                          cVar11 = MshCopyFirst16[uVar30];
                          if (uVar4 < 4) {
                            pbVar6[1] = pbVar44[1];
                            pbVar6[2] = pbVar44[2];
                            pbVar6[3] = pbVar44[3];
                          }
                          *(undefined4 *)(pbVar6 + 4) =
                               *(undefined4 *)(pbVar6 + (4 - (ulong)(byte)cVar11));
                        }
                        *(undefined8 *)(pbVar6 + 8) =
                             *(undefined8 *)(pbVar6 + (8 - (ulong)(byte)cVar9));
                        uVar30 = (ulong)(byte)cVar10;
                      }
                      else {
                        uVar56 = *(undefined8 *)(pbVar6 + -uVar30);
                        *(undefined8 *)(pbVar6 + 8) = *(undefined8 *)(pbVar6 + -uVar30 + 8);
                        *(undefined8 *)pbVar6 = uVar56;
                      }
                      if (0x10 < uVar26) {
                        pbVar44 = pbVar6 + 0x10;
                        do {
                          uVar56 = *(undefined8 *)(pbVar44 + -uVar30);
                          pbVar37 = pbVar44 + 0x10;
                          *(undefined8 *)(pbVar44 + 8) = *(undefined8 *)(pbVar44 + -uVar30 + 8);
                          *(undefined8 *)pbVar44 = uVar56;
                          pbVar44 = pbVar37;
                        } while (pbVar37 < pbVar6 + uVar26);
                      }
                      uVar26 = uVar26 + uVar43;
                    }
                    else {
                      uVar43 = uVar29 - iVar54;
                      if (uVar40 <= uVar29 - iVar54) {
                        uVar43 = uVar40;
                      }
                      _memcpy(pbVar44,puVar32,(ulong)uVar43);
                      puVar35 = (uint *)((long)puVar32 + (ulong)uVar43);
                      uVar43 = uVar43 + iVar54;
                      uVar40 = uVar29 - uVar43;
                      if (uVar40 == 0) goto LAB_25d2a0cb0;
                      if (uVar43 <= uVar4 - 1) break;
                      if (uVar26 <= uVar40) {
                        uVar40 = uVar26;
                      }
                      pbVar44 = param_1 + uVar43;
                      pbVar6 = pbVar44 + uVar40;
                      if (0xf < uVar40) {
                        if (uVar4 < 0x10) {
                          cVar9 = MshCopyFirst16[uVar30];
                          cVar10 = MshCopyFirst16[uVar30];
                          pbVar37 = pbVar44 + -uVar30;
                          *(undefined8 *)pbVar44 = *(undefined8 *)pbVar37;
                          if (uVar4 < 8) {
                            cVar11 = MshCopyFirst16[uVar30];
                            if (uVar4 < 4) {
                              pbVar44[1] = pbVar37[1];
                              pbVar44[2] = pbVar37[2];
                              pbVar44[3] = pbVar37[3];
                            }
                            *(undefined4 *)(pbVar44 + 4) =
                                 *(undefined4 *)(pbVar44 + (4 - (ulong)(byte)cVar11));
                          }
                          *(undefined8 *)(pbVar44 + 8) =
                               *(undefined8 *)(pbVar44 + (8 - (ulong)(byte)cVar9));
                          uVar30 = (ulong)(byte)cVar10;
                        }
                        else {
                          uVar56 = *(undefined8 *)(pbVar44 + -uVar30);
                          *(undefined8 *)(pbVar44 + 8) = *(undefined8 *)(pbVar44 + -uVar30 + 8);
                          *(undefined8 *)pbVar44 = uVar56;
                        }
                        pbVar44 = pbVar44 + 0x10;
                        if (0x1f < uVar40) {
                          pbVar37 = pbVar44;
                          do {
                            pbVar3 = pbVar37 + 0x20;
                            uVar56 = *(undefined8 *)(pbVar37 + -uVar30);
                            pbVar44 = pbVar37 + 0x10;
                            *(undefined8 *)(pbVar37 + 8) = *(undefined8 *)(pbVar37 + -uVar30 + 8);
                            *(undefined8 *)pbVar37 = uVar56;
                            pbVar37 = pbVar44;
                          } while (pbVar3 <= pbVar6);
                        }
                      }
                      if (pbVar44 < pbVar6) {
                        do {
                          pbVar37 = pbVar44 + 1;
                          *pbVar44 = pbVar44[-uVar30];
                          pbVar44 = pbVar37;
                        } while (pbVar37 < pbVar6);
                      }
                      uVar26 = uVar40 + uVar43;
                      if (uVar26 == uVar29) goto LAB_25d2a0cb0;
                    }
                    uVar55 = (ulong)uVar26;
                    uVar30 = 0;
                    if ((puVar5 <= puVar49) ||
                       (puVar50 = puVar49, puVar32 = puVar35, puVar5 <= puVar53))
                    goto LAB_25d2a0d68;
                  } while( true );
                }
              }
            }
          }
        }
        goto LAB_25d2a0d60;
      }
      uVar30 = 0;
      bVar7 = *(byte *)(uStack_110 + (ulong)(uVar36 - 1));
      bVar15 = bVar7 >> 3;
      uVar29 = ((uint)bVar15 * 8 - (uint)(bVar7 >> 3)) + 0xc >> 3;
      if (uVar29 < 5) {
        uVar29 = 4;
      }
      if ((0xb7 < bVar7 - 8) || (uVar38 = uVar36 - uVar29, uVar36 < uVar29 || uVar38 == 0))
      goto LAB_25d2a0d68;
      uVar36 = 0;
      uVar29 = uVar38 * 8;
      local_f0 = 0xffffffffffffffff;
      uStack_e8 = 0;
      lVar34 = 7;
      puVar35 = local_d8;
      do {
        uVar36 = (*(uint *)(uStack_110 + (ulong)(uVar29 >> 3)) >> (ulong)(uVar29 & 7) &
                 ~(-1 << (ulong)bVar15)) + uVar36;
        if (uVar38 < uVar36) goto LAB_25d2a0d60;
        uVar29 = uVar29 + bVar15;
        puVar35[-2] = 0xffffffff;
        puVar35[-1] = 0xffffffff;
        *puVar35 = uVar36 * 8;
        lVar34 = lVar34 + -1;
        puVar35 = puVar35 + 4;
      } while (lVar34 != 0);
      if (-1 < (int)uVar38) goto LAB_25d2a02f8;
      goto LAB_25d2a0d60;
    }
  }
LAB_25d2a0d18:
  uVar30 = 0;
  uStack_148 = puVar49;
  uStack_138 = puVar35;
  uStack_128 = puVar53;
LAB_25d2a0d68:
  if (*_DAT_2618d7af8 != local_70) {
                    /* WARNING: Subroutine does not return */
    ___stack_chk_fail();
  }
  return uVar30;
LAB_25d2a0cb0:
  uStack_140 = SUB84(puVar51,0);
  uStack_13c = (undefined4)((ulong)puVar51 >> 0x20);
  puVar27 = (uint *)((long)puVar27 + (ulong)uVar13);
  uStack_138 = puVar35;
  uStack_148 = puVar49;
  uStack_128 = puVar53;
  if (uVar20 < uVar38) {
    if (((puVar49 <= puVar27) && (puVar51 <= (uint *)(uVar47 + puVar2[2]))) &&
       (puVar35 <= (uint *)((long)puVar45 + (ulong)puVar2[3]))) {
      uVar36 = 0;
      if (puVar53 <= puVar33 + puVar2[4]) {
        uVar36 = uVar29;
      }
      uVar30 = (ulong)uVar36;
      goto LAB_25d2a0d68;
    }
  }
  else if (((puVar49 == puVar27) && (puVar51 == (uint *)(uVar47 + puVar2[2]))) &&
          (puVar35 == (uint *)((long)puVar45 + (ulong)puVar2[3]))) {
    if (puVar53 != puVar33 + puVar2[4]) goto LAB_25d2a0d18;
LAB_25d2a0230:
    uVar30 = (ulong)uVar38;
    uVar55 = uVar30;
    if (uVar20 <= uVar38) goto LAB_25d2a0d68;
    goto LAB_25d2a005c;
  }
LAB_25d2a0d60:
  uVar30 = 0;
  goto LAB_25d2a0d68;
}


