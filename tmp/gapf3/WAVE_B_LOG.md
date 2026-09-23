CELL b1-k1 a=0xe05 in=3072 enc=2987 dec=3072 mok=1 nb=1 kinds=C dssum=3072 term=1 |C ds=3072 bo=2968 fo=2976 fl=0x0 t=5/l=6/L=2944/d=4
CELL b1-k2 a=0xe05 in=3072 enc=2987 dec=3072 mok=1 nb=1 kinds=C dssum=3072 term=1 |C ds=3072 bo=2968 fo=2976 fl=0x0 t=5/l=6/L=2944/d=4
CELL b1-k4 a=0xe05 in=3072 enc=2990 dec=3072 mok=1 nb=1 kinds=C dssum=3072 term=1 |C ds=3072 bo=2971 fo=2979 fl=0x0 t=5/l=9/L=2944/d=4
CELL b1-k8 a=0xe05 in=3072 enc=2987 dec=3072 mok=1 nb=1 kinds=C dssum=3072 term=1 |C ds=3072 bo=2971 fo=2976 fl=0x200 t=5/l=12/L=2944/d=1
CELL b1-k16 a=0xe05 in=3072 enc=2987 dec=3072 mok=1 nb=1 kinds=C dssum=3072 term=1 |C ds=3072 bo=2968 fo=2976 fl=0x200 t=5/l=9/L=2944/d=4
CELL b1-k32 a=0xe05 in=3072 enc=2990 dec=3072 mok=1 nb=1 kinds=C dssum=3072 term=1 |C ds=3072 bo=2971 fo=2979 fl=0x0 t=5/l=9/L=2944/d=4
CELL b2-per-10240 a=0xe05 in=10240 enc=97 dec=10240 mok=1 nb=1 kinds=C dssum=10240 term=1 |C ds=10240 bo=81 fo=86 fl=0x208 t=1/l=6/L=64/d=1
CELL b2-rnd-10240 a=0xe05 in=10240 enc=10246 dec=10240 mok=1 nb=1 kinds=R dssum=10240 term=1
CELL b2-per-30720 a=0xe05 in=30720 enc=97 dec=30720 mok=1 nb=1 kinds=C dssum=30720 term=1 |C ds=30720 bo=81 fo=86 fl=0x208 t=1/l=6/L=64/d=1
CELL b2-rnd-30720 a=0xe05 in=30720 enc=30726 dec=30720 mok=1 nb=1 kinds=R dssum=30720 term=1
CELL b2-per-102400 a=0xe05 in=102400 enc=97 dec=102400 mok=1 nb=1 kinds=C dssum=102400 term=1 |C ds=102400 bo=81 fo=86 fl=0x208 t=1/l=6/L=64/d=1
CELL b2-rnd-102400 a=0xe05 in=102400 enc=102406 dec=102400 mok=1 nb=1 kinds=R dssum=102400 term=1
WAVE-B-BB-DONE
CELL b2m-30720 a=0xe05 in=30720 enc=29678 dec=30720 mok=1 nb=2 kinds=CC dssum=30720 term=1 |C ds=16826 bo=16300 fo=16365 fl=0x80 t=11/l=60/L=16270/d=10 |C ds=13894 bo=13185 fo=13292 fl=0x490 t=15/l=83/L=13176/d=13
CELL b2m-61440 a=0xe05 in=61440 enc=59652 dec=61440 mok=1 nb=3 kinds=CCC dssum=61440 term=1 |C ds=16826 bo=16300 fo=16365 fl=0x80 t=11/l=60/L=16270/d=10 |C ds=33764 bo=32487 fo=32660 fl=0x490 t=27/l=149/L=32478/d=24 |C ds=10850 bo=10539 fo=10596 fl=0x280 t=8/l=42/L=10521/d=6
CELL b2m-122880 a=0xe05 in=122880 enc=121036 dec=122880 mok=1 nb=4 kinds=CCCR dssum=122880 term=1 |C ds=16826 bo=16300 fo=16365 fl=0x80 t=11/l=60/L=16270/d=10 |C ds=33764 bo=32487 fo=32660 fl=0x490 t=27/l=149/L=32478/d=24 |C ds=62748 bo=62362 fo=62433 fl=0x280 t=11/l=57/L=62341/d=9
WAVE-B2M-DONE
Watchpoint 1 hit:
old value: 0
new value: 69

Watchpoint 1 hit:
old value: 69
new value: 85312559477932613
in=4256 enc=4100 dec=4256 mok=1
CELL b3-site0 watch=+0 hits=2 nsites=2 order=__text+0xadb0,__text+0xaea8 top=__text+0xadb0x1 __text+0xaea8x1
CELL b3-site2048 watch=+2048 hits=2 nsites=1 order=__text+0xaea8 top=__text+0xaea8x2
WAVE-B3-DONE
(lldb) quit
CELL b3b-even samples=60/60 nsites=5 order=__text+0xadb0,__text+0xaea8,__text+0xb0b4,__text+0xaf64,__text+0x34f8 top=__text+0xaea8x49 __text+0x34f8x6 __text+0xb0b4x3 __text+0xadb0x1 __text+0xaf64x1
CELL b3b-odd samples=60/60 nsites=3 order=__text+0xaea8,__text+0xb0b4,__text+0x34f8 top=__text+0xaea8x50 __text+0x34f8x7 __text+0xb0b4x3
WAVE-B3B-DONE
