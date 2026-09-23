// _msh_encode_buffer @25d2a0edc

/* WARNING: Removing unreachable block (ram,0x00025d2a2dbc) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

int _msh_encode_buffer(undefined1 *param_1,ulong param_2,undefined1 *param_3,ulong param_4,
                      long param_5,uint param_6)

{
  void *pvVar1;
  void *pvVar2;
  uint uVar3;
  long lVar4;
  int iVar5;
  long lVar6;
  undefined8 *puVar7;
  undefined8 *puVar8;
  ulong uVar9;
  undefined8 *puVar10;
  uint uVar11;
  uint uVar12;
  uint uVar13;
  uint uVar14;
  uint uVar15;
  ulong uVar16;
  undefined4 uVar17;
  int iVar18;
  void *pvVar19;
  ulong uVar20;
  ulong uVar21;
  uint uVar22;
  ulong uVar23;
  undefined8 uVar24;
  uint uVar25;
  undefined1 *puVar26;
  void *pvVar27;
  ulong uVar28;
  uint uVar29;
  uint uVar30;
  ulong uVar31;
  ulong uVar32;
  undefined1 *local_148;
  ulong local_140;
  undefined1 *puStack_138;
  undefined8 local_130;
  ulong local_128;
  long local_120;
  undefined8 uStack_118;
  undefined1 *local_110;
  ulong local_108;
  long local_100;
  ulong uStack_f8;
  long local_f0;
  ulong uStack_e8;
  long local_e0;
  ulong local_d8;
  long local_d0;
  undefined1 auStack_c8 [8];
  undefined1 local_c0 [8];
  undefined8 uStack_b8;
  undefined8 local_b0;
  uint uStack_a8;
  undefined4 uStack_a4;
  undefined4 local_a0;
  undefined4 uStack_9c;
  undefined4 uStack_98;
  undefined4 uStack_94;
  undefined4 local_90;
  undefined4 uStack_8c;
  undefined4 uStack_88;
  undefined4 uStack_84;
  undefined4 local_80;
  int iStack_7c;
  undefined8 uStack_78;
  ulong local_70;
  
  if (param_4 >> 0x1f != 0) {
    return 0;
  }
  if (0x7ffffffe < param_2) {
    param_2 = 0x7fffffff;
  }
  local_108 = 0;
  uStack_e8 = 0;
  local_d8 = 0;
  local_70 = 0;
  uStack_f8 = 0;
  uVar11 = (uint)param_4;
  local_140 = param_4 & 0xffffffff;
  local_130 = param_2 << 0x20;
  uStack_118 = 0x2156c;
  local_128 = param_5 + 0x1fU & 0xffffffffffffffe0;
  puVar26 = (undefined1 *)(local_128 + 0x2200);
  local_f0 = local_128 + 0x11800;
  local_100 = local_128 + 0x15800;
  local_e0 = local_128 + 0x19820;
  local_d0 = local_128 + 0x1d820;
  local_120 = local_128 + 0x2d820;
  local_c0 = (undefined1  [8])_UNK_25d300388;
  auStack_c8 = (undefined1  [8])_DAT_25d300380;
  local_b0 = _UNK_25d300398;
  uStack_b8 = _DAT_25d300390;
  uStack_a8 = 1;
  uStack_84 = 1;
  uStack_9c = (undefined4)_UNK_25d300388;
  uStack_98 = (undefined4)((ulong)_UNK_25d300388 >> 0x20);
  uStack_a4 = (undefined4)_DAT_25d300380;
  local_a0 = (undefined4)((ulong)_DAT_25d300380 >> 0x20);
  uStack_8c = (undefined4)_UNK_25d300398;
  uStack_88 = (undefined4)((ulong)_UNK_25d300398 >> 0x20);
  uStack_94 = (undefined4)_DAT_25d300390;
  local_90 = (undefined4)((ulong)_DAT_25d300390 >> 0x20);
  uStack_78 = 0x400000000000;
  local_80 = 0x4000;
  iStack_7c = 0x4000;
  uVar15 = 0x12;
  if (8 < param_6) {
    uVar15 = 0x15;
  }
  uVar13 = 0x24 - (int)LZCOUNT(uVar11 + 1);
  if (uVar13 <= uVar15) {
    uVar15 = uVar13;
  }
  pvVar19 = (void *)(local_128 + 0x4eda0);
  lVar6 = local_128 + 0x52da0;
  pvVar1 = pvVar19;
  if (param_6 < 2) {
    pvVar1 = (void *)0x0;
    lVar6 = local_128 + 0x4ed8c;
  }
  pvVar27 = (void *)(lVar6 + 0x1fU & 0xffffffffffffffe0);
  pvVar2 = (void *)0x0;
  if (param_6 != 0) {
    pvVar2 = pvVar27;
  }
  local_148 = param_3;
  puStack_138 = param_1;
  local_110 = puVar26;
  if (param_3 != (undefined1 *)0x0) {
    if (pvVar1 != (void *)0x0) {
      _bzero(pvVar19,0x4000);
    }
    if (pvVar2 != (void *)0x0) {
      _bzero(pvVar27,4L << ((ulong)uVar15 & 0x3f));
    }
  }
  if (param_4 == 0) {
    uVar15 = 0;
LAB_25d2a2cf8:
    if (uVar15 <= uVar11) goto LAB_25d2a2d64;
  }
  else {
    uVar31 = 0;
    uVar28 = (ulong)(0x40 - uVar15);
    local_70 = CONCAT44(local_70._4_4_,1);
    local_108 = CONCAT44(local_108._4_4_,1);
    *puVar26 = *param_3;
    uVar32 = 1;
    do {
      if (uVar11 < (int)uVar32 + 9U) {
LAB_25d2a2cdc:
        uVar31 = _MshEncoderFlush(&local_148,param_4);
        uVar15 = (uint)local_130;
        if ((uVar31 >> 0x1f & 1) == 0) goto LAB_25d2a2cf8;
        break;
      }
      if (4 < (int)param_6) {
        if (param_6 == 5) {
LAB_25d2a1610:
          uVar13 = (uint)uVar32;
          uVar29 = uVar13 - (int)uStack_b8;
          uVar12 = *(uint *)(param_3 + uVar32);
          uVar15 = uVar13;
          if (((*(uint *)(param_3 + uVar29) ^ uVar12) & 0xffff) == 0) {
            uVar12 = uVar11 - uVar13;
            uVar16 = 2;
            do {
              uVar14 = (uint)uVar16 + 8;
              if (uVar12 < uVar14) {
                if (uVar12 <= (uint)uVar16) goto LAB_25d2a1e4c;
                goto LAB_25d2a1de8;
              }
              lVar6 = uVar32 + uVar16;
              lVar4 = uVar29 + uVar16;
              uVar16 = (ulong)uVar14;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar29 = 0;
            uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
            uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
            uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
            uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
            uVar12 = (uVar14 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8;
            goto LAB_25d2a172c;
          }
          uVar29 = uVar13 - uStack_b8._4_4_;
          if (uVar12 == *(uint *)(param_3 + uVar29)) {
            uVar12 = uVar11 - uVar13;
            uVar16 = 4;
            do {
              uVar25 = (uint)uVar16;
              uVar14 = uVar25 + 8;
              if (uVar12 < uVar14) {
                if (uVar12 <= uVar25) goto LAB_25d2a1684;
                goto LAB_25d2a1e20;
              }
              lVar6 = uVar32 + uVar16;
              lVar4 = uVar29 + uVar16;
              uVar16 = (ulong)uVar14;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
            uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
            uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
            uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
            uVar25 = (uVar14 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8;
LAB_25d2a1684:
            uVar12 = uVar25;
            uVar29 = 0xffffffff;
            goto LAB_25d2a172c;
          }
          uVar29 = uVar13 - (int)local_b0;
          if (uVar12 == *(uint *)(param_3 + uVar29)) {
            uVar12 = uVar11 - uVar13;
            uVar16 = 4;
            do {
              uVar25 = (uint)uVar16;
              uVar14 = uVar25 + 8;
              if (uVar12 < uVar14) {
                if (uVar12 <= uVar25) goto LAB_25d2a1728;
                goto LAB_25d2a1e98;
              }
              lVar6 = uVar32 + uVar16;
              lVar4 = uVar29 + uVar16;
              uVar16 = (ulong)uVar14;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
            uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
            uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
            uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
            uVar25 = (uVar14 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8;
LAB_25d2a1728:
            uVar12 = uVar25;
            uVar29 = 0xfffffffe;
            goto LAB_25d2a172c;
          }
          goto LAB_25d2a17a8;
        }
        if (param_6 != 9) {
          return 0;
        }
LAB_25d2a2394:
        uVar13 = (uint)uVar32;
        uVar29 = uVar13 - (int)uStack_b8;
        uVar12 = *(uint *)(param_3 + uVar32);
        uVar15 = uVar13;
        if (((*(uint *)(param_3 + uVar29) ^ uVar12) & 0xffff) == 0) {
          uVar12 = uVar11 - uVar13;
          uVar16 = 2;
          do {
            uVar14 = (uint)uVar16 + 8;
            if (uVar12 < uVar14) {
              if (uVar12 <= (uint)uVar16) goto LAB_25d2a2128;
              goto LAB_25d2a20c4;
            }
            lVar6 = uVar32 + uVar16;
            lVar4 = uVar29 + uVar16;
            uVar16 = (ulong)uVar14;
          } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
          uVar29 = 0;
          uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
          uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
          uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
          uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
          uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
          uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
          uVar12 = (uVar14 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8;
          goto LAB_25d2a24b0;
        }
        uVar29 = uVar13 - uStack_b8._4_4_;
        if (uVar12 == *(uint *)(param_3 + uVar29)) {
          uVar12 = uVar11 - uVar13;
          uVar16 = 4;
          do {
            uVar25 = (uint)uVar16;
            uVar14 = uVar25 + 8;
            if (uVar12 < uVar14) {
              if (uVar12 <= uVar25) goto LAB_25d2a2408;
              goto LAB_25d2a20fc;
            }
            lVar6 = uVar32 + uVar16;
            lVar4 = uVar29 + uVar16;
            uVar16 = (ulong)uVar14;
          } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
          uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
          uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
          uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
          uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
          uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
          uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
          uVar25 = (uVar14 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8;
LAB_25d2a2408:
          uVar12 = uVar25;
          uVar29 = 0xffffffff;
          goto LAB_25d2a24b0;
        }
        uVar29 = uVar13 - (int)local_b0;
        if (uVar12 == *(uint *)(param_3 + uVar29)) {
          uVar12 = uVar11 - uVar13;
          uVar16 = 4;
          do {
            uVar25 = (uint)uVar16;
            uVar14 = uVar25 + 8;
            if (uVar12 < uVar14) {
              if (uVar12 <= uVar25) goto LAB_25d2a24ac;
              goto LAB_25d2a2174;
            }
            lVar6 = uVar32 + uVar16;
            lVar4 = uVar29 + uVar16;
            uVar16 = (ulong)uVar14;
          } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
          uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
          uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
          uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
          uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
          uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
          uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
          uVar25 = (uVar14 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8;
LAB_25d2a24ac:
          uVar12 = uVar25;
          uVar29 = 0xfffffffe;
          goto LAB_25d2a24b0;
        }
        goto LAB_25d2a2528;
      }
      if (param_6 != 0) {
        if (param_6 != 1) {
          return 0;
        }
LAB_25d2a1210:
        uVar15 = (uint)uVar32;
        uVar13 = uVar15 - (int)uStack_b8;
        if (*(short *)(param_3 + uVar32) == *(short *)(param_3 + uVar13)) {
          uVar12 = uVar11 - uVar15;
          uVar16 = 2;
          do {
            uVar29 = (uint)uVar16 + 8;
            if (uVar12 < uVar29) {
              uVar20 = uVar16;
              if (uVar12 <= (uint)uVar16) goto LAB_25d2a126c;
              goto LAB_25d2a1174;
            }
            lVar6 = uVar32 + uVar16;
            lVar4 = uVar13 + uVar16;
            uVar16 = (ulong)uVar29;
          } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
          uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
          uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
          uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
          uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
          uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
          uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
          uVar20 = (ulong)((uVar29 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8);
          goto LAB_25d2a126c;
        }
        goto LAB_25d2a1278;
      }
      uVar32 = (ulong)(uint)(iStack_7c + (int)local_70);
      uVar13 = iStack_7c + (int)local_70 + 9;
      iVar5 = (int)local_70;
LAB_25d2a2c7c:
      if (uVar11 < uVar13) goto LAB_25d2a2cdc;
      uVar15 = (uint)uStack_e8;
      if ((uint)uStack_e8 <= (uint)uStack_f8) {
        uVar15 = (uint)uStack_f8;
      }
      iVar18 = iStack_7c;
      if (iStack_7c < 0x28 || 0x3fff < uVar15) {
        iVar18 = 0;
      }
      iVar5 = _MshEncoderFlush(&local_148,iVar18 + iVar5);
    } while (-1 < iVar5);
  }
  if ((uint)param_2 < uVar11 + 5) {
    return 0;
  }
  if ((4 < local_130._4_4_) && (puStack_138 != (undefined1 *)0x0)) {
    *puStack_138 = 0;
    *(uint *)(puStack_138 + 1) = uVar11;
  }
  uVar15 = uVar11 + 5;
  local_130 = CONCAT44(local_130._4_4_,uVar15);
  if ((uVar15 <= local_130._4_4_) && (puStack_138 != (undefined1 *)0x0)) {
    _memcpy(puStack_138 + 5,param_3,param_4);
    uVar15 = (uint)local_130;
  }
LAB_25d2a2d64:
  if ((uint)param_2 <= uVar15) {
    return 0;
  }
  puStack_138[uVar15] = 0xff;
  return uVar15 + 1;
  while (uVar16 = uVar16 + 1, uVar12 != uVar16) {
LAB_25d2a1de8:
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar29 + (int)uVar16]) goto LAB_25d2a1e4c;
  }
  uVar29 = 0;
  goto LAB_25d2a172c;
LAB_25d2a1e4c:
  uVar12 = (uint)uVar16;
  uVar29 = 0;
  goto LAB_25d2a172c;
  while (uVar16 = uVar16 + 1, uVar12 != uVar16) {
LAB_25d2a1e20:
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar29 + (int)uVar16]) {
      uVar29 = 0xffffffff;
      goto LAB_25d2a1f48;
    }
  }
  uVar29 = 0xffffffff;
LAB_25d2a172c:
  if (uVar12 != 0) goto LAB_25d2a1738;
LAB_25d2a17a8:
  uVar20 = *(ulong *)(param_3 + uVar32);
  uVar21 = uVar20 * -0x66a26834b3e24f00 >> (uVar28 & 0x3f);
  uVar23 = uVar20 * -0x6834b3e24f000000 >> (uVar28 & 0x3f);
  uVar22 = (uint)uVar20 * 0x3779b100 >> 0x14;
  uVar29 = *(uint *)((long)pvVar2 + uVar21 * 4);
  uVar25 = *(uint *)((long)pvVar2 + uVar23 * 4);
  uVar14 = *(uint *)((long)pvVar1 + (ulong)uVar22 * 4);
  uVar30 = (uint)uVar31;
  uVar12 = uVar30 + 1;
  uVar16 = (ulong)uVar12;
  uVar31 = uVar16;
  if (uVar12 < uVar13) {
    iVar5 = ~uVar30 + uVar13;
    do {
      uVar17 = (undefined4)uVar16;
      *(undefined4 *)
       ((long)pvVar19 + (ulong)((uint)(*(int *)(param_3 + uVar16) * 0x3779b100) >> 0x14) * 4) =
           uVar17;
      lVar6 = *(long *)(param_3 + uVar16);
      *(undefined4 *)((long)pvVar27 + ((ulong)(lVar6 * -0x6834b3e24f000000) >> (uVar28 & 0x3f)) * 4)
           = uVar17;
      *(undefined4 *)((long)pvVar27 + ((ulong)(lVar6 * -0x66a26834b3e24f00) >> (uVar28 & 0x3f)) * 4)
           = uVar17;
      uVar16 = uVar16 + 1;
      iVar5 = iVar5 + -1;
      uVar31 = uVar32;
    } while (iVar5 != 0);
  }
  uVar16 = *(ulong *)(param_3 + uVar29);
  uVar9 = *(ulong *)(param_3 + uVar25);
  uVar24 = *(undefined8 *)(param_3 + uVar14);
  *(uint *)((long)pvVar1 + (ulong)uVar22 * 4) = uVar13;
  *(uint *)((long)pvVar2 + uVar23 * 4) = uVar13;
  *(uint *)((long)pvVar2 + uVar21 * 4) = uVar13;
  if (((uVar16 ^ uVar20) & 0xffffffffffffff) == 0) {
    uVar25 = uVar13 - uVar29;
    uVar12 = uVar11 - uVar13;
    uVar16 = 7;
    do {
      uVar14 = (uint)uVar16 + 8;
      if (uVar12 < uVar14) {
        uVar32 = uVar16;
        if (uVar12 <= (uint)uVar16) goto LAB_25d2a1b68;
        goto LAB_25d2a1e60;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar29 + uVar16;
      uVar16 = (ulong)uVar14;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar14 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a1b68:
    uVar14 = (uint)uVar32;
    if (uVar14 != 0) {
      if (((uVar25 + 8 <= uVar13) && (uVar12 = uVar13 - (int)local_70, 0 < (int)uVar12)) &&
         (uVar32 = *(ulong *)((long)(param_3 + (uVar13 - 8)) - (ulong)uVar25) ^
                   *(ulong *)(param_3 + (uVar13 - 8)), uVar32 >> 0x38 == 0)) {
        uVar15 = (uint)((ulong)LZCOUNT(uVar32 | 1) >> 3);
        if (uVar12 <= uVar15) {
          uVar15 = uVar12;
        }
        uVar14 = uVar15 + uVar14;
        uVar13 = uVar13 - uVar15;
        goto LAB_25d2a1d20;
      }
      uVar29 = uVar25;
      uVar12 = uVar14;
      if (0x27 < (int)uVar14) goto LAB_25d2a1738;
      iVar5 = 0;
      if (uVar25 != 0) {
        iVar5 = 0x24 - (int)LZCOUNT(uVar25 + 7);
      }
      uVar15 = uVar13 + 1;
      if (*(short *)(param_3 + uVar15) == *(short *)(param_3 + (uVar15 - (int)uStack_b8))) {
        uVar22 = uVar11 - uVar15;
        uVar29 = uVar13 + 3;
        uVar12 = uVar29 - (int)uStack_b8;
        uVar32 = 2;
        do {
          uVar30 = (uint)uVar32 + 8;
          if (uVar22 < uVar30) {
            uVar16 = uVar32;
            if (uVar22 <= (uint)uVar32) goto LAB_25d2a1c40;
            goto LAB_25d2a1f58;
          }
          lVar6 = uVar15 + uVar32;
          lVar4 = (uVar15 - (int)uStack_b8) + uVar32;
          uVar12 = uVar12 + 8;
          uVar29 = uVar29 + 8;
          uVar32 = (ulong)uVar30;
        } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
        uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
        uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
        uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
        uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
        uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
        uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
        uVar16 = (ulong)((uVar30 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a1c40:
        uVar12 = (uint)uVar16;
        if ((uVar12 == 0) || (iVar5 <= (int)((uVar14 - uVar12) * 4 + 4))) goto LAB_25d2a1c58;
LAB_25d2a1cfc:
        uVar29 = 0;
      }
      else {
LAB_25d2a1c58:
        uVar12 = *(uint *)((long)pvVar27 +
                          (*(ulong *)(param_3 + uVar15) * -0x66a26834b3e24f00 >> (uVar28 & 0x3f)) *
                          4);
        if (((*(ulong *)(param_3 + uVar12) ^ *(ulong *)(param_3 + uVar15)) & 0xffffffffffffff) == 0)
        {
          uVar29 = uVar15 - uVar12;
          uVar30 = uVar11 - uVar15;
          uVar32 = 7;
          uVar22 = uVar13;
          do {
            uVar22 = uVar22 + 8;
            uVar3 = (uint)uVar32 + 8;
            if (uVar30 < uVar3) {
              uVar16 = uVar32;
              if (uVar30 <= (uint)uVar32) goto LAB_25d2a1da4;
              goto LAB_25d2a1f90;
            }
            lVar6 = uVar15 + uVar32;
            lVar4 = uVar12 + uVar32;
            uVar32 = (ulong)uVar3;
          } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
          uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
          uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
          uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
          uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
          uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
          uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
          uVar16 = (ulong)((uVar3 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a1da4:
          uVar12 = (uint)uVar16;
          if (uVar12 != 0) {
            iVar18 = 0;
            if (uVar29 != 0) {
              iVar18 = 0x24 - (int)LZCOUNT(uVar29 + 7);
            }
            if ((int)(iVar18 + (uVar14 - uVar12) * 4 + 4) < iVar5) goto LAB_25d2a1738;
          }
        }
        uVar15 = uVar13 + 2;
        if (((*(uint *)(param_3 + (uVar15 - (int)uStack_b8)) ^ *(uint *)(param_3 + uVar15)) &
            0xffffff) == 0) {
          uVar22 = uVar11 - uVar15;
          uVar29 = uVar13 + 5;
          uVar12 = uVar29 - (int)uStack_b8;
          uVar32 = 3;
          do {
            uVar30 = (uint)uVar32 + 8;
            if (uVar22 < uVar30) {
              uVar16 = uVar32;
              if (uVar22 <= (uint)uVar32) goto LAB_25d2a1ce4;
              goto LAB_25d2a1fcc;
            }
            lVar6 = uVar15 + uVar32;
            lVar4 = (uVar15 - (int)uStack_b8) + uVar32;
            uVar12 = uVar12 + 8;
            uVar29 = uVar29 + 8;
            uVar32 = (ulong)uVar30;
          } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
          uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
          uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
          uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
          uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
          uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
          uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
          uVar16 = (ulong)((uVar30 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a1ce4:
          uVar12 = (uint)uVar16;
          if ((uVar12 != 0) && ((int)((uVar14 - uVar12) * 4 + 8) < iVar5)) goto LAB_25d2a1cfc;
        }
LAB_25d2a1d20:
        uVar29 = uVar25;
        uVar15 = uVar13;
        uVar12 = uVar14;
        if (uVar14 == 0) goto LAB_25d2a1d2c;
      }
LAB_25d2a1738:
      uVar13 = 4;
      if ((int)uVar29 < 1) {
        uVar13 = -uVar29;
      }
      uStack_a8 = uVar29;
      uVar17 = *(undefined4 *)(auStack_c8 + (ulong)(uVar13 + 4) * 4);
      lVar6 = (ulong)uVar13 * 4;
      uVar24 = *(undefined8 *)(auStack_c8 + lVar6);
      *(undefined8 *)(local_c0 + lVar6 + 4) = *(undefined8 *)(local_c0 + lVar6);
      *(undefined8 *)(auStack_c8 + lVar6 + 4) = uVar24;
      uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar17);
      uVar32 = local_70 & 0xffffffff;
      uVar14 = uVar15 - (int)local_70;
      iVar5 = (int)local_70;
      if (uVar14 != 0) {
        if (uVar14 == 1) {
          iVar5 = (int)local_70 + 1;
          local_70 = CONCAT44(local_70._4_4_,iVar5);
          uVar16 = local_108 & 0xffffffff;
          local_108 = CONCAT44(local_108._4_4_,(int)local_108 + 1);
          local_110[uVar16] = local_148[uVar32];
          iStack_7c = iStack_7c + -1;
        }
        else {
          if ((uint)local_140 < uVar15 + 0xf) {
            _memcpy(local_110 + (local_108 & 0xffffffff),local_148 + uVar32,(ulong)uVar14);
          }
          else {
            puVar7 = (undefined8 *)(local_110 + (local_108 & 0xffffffff));
            puVar10 = (undefined8 *)(local_148 + uVar32);
            do {
              puVar8 = puVar10 + 2;
              uVar24 = *puVar10;
              puVar7[1] = puVar10[1];
              *puVar7 = uVar24;
              puVar7 = puVar7 + 2;
              puVar10 = puVar8;
            } while (puVar8 < local_148 + uVar15);
          }
          iVar5 = (int)local_70 + uVar14;
          iStack_7c = iStack_7c - uVar14;
          local_108 = CONCAT44(local_108._4_4_,(int)local_108 + uVar14);
        }
      }
      iVar5 = iVar5 + uVar12;
      local_70 = CONCAT44(local_70._4_4_,iVar5);
      if ((int)uVar29 < 1) {
        uVar29 = 7;
      }
      else {
        uVar29 = uVar29 + 7;
        uVar25 = 0x1c - (int)LZCOUNT(uVar29);
        *(byte *)(local_e0 + (local_d8 & 0xffffffff)) = (byte)uVar29 & 7 | (char)uVar25 * '\b';
        uVar32 = local_d8 & 0xffffffff;
        local_d8 = CONCAT44(local_d8._4_4_,(int)local_d8 + 1);
        *(uint *)(local_d0 + uVar32 * 4) =
             (uVar29 >> 3 & (-1 << (ulong)(uVar25 & 0x1f) ^ 0xffffffffU)) +
             (1 << (ulong)(uVar25 & 0x1f));
        iStack_7c = iStack_7c + -5;
        uVar29 = 0x1f;
      }
      uVar25 = uVar14 - 3;
      if (2 < uVar14) {
        uVar14 = uVar25;
        if (0xfe < uVar25) {
          uVar14 = 0xff;
        }
        uVar22 = (uint)uStack_f8 + 1;
        *(char *)(local_100 + (uStack_f8 & 0xffffffff)) = (char)uVar14;
        iVar18 = iStack_7c + -1;
        if (0xfe < uVar25) {
          *(uint *)(local_100 + (ulong)uVar22) = uVar25;
          uVar22 = (uint)uStack_f8 + 5;
          iVar18 = iStack_7c + -5;
        }
        iStack_7c = iVar18;
        uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar22);
        uVar14 = 3;
      }
      uVar25 = uVar12 - 2;
      uVar22 = uVar25 - uVar29;
      if (uVar29 <= uVar25) {
        uVar25 = uVar22;
        if (0xfe < uVar22) {
          uVar25 = 0xff;
        }
        uVar30 = (uint)uStack_f8 + 1;
        *(char *)(local_100 + (uStack_f8 & 0xffffffff)) = (char)uVar25;
        iVar18 = iStack_7c + -1;
        if (0xfe < uVar22) {
          *(uint *)(local_100 + (ulong)uVar30) = uVar22;
          uVar30 = (uint)uStack_f8 + 5;
          iVar18 = iStack_7c + -5;
        }
        iStack_7c = iVar18;
        uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar30);
        uVar25 = uVar29;
      }
      uVar32 = uStack_e8 & 0xffffffff;
      uVar29 = (uint)uStack_e8 + 1;
      uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar29);
      *(char *)(local_f0 + uVar32) = (char)uVar14 * '@' + (char)(uVar13 << 3) + (char)uVar25;
      if (uVar29 <= (uint)uStack_f8) {
        uVar29 = (uint)uStack_f8;
      }
      iVar18 = iStack_7c + -1;
      if (0x3fff < uVar29) {
        iVar18 = 0;
      }
      iStack_7c = iStack_7c + -1;
      uStack_78 = CONCAT44(iVar18 + iVar5,(undefined4)uStack_78);
      uVar12 = uVar12 + uVar15;
      uVar15 = iVar18 + iVar5;
      goto LAB_25d2a1d40;
    }
  }
  else if (((uVar9 ^ uVar20) & 0xffffffffff) == 0) {
    uVar12 = uVar11 - uVar13;
    uVar16 = 5;
    do {
      uVar29 = (uint)uVar16 + 8;
      if (uVar12 < uVar29) {
        uVar32 = uVar16;
        if (uVar12 <= (uint)uVar16) goto LAB_25d2a1b44;
        goto LAB_25d2a1ed4;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar25 + uVar16;
      uVar16 = (ulong)uVar29;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar29 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a1b44:
    uVar12 = (uint)uVar32;
    if (5 < uVar12) {
      uVar12 = 6;
    }
    uVar12 = *(uint *)(&_ZL14MshFilterMatchjj_maxDistance + (ulong)uVar12 * 4);
LAB_25d2a1b60:
    uVar25 = uVar13 - uVar25;
    if (uVar25 < uVar12) goto LAB_25d2a1b68;
  }
  else if ((((uint)uVar24 ^ (uint)uVar20) & 0xffffff) == 0) {
    uVar12 = uVar11 - uVar13;
    uVar16 = 3;
    do {
      uVar29 = (uint)uVar16 + 8;
      if (uVar12 < uVar29) {
        uVar32 = uVar16;
        if (uVar12 <= (uint)uVar16) goto LAB_25d2a18a4;
        goto LAB_25d2a1f14;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar14 + uVar16;
      uVar16 = (ulong)uVar29;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar29 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a18a4:
    uVar12 = (uint)uVar32;
    if (5 < uVar12) {
      uVar12 = 6;
    }
    uVar12 = *(uint *)(&_ZL14MshFilterMatchjj_maxDistance + (ulong)uVar12 * 4);
    uVar25 = uVar14;
    goto LAB_25d2a1b60;
  }
LAB_25d2a1d2c:
  uVar13 = uVar13 + (uVar13 - (int)local_70 >> 8);
  uVar31 = (ulong)uVar13;
  uVar12 = uVar13 + 1;
  uVar15 = uStack_78._4_4_;
  iVar5 = (int)local_70;
LAB_25d2a1d40:
  uVar32 = (ulong)uVar12;
  uVar13 = uVar12 + 9;
  if (uVar15 <= uVar12 || uVar11 < uVar13) goto LAB_25d2a2c7c;
  goto LAB_25d2a1610;
LAB_25d2a1e98:
  if (param_3[uVar13 + (int)uVar16] == param_3[uVar29 + (int)uVar16]) goto code_r0x00025d2a1eb0;
  uVar29 = 0xfffffffe;
LAB_25d2a1f48:
  uVar12 = (uint)uVar16;
  goto LAB_25d2a172c;
code_r0x00025d2a1eb0:
  uVar16 = uVar16 + 1;
  if (uVar12 == uVar16) goto code_r0x00025d2a1ebc;
  goto LAB_25d2a1e98;
code_r0x00025d2a1ebc:
  uVar29 = 0xfffffffe;
  goto LAB_25d2a172c;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a1e60:
    uVar32 = uVar16;
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar29 + (int)uVar16]) break;
  }
  goto LAB_25d2a1b68;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a1ed4:
    uVar32 = uVar16;
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar25 + (int)uVar16]) break;
  }
  goto LAB_25d2a1b44;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a1f14:
    uVar32 = uVar16;
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar14 + (int)uVar16]) break;
  }
  goto LAB_25d2a18a4;
  while( true ) {
    uVar32 = uVar32 + 1;
    uVar12 = uVar12 + 1;
    uVar29 = uVar29 + 1;
    uVar16 = (ulong)uVar22;
    if (uVar22 == uVar32) break;
LAB_25d2a1f58:
    uVar16 = uVar32;
    if (param_3[uVar29] != param_3[uVar12]) break;
  }
  goto LAB_25d2a1c40;
  while( true ) {
    uVar32 = uVar32 + 1;
    uVar22 = uVar22 + 1;
    uVar16 = (ulong)uVar30;
    if (uVar30 == uVar32) break;
LAB_25d2a1f90:
    uVar16 = uVar32;
    if (param_3[uVar22] != param_3[uVar12 + (int)uVar32]) break;
  }
  goto LAB_25d2a1da4;
  while( true ) {
    uVar32 = uVar32 + 1;
    uVar12 = uVar12 + 1;
    uVar29 = uVar29 + 1;
    uVar16 = (ulong)uVar22;
    if (uVar22 == uVar32) break;
LAB_25d2a1fcc:
    uVar16 = uVar32;
    if (param_3[uVar29] != param_3[uVar12]) break;
  }
  goto LAB_25d2a1ce4;
  while (uVar16 = uVar16 + 1, uVar12 != uVar16) {
LAB_25d2a20c4:
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar29 + (int)uVar16]) goto LAB_25d2a2128;
  }
  uVar29 = 0;
  goto LAB_25d2a24b0;
LAB_25d2a2128:
  uVar12 = (uint)uVar16;
  uVar29 = 0;
  goto LAB_25d2a24b0;
  while (uVar16 = uVar16 + 1, uVar12 != uVar16) {
LAB_25d2a20fc:
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar29 + (int)uVar16]) {
      uVar29 = 0xffffffff;
      goto LAB_25d2a2224;
    }
  }
  uVar29 = 0xffffffff;
LAB_25d2a24b0:
  if (uVar12 != 0) goto LAB_25d2a24b8;
LAB_25d2a2528:
  uVar20 = *(ulong *)(param_3 + uVar32);
  uVar21 = uVar20 * -0x66a26834b3e24f00 >> (uVar28 & 0x3f);
  uVar23 = uVar20 * -0x6834b3e24f000000 >> (uVar28 & 0x3f);
  uVar22 = (uint)uVar20 * 0x3779b100 >> 0x14;
  uVar29 = *(uint *)((long)pvVar2 + uVar21 * 4);
  uVar25 = *(uint *)((long)pvVar2 + uVar23 * 4);
  uVar14 = *(uint *)((long)pvVar1 + (ulong)uVar22 * 4);
  uVar30 = (uint)uVar31;
  uVar12 = uVar30 + 1;
  uVar16 = (ulong)uVar12;
  uVar31 = uVar16;
  if (uVar12 < uVar13) {
    iVar5 = ~uVar30 + uVar13;
    do {
      uVar17 = (undefined4)uVar16;
      *(undefined4 *)
       ((long)pvVar19 + (ulong)((uint)(*(int *)(param_3 + uVar16) * 0x3779b100) >> 0x14) * 4) =
           uVar17;
      lVar6 = *(long *)(param_3 + uVar16);
      *(undefined4 *)((long)pvVar27 + ((ulong)(lVar6 * -0x6834b3e24f000000) >> (uVar28 & 0x3f)) * 4)
           = uVar17;
      *(undefined4 *)((long)pvVar27 + ((ulong)(lVar6 * -0x66a26834b3e24f00) >> (uVar28 & 0x3f)) * 4)
           = uVar17;
      uVar16 = uVar16 + 1;
      iVar5 = iVar5 + -1;
      uVar31 = uVar32;
    } while (iVar5 != 0);
  }
  uVar9 = *(ulong *)(param_3 + uVar29);
  uVar16 = *(ulong *)(param_3 + uVar25);
  uVar24 = *(undefined8 *)(param_3 + uVar14);
  *(uint *)((long)pvVar1 + (ulong)uVar22 * 4) = uVar13;
  *(uint *)((long)pvVar2 + uVar23 * 4) = uVar13;
  *(uint *)((long)pvVar2 + uVar21 * 4) = uVar13;
  if (((uVar9 ^ uVar20) & 0xffffffffffffff) == 0) {
    uVar25 = uVar13 - uVar29;
    uVar12 = uVar11 - uVar13;
    uVar16 = 7;
    do {
      uVar14 = (uint)uVar16 + 8;
      if (uVar12 < uVar14) {
        uVar32 = uVar16;
        if (uVar12 <= (uint)uVar16) goto LAB_25d2a28e8;
        goto LAB_25d2a213c;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar29 + uVar16;
      uVar16 = (ulong)uVar14;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar14 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a28e8:
    uVar14 = (uint)uVar32;
    if (uVar14 != 0) {
      if (((uVar13 < uVar25 + 8) || (uVar12 = uVar13 - (int)local_70, (int)uVar12 < 1)) ||
         (uVar32 = *(ulong *)((long)(param_3 + (uVar13 - 8)) - (ulong)uVar25) ^
                   *(ulong *)(param_3 + (uVar13 - 8)), uVar32 >> 0x38 != 0)) {
        uVar29 = uVar25;
        uVar12 = uVar14;
        if ((int)uVar14 < 0x28) {
          iVar5 = 0;
          if (uVar25 != 0) {
            iVar5 = 0x24 - (int)LZCOUNT(uVar25 + 7);
          }
          uVar15 = uVar13 + 1;
          uVar32 = (ulong)uVar15;
          if (*(short *)(param_3 + uVar15) == *(short *)(param_3 + (uVar15 - (int)uStack_b8))) {
            uVar22 = uVar11 - uVar15;
            uVar12 = uVar13 + 3;
            uVar29 = uVar12 - (int)uStack_b8;
            uVar16 = 2;
            do {
              uVar30 = (uint)uVar16 + 8;
              if (uVar22 < uVar30) {
                uVar20 = uVar16;
                if (uVar22 <= (uint)uVar16) goto LAB_25d2a29c4;
                goto LAB_25d2a2234;
              }
              lVar6 = uVar32 + uVar16;
              lVar4 = (uVar15 - (int)uStack_b8) + uVar16;
              uVar29 = uVar29 + 8;
              uVar12 = uVar12 + 8;
              uVar16 = (ulong)uVar30;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar16 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar16 = (uVar16 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar16 & 0x5555555555555555) << 1;
            uVar16 = (uVar16 & 0xcccccccccccccccc) >> 2 | (uVar16 & 0x3333333333333333) << 2;
            uVar16 = (uVar16 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar16 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar16 = (uVar16 & 0xff00ff00ff00ff00) >> 8 | (uVar16 & 0xff00ff00ff00ff) << 8;
            uVar16 = (uVar16 & 0xffff0000ffff0000) >> 0x10 | (uVar16 & 0xffff0000ffff) << 0x10;
            uVar20 = (ulong)((uVar30 + ((uint)LZCOUNT(uVar16 >> 0x20 | uVar16 << 0x20) >> 3)) - 8);
LAB_25d2a29c4:
            uVar12 = (uint)uVar20;
            if ((uVar12 != 0) && ((int)((uVar14 - uVar12) * 4 + 4) < iVar5)) {
              uVar29 = 0;
              goto LAB_25d2a24b8;
            }
          }
          uVar20 = *(ulong *)(param_3 + uVar32);
          uVar21 = uVar20 * -0x66a26834b3e24f00 >> (uVar28 & 0x3f);
          uVar23 = uVar20 * -0x6834b3e24f000000 >> (uVar28 & 0x3f);
          uVar3 = (uint)uVar20 * 0x3779b100 >> 0x14;
          uVar22 = *(uint *)((long)pvVar2 + uVar21 * 4);
          uVar30 = *(uint *)((long)pvVar2 + uVar23 * 4);
          uVar29 = *(uint *)((long)pvVar1 + (ulong)uVar3 * 4);
          iVar18 = (int)uVar31;
          uVar12 = iVar18 + 1;
          uVar16 = (ulong)uVar12;
          uVar31 = uVar16;
          if (uVar12 < uVar15) {
            iVar18 = uVar13 - iVar18;
            do {
              uVar17 = (undefined4)uVar16;
              *(undefined4 *)
               ((long)pvVar19 + (ulong)((uint)(*(int *)(param_3 + uVar16) * 0x3779b100) >> 0x14) * 4
               ) = uVar17;
              lVar6 = *(long *)(param_3 + uVar16);
              *(undefined4 *)
               ((long)pvVar27 + ((ulong)(lVar6 * -0x6834b3e24f000000) >> (uVar28 & 0x3f)) * 4) =
                   uVar17;
              *(undefined4 *)
               ((long)pvVar27 + ((ulong)(lVar6 * -0x66a26834b3e24f00) >> (uVar28 & 0x3f)) * 4) =
                   uVar17;
              uVar16 = uVar16 + 1;
              iVar18 = iVar18 + -1;
              uVar31 = uVar32;
            } while (iVar18 != 0);
          }
          uVar9 = *(ulong *)(param_3 + uVar22);
          uVar16 = *(ulong *)(param_3 + uVar30);
          uVar24 = *(undefined8 *)(param_3 + uVar29);
          *(uint *)((long)pvVar1 + (ulong)uVar3 * 4) = uVar15;
          *(uint *)((long)pvVar2 + uVar23 * 4) = uVar15;
          *(uint *)((long)pvVar2 + uVar21 * 4) = uVar15;
          if (((uVar9 ^ uVar20) & 0xffffffffffffff) == 0) {
            uVar29 = uVar15 - uVar22;
            uVar30 = uVar11 - uVar15;
            uVar16 = 7;
            uVar12 = uVar13;
            do {
              uVar12 = uVar12 + 8;
              uVar3 = (uint)uVar16 + 8;
              if (uVar30 < uVar3) {
                uVar32 = uVar16;
                if (uVar30 <= (uint)uVar16) goto LAB_25d2a2bec;
                goto LAB_25d2a226c;
              }
              lVar6 = uVar32 + uVar16;
              lVar4 = uVar22 + uVar16;
              uVar16 = (ulong)uVar3;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
            uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
            uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
            uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
            uVar32 = (ulong)((uVar3 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a2bec:
            uVar12 = (uint)uVar32;
            if (uVar12 != 0) {
              iVar18 = 0;
              if (uVar29 != 0) {
                iVar18 = 0x24 - (int)LZCOUNT(uVar29 + 7);
              }
              if ((int)(iVar18 + (uVar14 - uVar12) * 4 + 4) < iVar5) goto LAB_25d2a24b8;
            }
          }
          else if (((uVar16 ^ uVar20) & 0xffffffffff) == 0) {
            uVar29 = uVar11 - uVar15;
            uVar12 = uVar13 + 6;
            uVar16 = 5;
            do {
              uVar22 = (uint)uVar16 + 8;
              if (uVar29 < uVar22) {
                uVar32 = uVar16;
                if (uVar29 <= (uint)uVar16) goto LAB_25d2a2bc8;
                goto LAB_25d2a22e0;
              }
              lVar6 = uVar32 + uVar16;
              lVar4 = uVar30 + uVar16;
              uVar12 = uVar12 + 8;
              uVar16 = (ulong)uVar22;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
            uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
            uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
            uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
            uVar32 = (ulong)((uVar22 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a2bc8:
            uVar12 = (uint)uVar32;
            if (5 < uVar12) {
              uVar12 = 6;
            }
            uVar29 = uVar15 - uVar30;
            if (uVar29 < *(uint *)(&_ZL14MshFilterMatchjj_maxDistance + (ulong)uVar12 * 4))
            goto LAB_25d2a2bec;
          }
          else if ((((uint)uVar24 ^ (uint)uVar20) & 0xffffff) == 0) {
            uVar22 = uVar11 - uVar15;
            uVar12 = uVar13 + 4;
            uVar16 = 3;
            do {
              uVar30 = (uint)uVar16 + 8;
              if (uVar22 < uVar30) {
                uVar32 = uVar16;
                if (uVar22 <= (uint)uVar16) goto LAB_25d2a2ae8;
                goto LAB_25d2a231c;
              }
              lVar6 = uVar15 + uVar16;
              lVar4 = uVar29 + uVar16;
              uVar12 = uVar12 + 8;
              uVar16 = (ulong)uVar30;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
            uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
            uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
            uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
            uVar32 = (ulong)((uVar30 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a2ae8:
            uVar12 = (uint)uVar32;
            if (5 < uVar12) {
              uVar12 = 6;
            }
            uVar29 = uVar15 - uVar29;
            if (uVar29 < *(uint *)(&_ZL14MshFilterMatchjj_maxDistance + (ulong)uVar12 * 4))
            goto LAB_25d2a2bec;
          }
          uVar15 = uVar13 + 2;
          if (((*(uint *)(param_3 + (uVar15 - (int)uStack_b8)) ^ *(uint *)(param_3 + uVar15)) &
              0xffffff) == 0) {
            uVar22 = uVar11 - uVar15;
            uVar29 = uVar13 + 5;
            uVar12 = uVar29 - (int)uStack_b8;
            uVar32 = 3;
            do {
              uVar30 = (uint)uVar32 + 8;
              if (uVar22 < uVar30) {
                uVar16 = uVar32;
                if (uVar22 <= (uint)uVar32) goto LAB_25d2a2098;
                goto LAB_25d2a22a8;
              }
              lVar6 = uVar15 + uVar32;
              lVar4 = (uVar15 - (int)uStack_b8) + uVar32;
              uVar12 = uVar12 + 8;
              uVar29 = uVar29 + 8;
              uVar32 = (ulong)uVar30;
            } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
            uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
            uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
            uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
            uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
            uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
            uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
            uVar16 = (ulong)((uVar30 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a2098:
            uVar12 = (uint)uVar16;
            if ((uVar12 != 0) && ((int)((uVar14 - uVar12) * 4 + 8) < iVar5)) {
              uVar29 = 0;
              goto LAB_25d2a24b8;
            }
          }
          goto LAB_25d2a2c48;
        }
      }
      else {
        uVar15 = (uint)((ulong)LZCOUNT(uVar32 | 1) >> 3);
        if (uVar12 <= uVar15) {
          uVar15 = uVar12;
        }
        uVar14 = uVar15 + uVar14;
        uVar13 = uVar13 - uVar15;
LAB_25d2a2c48:
        uVar29 = uVar25;
        uVar15 = uVar13;
        uVar12 = uVar14;
        if (uVar14 == 0) goto LAB_25d2a2c58;
      }
LAB_25d2a24b8:
      uVar13 = 4;
      if ((int)uVar29 < 1) {
        uVar13 = -uVar29;
      }
      uStack_a8 = uVar29;
      uVar17 = *(undefined4 *)(auStack_c8 + (ulong)(uVar13 + 4) * 4);
      lVar6 = (ulong)uVar13 * 4;
      uVar24 = *(undefined8 *)(auStack_c8 + lVar6);
      *(undefined8 *)(local_c0 + lVar6 + 4) = *(undefined8 *)(local_c0 + lVar6);
      *(undefined8 *)(auStack_c8 + lVar6 + 4) = uVar24;
      uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar17);
      uVar32 = local_70 & 0xffffffff;
      uVar14 = uVar15 - (int)local_70;
      iVar5 = (int)local_70;
      if (uVar14 != 0) {
        if (uVar14 == 1) {
          iVar5 = (int)local_70 + 1;
          local_70 = CONCAT44(local_70._4_4_,iVar5);
          uVar16 = local_108 & 0xffffffff;
          local_108 = CONCAT44(local_108._4_4_,(int)local_108 + 1);
          local_110[uVar16] = local_148[uVar32];
          iStack_7c = iStack_7c + -1;
        }
        else {
          if ((uint)local_140 < uVar15 + 0xf) {
            _memcpy(local_110 + (local_108 & 0xffffffff),local_148 + uVar32,(ulong)uVar14);
          }
          else {
            puVar7 = (undefined8 *)(local_110 + (local_108 & 0xffffffff));
            puVar10 = (undefined8 *)(local_148 + uVar32);
            do {
              puVar8 = puVar10 + 2;
              uVar24 = *puVar10;
              puVar7[1] = puVar10[1];
              *puVar7 = uVar24;
              puVar7 = puVar7 + 2;
              puVar10 = puVar8;
            } while (puVar8 < local_148 + uVar15);
          }
          iVar5 = (int)local_70 + uVar14;
          iStack_7c = iStack_7c - uVar14;
          local_108 = CONCAT44(local_108._4_4_,(int)local_108 + uVar14);
        }
      }
      iVar5 = iVar5 + uVar12;
      local_70 = CONCAT44(local_70._4_4_,iVar5);
      if ((int)uVar29 < 1) {
        uVar29 = 7;
      }
      else {
        uVar29 = uVar29 + 7;
        uVar25 = 0x1c - (int)LZCOUNT(uVar29);
        *(byte *)(local_e0 + (local_d8 & 0xffffffff)) = (byte)uVar29 & 7 | (char)uVar25 * '\b';
        uVar32 = local_d8 & 0xffffffff;
        local_d8 = CONCAT44(local_d8._4_4_,(int)local_d8 + 1);
        *(uint *)(local_d0 + uVar32 * 4) =
             (uVar29 >> 3 & (-1 << (ulong)(uVar25 & 0x1f) ^ 0xffffffffU)) +
             (1 << (ulong)(uVar25 & 0x1f));
        iStack_7c = iStack_7c + -5;
        uVar29 = 0x1f;
      }
      uVar25 = uVar14 - 3;
      if (2 < uVar14) {
        uVar14 = uVar25;
        if (0xfe < uVar25) {
          uVar14 = 0xff;
        }
        uVar22 = (uint)uStack_f8 + 1;
        *(char *)(local_100 + (uStack_f8 & 0xffffffff)) = (char)uVar14;
        iVar18 = iStack_7c + -1;
        if (0xfe < uVar25) {
          *(uint *)(local_100 + (ulong)uVar22) = uVar25;
          uVar22 = (uint)uStack_f8 + 5;
          iVar18 = iStack_7c + -5;
        }
        iStack_7c = iVar18;
        uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar22);
        uVar14 = 3;
      }
      uVar25 = uVar12 - 2;
      uVar22 = uVar25 - uVar29;
      if (uVar29 <= uVar25) {
        uVar25 = uVar22;
        if (0xfe < uVar22) {
          uVar25 = 0xff;
        }
        uVar30 = (uint)uStack_f8 + 1;
        *(char *)(local_100 + (uStack_f8 & 0xffffffff)) = (char)uVar25;
        iVar18 = iStack_7c + -1;
        if (0xfe < uVar22) {
          *(uint *)(local_100 + (ulong)uVar30) = uVar22;
          uVar30 = (uint)uStack_f8 + 5;
          iVar18 = iStack_7c + -5;
        }
        iStack_7c = iVar18;
        uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar30);
        uVar25 = uVar29;
      }
      uVar32 = uStack_e8 & 0xffffffff;
      uVar29 = (uint)uStack_e8 + 1;
      uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar29);
      *(char *)(local_f0 + uVar32) = (char)uVar14 * '@' + (char)(uVar13 << 3) + (char)uVar25;
      if (uVar29 <= (uint)uStack_f8) {
        uVar29 = (uint)uStack_f8;
      }
      iVar18 = iStack_7c + -1;
      if (0x3fff < uVar29) {
        iVar18 = 0;
      }
      iStack_7c = iStack_7c + -1;
      uStack_78 = CONCAT44(iVar18 + iVar5,(undefined4)uStack_78);
      uVar12 = uVar12 + uVar15;
      uVar15 = iVar18 + iVar5;
      goto LAB_25d2a2c6c;
    }
  }
  else if (((uVar16 ^ uVar20) & 0xffffffffff) == 0) {
    uVar12 = uVar11 - uVar13;
    uVar16 = 5;
    do {
      uVar29 = (uint)uVar16 + 8;
      if (uVar12 < uVar29) {
        uVar32 = uVar16;
        if (uVar12 <= (uint)uVar16) goto LAB_25d2a28c4;
        goto LAB_25d2a21b0;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar25 + uVar16;
      uVar16 = (ulong)uVar29;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar29 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a28c4:
    uVar12 = (uint)uVar32;
    if (5 < uVar12) {
      uVar12 = 6;
    }
    uVar12 = *(uint *)(&_ZL14MshFilterMatchjj_maxDistance + (ulong)uVar12 * 4);
LAB_25d2a28e0:
    uVar25 = uVar13 - uVar25;
    if (uVar25 < uVar12) goto LAB_25d2a28e8;
  }
  else if ((((uint)uVar24 ^ (uint)uVar20) & 0xffffff) == 0) {
    uVar12 = uVar11 - uVar13;
    uVar16 = 3;
    do {
      uVar29 = (uint)uVar16 + 8;
      if (uVar12 < uVar29) {
        uVar32 = uVar16;
        if (uVar12 <= (uint)uVar16) goto LAB_25d2a2624;
        goto LAB_25d2a21f0;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar14 + uVar16;
      uVar16 = (ulong)uVar29;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar29 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
LAB_25d2a2624:
    uVar12 = (uint)uVar32;
    if (5 < uVar12) {
      uVar12 = 6;
    }
    uVar12 = *(uint *)(&_ZL14MshFilterMatchjj_maxDistance + (ulong)uVar12 * 4);
    uVar25 = uVar14;
    goto LAB_25d2a28e0;
  }
LAB_25d2a2c58:
  uVar13 = uVar13 + (uVar13 - (int)local_70 >> 8);
  uVar31 = (ulong)uVar13;
  uVar12 = uVar13 + 1;
  uVar15 = uStack_78._4_4_;
  iVar5 = (int)local_70;
LAB_25d2a2c6c:
  uVar32 = (ulong)uVar12;
  uVar13 = uVar12 + 9;
  if (uVar15 <= uVar12 || uVar11 < uVar13) goto LAB_25d2a2c7c;
  goto LAB_25d2a2394;
LAB_25d2a2174:
  if (param_3[uVar13 + (int)uVar16] == param_3[uVar29 + (int)uVar16]) goto code_r0x00025d2a218c;
  uVar29 = 0xfffffffe;
LAB_25d2a2224:
  uVar12 = (uint)uVar16;
  goto LAB_25d2a24b0;
code_r0x00025d2a218c:
  uVar16 = uVar16 + 1;
  if (uVar12 == uVar16) goto code_r0x00025d2a2198;
  goto LAB_25d2a2174;
code_r0x00025d2a2198:
  uVar29 = 0xfffffffe;
  goto LAB_25d2a24b0;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a213c:
    uVar32 = uVar16;
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar29 + (int)uVar16]) break;
  }
  goto LAB_25d2a28e8;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a21b0:
    uVar32 = uVar16;
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar25 + (int)uVar16]) break;
  }
  goto LAB_25d2a28c4;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a21f0:
    uVar32 = uVar16;
    if (param_3[uVar13 + (int)uVar16] != param_3[uVar14 + (int)uVar16]) break;
  }
  goto LAB_25d2a2624;
  while( true ) {
    uVar16 = uVar16 + 1;
    uVar29 = uVar29 + 1;
    uVar12 = uVar12 + 1;
    uVar20 = (ulong)uVar22;
    if (uVar22 == uVar16) break;
LAB_25d2a2234:
    uVar20 = uVar16;
    if (param_3[uVar12] != param_3[uVar29]) break;
  }
  goto LAB_25d2a29c4;
  while( true ) {
    uVar16 = uVar16 + 1;
    uVar12 = uVar12 + 1;
    uVar32 = (ulong)uVar30;
    if (uVar30 == uVar16) break;
LAB_25d2a226c:
    uVar32 = uVar16;
    if (param_3[uVar12] != param_3[uVar22 + (int)uVar16]) break;
  }
  goto LAB_25d2a2bec;
  while( true ) {
    uVar16 = uVar16 + 1;
    uVar12 = uVar12 + 1;
    uVar32 = (ulong)uVar29;
    if (uVar29 == uVar16) break;
LAB_25d2a22e0:
    uVar32 = uVar16;
    if (param_3[uVar12] != param_3[uVar30 + (int)uVar16]) break;
  }
  goto LAB_25d2a2bc8;
  while( true ) {
    uVar16 = uVar16 + 1;
    uVar12 = uVar12 + 1;
    uVar32 = (ulong)uVar22;
    if (uVar22 == uVar16) break;
LAB_25d2a231c:
    uVar32 = uVar16;
    if (param_3[uVar12] != param_3[uVar29 + (int)uVar16]) break;
  }
  goto LAB_25d2a2ae8;
  while( true ) {
    uVar32 = uVar32 + 1;
    uVar12 = uVar12 + 1;
    uVar29 = uVar29 + 1;
    uVar16 = (ulong)uVar22;
    if (uVar22 == uVar32) break;
LAB_25d2a22a8:
    uVar16 = uVar32;
    if (param_3[uVar29] != param_3[uVar12]) break;
  }
  goto LAB_25d2a2098;
  while (uVar16 = uVar16 + 1, uVar20 = (ulong)uVar12, uVar12 != uVar16) {
LAB_25d2a1174:
    uVar20 = uVar16;
    if (param_3[uVar15 + (int)uVar16] != param_3[uVar13 + (int)uVar16]) break;
  }
LAB_25d2a126c:
  iVar5 = (int)uVar20;
  if (iVar5 != 0) {
    uVar13 = 0;
    goto LAB_25d2a137c;
  }
LAB_25d2a1278:
  uVar20 = *(ulong *)(param_3 + uVar32);
  uVar21 = uVar20 * 0x5d97cb4c1db10000 >> (uVar28 & 0x3f);
  uVar12 = *(uint *)((long)pvVar2 + uVar21 * 4);
  uVar29 = (uint)uVar31;
  uVar13 = uVar29 + 1;
  uVar16 = (ulong)uVar13;
  uVar31 = uVar16;
  if (uVar13 < uVar15) {
    iVar5 = ~uVar29 + uVar15;
    do {
      *(int *)((long)pvVar27 +
              ((ulong)(*(long *)(param_3 + uVar16) * 0x5d97cb4c1db10000) >> (uVar28 & 0x3f)) * 4) =
           (int)uVar16;
      uVar16 = uVar16 + 1;
      iVar5 = iVar5 + -1;
      uVar31 = uVar32;
    } while (iVar5 != 0);
  }
  uVar16 = *(ulong *)(param_3 + uVar12);
  *(uint *)((long)pvVar2 + uVar21 * 4) = uVar15;
  if (((uVar16 ^ uVar20) & 0xffffffffffff) == 0) {
    uVar13 = uVar15 - uVar12;
    uVar29 = uVar11 - uVar15;
    uVar16 = 6;
    do {
      uVar14 = (uint)uVar16 + 8;
      if (uVar29 < uVar14) {
        uVar32 = uVar16;
        if (uVar29 <= (uint)uVar16) goto LAB_25d2a1338;
        goto LAB_25d2a11ac;
      }
      lVar6 = uVar32 + uVar16;
      lVar4 = uVar12 + uVar16;
      uVar16 = (ulong)uVar14;
    } while (*(ulong *)(param_3 + lVar6) == *(ulong *)(param_3 + lVar4));
    uVar32 = *(ulong *)(param_3 + lVar4) ^ *(ulong *)(param_3 + lVar6);
    uVar32 = (uVar32 & 0xaaaaaaaaaaaaaaaa) >> 1 | (uVar32 & 0x5555555555555555) << 1;
    uVar32 = (uVar32 & 0xcccccccccccccccc) >> 2 | (uVar32 & 0x3333333333333333) << 2;
    uVar32 = (uVar32 & 0xf0f0f0f0f0f0f0f0) >> 4 | (uVar32 & 0xf0f0f0f0f0f0f0f) << 4;
    uVar32 = (uVar32 & 0xff00ff00ff00ff00) >> 8 | (uVar32 & 0xff00ff00ff00ff) << 8;
    uVar32 = (uVar32 & 0xffff0000ffff0000) >> 0x10 | (uVar32 & 0xffff0000ffff) << 0x10;
    uVar32 = (ulong)((uVar14 + ((uint)LZCOUNT(uVar32 >> 0x20 | uVar32 << 0x20) >> 3)) - 8);
    goto LAB_25d2a1338;
  }
LAB_25d2a12e0:
  uVar15 = uVar15 + (uVar15 - (int)local_70 >> 8);
  uVar31 = (ulong)uVar15;
  uVar15 = uVar15 + 1;
  uVar12 = uStack_78._4_4_;
  uVar32 = local_70;
LAB_25d2a15e0:
  iVar5 = (int)uVar32;
  uVar32 = (ulong)uVar15;
  uVar13 = uVar15 + 9;
  if (uVar12 <= uVar15 || uVar11 < uVar13) goto LAB_25d2a2c7c;
  goto LAB_25d2a1210;
  while (uVar16 = uVar16 + 1, uVar32 = (ulong)uVar29, uVar29 != uVar16) {
LAB_25d2a11ac:
    uVar32 = uVar16;
    if (param_3[uVar15 + (int)uVar16] != param_3[uVar12 + (int)uVar16]) break;
  }
LAB_25d2a1338:
  iVar5 = (int)uVar32;
  if (iVar5 != 0) {
    if (((uVar13 + 8 <= uVar15) && (uVar12 = uVar15 - (int)local_70, 0 < (int)uVar12)) &&
       (uVar32 = *(ulong *)((long)(param_3 + (uVar15 - 8)) - (ulong)uVar13) ^
                 *(ulong *)(param_3 + (uVar15 - 8)), uVar32 >> 0x38 == 0)) {
      uVar29 = (uint)((ulong)LZCOUNT(uVar32 | 1) >> 3);
      if (uVar12 <= uVar29) {
        uVar29 = uVar12;
      }
      uVar15 = uVar15 - uVar29;
      iVar5 = uVar29 + iVar5;
      if (iVar5 == 0) goto LAB_25d2a12e0;
    }
LAB_25d2a137c:
    uVar12 = 4;
    if ((int)uVar13 < 1) {
      uVar12 = -uVar13;
    }
    uStack_a8 = uVar13;
    uVar17 = *(undefined4 *)(auStack_c8 + (ulong)(uVar12 + 4) * 4);
    lVar6 = (ulong)uVar12 * 4;
    uVar24 = *(undefined8 *)(auStack_c8 + lVar6);
    *(undefined8 *)(local_c0 + lVar6 + 4) = *(undefined8 *)(local_c0 + lVar6);
    *(undefined8 *)(auStack_c8 + lVar6 + 4) = uVar24;
    uStack_b8 = CONCAT44(uStack_b8._4_4_,uVar17);
    uVar32 = local_70 & 0xffffffff;
    uVar29 = uVar15 - (int)local_70;
    iVar18 = (int)local_70;
    if (uVar29 != 0) {
      if (uVar29 == 1) {
        iVar18 = (int)local_70 + 1;
        local_70 = CONCAT44(local_70._4_4_,iVar18);
        uVar16 = local_108 & 0xffffffff;
        local_108 = CONCAT44(local_108._4_4_,(int)local_108 + 1);
        local_110[uVar16] = local_148[uVar32];
        iStack_7c = iStack_7c + -1;
      }
      else {
        if ((uint)local_140 < uVar15 + 0xf) {
          _memcpy(local_110 + (local_108 & 0xffffffff),local_148 + uVar32,(ulong)uVar29);
        }
        else {
          puVar7 = (undefined8 *)(local_110 + (local_108 & 0xffffffff));
          puVar10 = (undefined8 *)(local_148 + uVar32);
          do {
            puVar8 = puVar10 + 2;
            uVar24 = *puVar10;
            puVar7[1] = puVar10[1];
            *puVar7 = uVar24;
            puVar7 = puVar7 + 2;
            puVar10 = puVar8;
          } while (puVar8 < local_148 + uVar15);
        }
        iVar18 = (int)local_70 + uVar29;
        iStack_7c = iStack_7c - uVar29;
        local_108 = CONCAT44(local_108._4_4_,(int)local_108 + uVar29);
      }
    }
    uVar14 = iVar18 + iVar5;
    local_70 = CONCAT44(local_70._4_4_,uVar14);
    if ((int)uVar13 < 1) {
      uVar13 = 7;
    }
    else {
      uVar13 = uVar13 + 7;
      uVar25 = 0x1c - (int)LZCOUNT(uVar13);
      *(byte *)(local_e0 + (local_d8 & 0xffffffff)) = (byte)uVar13 & 7 | (char)uVar25 * '\b';
      uVar32 = local_d8 & 0xffffffff;
      local_d8 = CONCAT44(local_d8._4_4_,(int)local_d8 + 1);
      *(uint *)(local_d0 + uVar32 * 4) =
           (uVar13 >> 3 & (-1 << (ulong)(uVar25 & 0x1f) ^ 0xffffffffU)) +
           (1 << (ulong)(uVar25 & 0x1f));
      iStack_7c = iStack_7c + -5;
      uVar13 = 0x1f;
    }
    uVar25 = uVar29 - 3;
    if (2 < uVar29) {
      uVar29 = uVar25;
      if (0xfe < uVar25) {
        uVar29 = 0xff;
      }
      uVar22 = (uint)uStack_f8 + 1;
      *(char *)(local_100 + (uStack_f8 & 0xffffffff)) = (char)uVar29;
      iVar18 = iStack_7c + -1;
      if (0xfe < uVar25) {
        *(uint *)(local_100 + (ulong)uVar22) = uVar25;
        uVar22 = (uint)uStack_f8 + 5;
        iVar18 = iStack_7c + -5;
      }
      iStack_7c = iVar18;
      uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar22);
      uVar29 = 3;
    }
    uVar25 = iVar5 - 2;
    uVar22 = uVar25 - uVar13;
    if (uVar13 <= uVar25) {
      uVar25 = uVar22;
      if (0xfe < uVar22) {
        uVar25 = 0xff;
      }
      uVar30 = (uint)uStack_f8 + 1;
      *(char *)(local_100 + (uStack_f8 & 0xffffffff)) = (char)uVar25;
      iVar18 = iStack_7c + -1;
      if (0xfe < uVar22) {
        *(uint *)(local_100 + (ulong)uVar30) = uVar22;
        uVar30 = (uint)uStack_f8 + 5;
        iVar18 = iStack_7c + -5;
      }
      iStack_7c = iVar18;
      uStack_f8 = CONCAT44(uStack_f8._4_4_,uVar30);
      uVar25 = uVar13;
    }
    uVar32 = uStack_e8 & 0xffffffff;
    uVar13 = (uint)uStack_e8 + 1;
    uStack_e8 = CONCAT44(uStack_e8._4_4_,uVar13);
    *(char *)(local_f0 + uVar32) = (char)uVar29 * '@' + (char)(uVar12 << 3) + (char)uVar25;
    if (uVar13 <= (uint)uStack_f8) {
      uVar13 = (uint)uStack_f8;
    }
    iVar18 = iStack_7c + -1;
    if (0x3fff < uVar13) {
      iVar18 = 0;
    }
    iStack_7c = iStack_7c + -1;
    uStack_78 = CONCAT44(iVar18 + uVar14,(undefined4)uStack_78);
    uVar15 = iVar5 + uVar15;
    uVar12 = iVar18 + uVar14;
    uVar32 = (ulong)uVar14;
    goto LAB_25d2a15e0;
  }
  goto LAB_25d2a12e0;
}


