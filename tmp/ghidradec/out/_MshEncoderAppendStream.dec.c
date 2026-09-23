// _MshEncoderAppendStream @25d2a36e8

undefined8
_MshEncoderAppendStream(long param_1,undefined8 param_2,undefined1 *param_3,ulong param_4)

{
  uint uVar1;
  uint uVar2;
  int iVar3;
  undefined8 uVar4;
  
  if ((int)param_4 != 0) {
    iVar3 = _HuffmanBufferEncodeIO
                      (*(undefined8 *)(param_1 + 0x20),param_2,*(undefined8 *)(param_1 + 0x28),
                       param_3,param_4);
    if (iVar3 < 0) {
      uVar2 = *(uint *)(param_1 + 0x18);
      uVar1 = uVar2 + (int)param_4;
      *(uint *)(param_1 + 0x18) = uVar1;
      if (uVar1 <= *(uint *)(param_1 + 0x1c) && *(long *)(param_1 + 0x10) != 0) {
        _memcpy((void *)(*(long *)(param_1 + 0x10) + (ulong)uVar2),param_3,param_4 & 0xffffffff);
      }
      uVar4 = 0;
    }
    else if (iVar3 == 0) {
      uVar4 = 2;
    }
    else {
      uVar2 = *(uint *)(param_1 + 0x18);
      uVar1 = uVar2 + 1;
      *(uint *)(param_1 + 0x18) = uVar1;
      if (uVar1 <= *(uint *)(param_1 + 0x1c) && *(long *)(param_1 + 0x10) != 0) {
        *(undefined1 *)(*(long *)(param_1 + 0x10) + (ulong)uVar2) = *param_3;
      }
      uVar4 = 1;
    }
    return uVar4;
  }
  return 0;
}


