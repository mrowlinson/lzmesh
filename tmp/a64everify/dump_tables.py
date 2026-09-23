import sys
A64E="/Users/mrowlinson/Projects/LZMESH/tmp/re/arm64e/libcompression-ios270-a64e.dylib"
SIM27="/Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib"
# (name, addr, const_addr, const_fileoff, length_ub)
jobs=[
 ("rep_distance",   0x655bc, 0x65590, 415120, 16),
 ("rep_distance4",  0x655cc, 0x65590, 415120, 16),
 ("rep_distance8",  0x655dc, 0x65590, 415120, 16),
 ("maxDistance",    0x65610, 0x65590, 415120, 28),
]
sjobs=[
 ("rep_distance",   0x25d30033c, 0x25d300310, 398096, 16),
 ("rep_distance4",  0x25d30034c, 0x25d300310, 398096, 16),
 ("rep_distance8",  0x25d30035c, 0x25d300310, 398096, 16),
 ("maxDistance",    0x25d3003a4, 0x25d300310, 398096, 28),
]
ba=open(A64E,'rb').read()
bs=open(SIM27,'rb').read()
for (n,a,ca,co,ln),(sn,sa,sca,sco,sln) in zip(jobs,sjobs):
    assert n==sn and ln==sln
    fa=co+(a-ca); fs=sco+(sa-sca)
    da=ba[fa:fa+ln]; ds=bs[fs:fs+ln]
    print(f"== {n} ==")
    print(f"  a64e fileoff {fa} ({fa:#x}) addr {a:#x}: {da.hex(' ')}")
    print(f"  sim27 fileoff {fs} ({fs:#x}) addr {sa:#x}: {ds.hex(' ')}")
    print(f"  VERDICT: {'SAME' if da==ds else 'DIFFERS'}")
    if n=="maxDistance":
        import struct
        va=list(struct.unpack('<%dI'%(ln//4), da[:ln//4*4]))
        vs=list(struct.unpack('<%dI'%(ln//4), ds[:ln//4*4]))
        print(f"  a64e u32le: {va}")
        print(f"  sim27 u32le: {vs}")
        print(f"  note: {ln}B is upper bound (next sym _kBrotliInsBase); trailing zeros may be padding")
