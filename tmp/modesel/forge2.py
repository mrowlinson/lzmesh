#!/usr/bin/env python3
"""extra-byte controls for cursor exactness."""
import subprocess, struct, pathlib

def get_enc(infile, sel='e05'):
    p=subprocess.run(['./dumpenc', sel, infile], capture_output=True, text=True)
    hexstr=''.join(''.join(p.stdout.splitlines()[1:]).split())
    return bytearray(bytes.fromhex(hexstr))

def save_and_try(enc_bytes, cap, tag):
    out=f'forge_{tag}.bin'
    pathlib.Path(out).write_bytes(bytes(enc_bytes))
    p=subprocess.run(['./forgereject', out, str(cap)], capture_output=True, text=True)
    print(f"{tag}: {p.stdout.strip()}")

if __name__=='__main__':
    # F: per8 dis REPEAT1->RAW1 (same cursor)
    enc=get_enc('in.per8_5k')
    fso=struct.unpack_from('<H', enc, 7)[0]
    flags=struct.unpack_from('<H', enc, fso)[0]
    # dis mode bits 11:9 =1 ->0
    newflags=(flags & ~(7<<9)) | (0<<9)
    struct.pack_into('<H', enc, fso, newflags)
    save_and_try(enc, 5000, 'F_disREP1_to_RAW1')
    # G: per8 +1 extra byte in byte region (insert 0xAA at end of byte region, shift footer+end, update offsets)
    enc=get_enc('in.per8_5k')
    bso=struct.unpack_from('<H', enc, 5)[0]
    fso=struct.unpack_from('<H', enc, 7)[0]
    # byte region [9:bso], bitstream [bso:fso] (empty), footer [fso:fso+10], end [fso+10]
    # insert 1 byte at position bso (end of byte region, start of bitstream)
    enc2=enc[:bso]+bytearray([0xAA])+enc[bso:]
    # update offsets: bso+1, fso+1
    struct.pack_into('<H', enc2, 5, bso+1)
    struct.pack_into('<H', enc2, 7, fso+1)
    save_and_try(enc2, 5000, 'G_per8_plus1extra_nocursorchange')
    # H: runA_22 +1 extra + dis->REPEAT0
    enc=get_enc('in.runA_22')
    bso=struct.unpack_from('<H', enc, 5)[0]
    fso=struct.unpack_from('<H', enc, 7)[0]
    enc2=enc[:bso]+bytearray([0xBB])+enc[bso:]
    struct.pack_into('<H', enc2, 5, bso+1)
    struct.pack_into('<H', enc2, 7, fso+1)
    # flip dis mode 0->1 (need new fso)
    fso2=fso+1
    flags=struct.unpack_from('<H', enc2, fso2)[0]
    newflags=(flags & ~(7<<9)) | (1<<9)
    struct.pack_into('<H', enc2, fso2, newflags)
    save_and_try(enc2, 22, 'H_runA22_plus1extra_disREPEAT0')
    # I: runA_22 +1 extra, no mode change (extra byte, dis0 RAW, empty bitstream)
    enc=get_enc('in.runA_22')
    bso=struct.unpack_from('<H', enc, 5)[0]
    fso=struct.unpack_from('<H', enc, 7)[0]
    enc2=enc[:bso]+bytearray([0xCC])+enc[bso:]
    struct.pack_into('<H', enc2, 5, bso+1)
    struct.pack_into('<H', enc2, 7, fso+1)
    save_and_try(enc2, 22, 'I_runA22_plus1extra_nochange')
