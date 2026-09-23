# C26PART checkpoint 2 — main grids complete
- FIT E05: empty1 1B7 2B8 run21:27 run22:23 run100:23 run1k:27 A4k:27 AB4k:29 rand4k:4102 text5k:116 mix100k:50139
- FIT E01: same except text5k:107 mix100k:50135 (E01 BEATS E05 by 9B/4B — inversion, both streams)
- E05==E01 bytes identical i00..i09 (sha match 10/10), differ i10/i11
- cliff: dst<F ret0 / dst>=F retF, all 24 input-algo cells sharp at F; F-1 stages F-1 prefix bytes w/ ret0
- overshoot: i01 F+8 dirty10 bytes+3=0a0041; i02 F+1 dirty9 byte+1=00, F+8 dirty12 bytes+4=00414240; same E05+E01
- grid C: 27/27 trunc cells ret0 dirty0 (dst pristine) — single-block streams
- grid D: enc empty 1B ff iff dst>=1 all 4 sels; dec empty/ff-src ret0 all dst
- grid E: 7B raw stream exact; dec dst0->0 else ret1 byte41, no dec overshoot
- next: supplement (overshoot determinism, multi-block trunc, raw trunc, dec N+8) + verdict matrix
