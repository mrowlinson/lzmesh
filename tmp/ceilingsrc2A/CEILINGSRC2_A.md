# CEILINGSRC2-A — predicate validator 24-cell grid

Wall: KICKOFF o1/l2000; 03 o1/l2000 full; 02 o1/l1001; 10 o133/l166 once closed; sibling CEILINGSRC.md o1/l2000. No search/grep LZMESH. No other reads. Writes tmp/ceilingsrc2A/ only. No commits.
Target: host /usr/lib/libcompression.dylib arm64e via own dlopen harness only. Black-box compression_decode_buffer(0xE05) NULL scratch. No static.
Shape: 1-token RAW/REPEAT-only. tc=1 dc=1 litc=R+1 lc=5/6 ds=R+L+1. R=lit_run L=match_len. Modes lit1 tok1 len0 dist0 flags0x0009. Bitstream empty. ByteRegion 41 tok lenbytes 00. Tok=(3<<6)|(1<<5)|len_short. LenBytes FF+u32le(R-3) [+1F iff L=64]. DistSym 00 d=1 sb=0. Content all-41.

## Predicate (from CEILINGSRC.md)
REJECT iff (tokEnd-scratch)+2576>65536. Nested r32up order dist_u32(4dc) dist_sym(dc) len(lc) lit(litc) tok(tc). 0-count adds 0.
Here: 32+32+32+r32up(litc)+32+2576 = 2704+r32up(R+1). REJECT iff r32up>62832 iff R>=62816. L-indep (lc5/6 same bucket).

## PREDICTED (disk-first PREDICTED.txt, pre-decode)
R62700: r32 62720 tot65424 ACCEPT x4 (L2,16,32,64)
R62800: r32 62816 tot65520 ACCEPT x4
R62815: r32 62816 tot65520 ACCEPT x4
R62816: r32 62848 tot65552 REJECT x4
R62900: r32 62912 tot65616 REJECT x4
R63000: r32 63008 tot65712 REJECT x4
Totals: ACCEPT12 REJECT12.

## MEASURED (results.log, 6 checkpoints x4)
R=62700 L=2 litc=62701 lc=5 ds=62703 tok=0xe0 foff=17 srclen=28 ret=62703 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62700 L=16 litc=62701 lc=5 ds=62717 tok=0xee foff=17 srclen=28 ret=62717 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62700 L=32 litc=62701 lc=5 ds=62733 tok=0xfe foff=17 srclen=28 ret=62733 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62700 L=64 litc=62701 lc=6 ds=62765 tok=0xff foff=18 srclen=29 ret=62765 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62800 L=2 litc=62801 lc=5 ds=62803 tok=0xe0 foff=17 srclen=28 ret=62803 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62800 L=16 litc=62801 lc=5 ds=62817 tok=0xee foff=17 srclen=28 ret=62817 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62800 L=32 litc=62801 lc=5 ds=62833 tok=0xfe foff=17 srclen=28 ret=62833 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62800 L=64 litc=62801 lc=6 ds=62865 tok=0xff foff=18 srclen=29 ret=62865 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62815 L=2 litc=62816 lc=5 ds=62818 tok=0xe0 foff=17 srclen=28 ret=62818 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62815 L=16 litc=62816 lc=5 ds=62832 tok=0xee foff=17 srclen=28 ret=62832 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62815 L=32 litc=62816 lc=5 ds=62848 tok=0xfe foff=17 srclen=28 ret=62848 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62815 L=64 litc=62816 lc=6 ds=62880 tok=0xff foff=18 srclen=29 ret=62880 meas=ACCEPT bytes_ok=1 PRED=ACCEPT HIT
R=62816 L=2 litc=62817 lc=5 ds=62819 tok=0xe0 foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62816 L=16 litc=62817 lc=5 ds=62833 tok=0xee foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62816 L=32 litc=62817 lc=5 ds=62849 tok=0xfe foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62816 L=64 litc=62817 lc=6 ds=62881 tok=0xff foff=18 srclen=29 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62900 L=2 litc=62901 lc=5 ds=62903 tok=0xe0 foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62900 L=16 litc=62901 lc=5 ds=62917 tok=0xee foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62900 L=32 litc=62901 lc=5 ds=62933 tok=0xfe foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=62900 L=64 litc=62901 lc=6 ds=62965 tok=0xff foff=18 srclen=29 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=63000 L=2 litc=63001 lc=5 ds=63003 tok=0xe0 foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=63000 L=16 litc=63001 lc=5 ds=63017 tok=0xee foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=63000 L=32 litc=63001 lc=5 ds=63033 tok=0xfe foff=17 srclen=28 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
R=63000 L=64 litc=63001 lc=6 ds=63065 tok=0xff foff=18 srclen=29 ret=0 meas=REJECT bytes_ok=0 PRED=REJECT HIT
All dylib=/usr/lib/libcompression.dylib. bsoff=foff. ACCEPT ret==ds bytes exact. REJECT ret==0.

## Score / verdict
24/24. CONFIRMED. No v2. Boundary 62815/62816 sharp all L. L-indep holds (ds 62703-63065, lc5/6, tok E0/EE/FE/FF incl FF-as-token).

## Files
probe.c probe PREDICTED.txt results.log CEILINGSRC2_A.md. No commits. No writes outside dir.

## Unresolved
- U1: count-crossing L (tc/lc/dc=64 -> +32 overhead, Rmax shift) untested; here L=match_len only.
- U2: dc=0 rep0 62879/62880 not retested this grid.
- U3: Pal 65407, signed-vs-hs, misaligned scratch: inherited from CEILINGSRC U2-U4, untouched.
- U4: suffix-pass with sb>0 + empty bitstream: here sb=0 only.
