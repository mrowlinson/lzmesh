# CKPT3 t1src
- census done (Pal sim26.5 vmaddrs=fileoffs): INIT 1bc58/1bcd0/1bc5c/1bce4; L1 recomp 1c230-25c check 1c26c-27c; L0 1c280-290; L5 recomp 1c708-734 check 1c9cc-9e0; L9 recomp 1d488-4b4 check 1d8f0-8fc; CUTHEAD 1d900-930 (b.hi->FINAL absorbing; else end=lit+(rem?rem>39&&caps); flush; loopback 1bd80); FLUSH gate 1db3c-5c (sum/16>0xf40->-1), double+cap 1dc48-58 (lsl,min 0xf3f0), reinit 1dc5c-78, sizefall 1e200-208 (dec<=enc->raw).
- bytes: L1/L5/L9 recomp 48B IDENTICAL; check prefix 12B identical. patterns for Msh mem-find.
- T-hypothesis: split iff size-pos>=9 at cut exit; T(n-C)=9+(pos-C)=9+overshoot.
- next: own harness (own PRNG), sweep MY last/split L1+L5, then lldb Msh.
