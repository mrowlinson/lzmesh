# Q4-FLUSH2 — Q4a lit-edge results (120 decodes, 0 nondet)

e00 sweep u(distinct) x n=8..51, both textures identical class:

- n<=20: ALL RAW (tag00 len n+6), incl u=1 all-eq. TIER vetoes small-n.
- u=1: n=20 RAW; n=26 COMP-REPEAT (modes 0x49 m1=1, litc=n, bo=12 fo=12,
  len 23 fixed). REPEAT onset in 21..26. all-eq->REPEAT CONFIRMED when
  COMP taken (never HUF).
- u=2: n=30 RAW; n=44 HUF (modes 0x4a m1=2, litc=44, bo=11 fo=32, len 43).
  Edge in 31..44. SMALLEST HUF SEEN: litc=44, 43B.
- u=4: n=44 RAW; n=51 HUF (bo=11 fo=40 len 51 = R8R1-family geometry).
  Edge in 45..51.
- u=11,14,51: n=51 RAW. Higher-u HUF needs n>51 (open).
- All 120 oracle emissions decode ACCEPT + RT-OK (self-consistent).

NEXT: Q4a2 edge bisection (u=1: 21..26; u=2: 31..44; u=3 coarse+fine;
u=4: 45..51; u=5..14 + u=26 at n=51/60/80/100 to find higher-u onset).
