#!/usr/bin/env python3
"""forge footer modes, test S3.2.c and empty-count modes."""
import subprocess, struct, pathlib

def get_enc(infile, sel='e05'):
    p=subprocess.run(['./dumpenc', sel, infile], capture_output=True, text=True)
    hexstr=''.join(''.join(p.stdout.splitlines()[1:]).split())
    return bytes.fromhex(hexstr)

def get_decoded_size(infile):
    return pathlib.Path(infile).stat().st_size

def forge(infile, sel, mode_overrides, outpath):
    """mode_overrides: dict sub->mode (0 lit,1 tok,2 len,3 dis). Returns enc bytes."""
    enc=bytearray(get_enc(infile, sel))
    assert enc[0]==0x01, "need single COMP block base"
    fso=struct.unpack_from('<H', enc, 7)[0]
    flags=struct.unpack_from('<H', enc, fso)[0]
    modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    resv=(flags>>12)&15
    for sub,m in mode_overrides.items():
        modes[sub]=m
    newflags=(modes[0])|(modes[1]<<3)|(modes[2]<<6)|(modes[3]<<9)|(resv<<12)
    struct.pack_into('<H', enc, fso, newflags)
    pathlib.Path(outpath).write_bytes(bytes(enc))
    return bytes(enc), flags, newflags

def trymode(infile, sel, overrides, tag):
    out=f'forge_{tag}.bin'
    enc, oldf, newf = forge(infile, sel, overrides, out)
    cap=get_decoded_size(infile)
    p=subprocess.run(['./forgereject', out, str(cap)], capture_output=True, text=True)
    print(f"{tag}: {infile} {sel} overrides={overrides} flags {oldf:#06x}->{newf:#06x} cap={cap} => {p.stdout.strip()}")

if __name__=='__main__':
    # Control A: per8 tok REPEAT1->RAW1 (same cursor, same symbols)
    trymode('in.per8_5k','e05',{1:0},'A_tokREPEAT1_to_RAW1')
    # Control C: per8 lit RAW8->REPEAT8 (cursor mismatch, no HUFFMAN)
    trymode('in.per8_5k','e05',{0:1},'C_litRAW8_to_REPEAT8')
    # Test B: per8 lit RAW8->HUFFMAN8 (HUFFMAN+empty)
    trymode('in.per8_5k','e05',{0:2},'B_litRAW8_to_HUFF8')
    # Test B2: per8 tok REPEAT1->HUFFMAN1
    trymode('in.per8_5k','e05',{1:2},'B2_tokREP1_to_HUFF1')
    # Test B3: per8 len RAW6->HUFFMAN6
    trymode('in.per8_5k','e05',{2:2},'B3_lenRAW6_to_HUFF6')
    # Test B4: per8 dis REPEAT1->HUFFMAN1
    trymode('in.per8_5k','e05',{3:2},'B4_disREP1_to_HUFF1')
    # Test D: runA_22 dis RAW0->REPEAT0, HUFFMAN0
    trymode('in.runA_22','e05',{3:1},'D_disRAW0_to_REP0')
    trymode('in.runA_22','e05',{3:2},'D2_disRAW0_to_HUFF0')
    # Test E: per11 (suffix-only, bitstream 5 bytes) lit RAW11->HUFFMAN11 (HUFFMAN+nonempty, but wrong symbols)
    # Should not reject via S3.2.c (bitstream nonempty), but likely reject via Kraft/malformed or wrong output?
    # Just observe.
    trymode('in.per11_5k','e05',{0:2},'E_litRAW11_to_HUFF11_nonempty')
