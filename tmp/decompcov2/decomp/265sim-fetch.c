
int sym._PalDecoderFetchStream(int64_t arg1,uchar noname_1 [16],int64_t arg2,int64_t arg3,int64_t arg4)

{
    uint32_t uVar1;
    int iVar2;
    ulong in_x1;
    
    iVar2 = arg4;
    if (iVar2 == 2) {
        if (*(arg1 + 0x68) != *(arg1 + 0x5c)) {
            iVar2 = sym._HuffmanBufferDecodeIO(*(arg1 + 0x70),in_x1,arg2,arg3,*(arg1 + 0x60),*(arg1 + 0x6c));
            return -(iVar2 == 0);
        }
    }
    else if (iVar2 == 1) {
        uVar1 = *(arg1 + 0x58);
        if (uVar1 < *(arg1 + 0x68)) {
            *(arg1 + 0x58) = uVar1 + 1;
            sym.imp.memset(arg2,*(*(arg1 + 0x50) + uVar1),arg3 & 0xffffffff);
            return 0;
        }
    }
    else if ((iVar2 == 0) && (*(arg1 + 0x58) + arg3 <= *(arg1 + 0x68))) {
        sym.imp.memcpy(arg2,*(arg1 + 0x50) + *(arg1 + 0x58),arg3 & 0xffffffff);
        *(arg1 + 0x58) = *(arg1 + 0x58) + arg3;
        return 0;
    }
    return -1;
}

