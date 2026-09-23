
#### CR-924 — L1 verdict: 6B hash + skip parity, no minlen
- L1 = single 6B hash, 6B verify, extend-from-6, backext<=7, immediate take. No lazy, no filter, no chains.
- C=0x5D97CB4C1DB10000 (ctz16, low 6B effective). Bucket=prod>>(64-hashbits). Hashbits=min(18,36-clz(size+1)). Table u32 direct-mapped zero-init.
- Verify: tst 0xFFFFFFFFFFFF (low 6B). Top 2 load bytes ignored by hash+verify.
- No-minlen census: no cmp #7 on L1 path. Post-verify gate = cbz nonzero only. Takes emergent: rep len>=2, hash len>=6.
- Skip parity decides L6/L7, not length. Sibling "L1 takes iff L>=7" refuted as length rule.
