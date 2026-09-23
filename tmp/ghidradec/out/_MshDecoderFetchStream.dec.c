// _MshDecoderFetchStream @25d2a0dc8

int _MshDecoderFetchStream(long param_1,undefined8 param_2,void *param_3,ulong param_4,int param_5)

{
  uint uVar1;
  int iVar2;
  
  if (param_5 == 2) {
    if (*(int *)(param_1 + 0x68) != *(int *)(param_1 + 0x5c)) {
      iVar2 = _HuffmanBufferDecodeIO
                        (*(undefined8 *)(param_1 + 0x70),param_2,param_3,param_4,
                         *(undefined8 *)(param_1 + 0x60),*(undefined4 *)(param_1 + 0x6c));
      return -(uint)(iVar2 == 0);
    }
  }
  else if (param_5 == 1) {
    uVar1 = *(uint *)(param_1 + 0x58);
    if (uVar1 < *(uint *)(param_1 + 0x68)) {
      *(uint *)(param_1 + 0x58) = uVar1 + 1;
      _memset(param_3,(uint)*(byte *)(*(long *)(param_1 + 0x50) + (ulong)uVar1),param_4 & 0xffffffff
             );
      return 0;
    }
  }
  else if ((param_5 == 0) && (*(uint *)(param_1 + 0x58) + (int)param_4 <= *(uint *)(param_1 + 0x68))
          ) {
    _memcpy(param_3,(void *)(*(long *)(param_1 + 0x50) + (ulong)*(uint *)(param_1 + 0x58)),
            param_4 & 0xffffffff);
    *(int *)(param_1 + 0x58) = *(int *)(param_1 + 0x58) + (int)param_4;
    return 0;
  }
  return -1;
}


