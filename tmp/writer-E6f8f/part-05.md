
#### CR-928 — port-harness MUSTs: exact L1-path rule
- MUST: hash EXACT u64le*C>>(64-hb), hb=min(18,36-clz(size+1)) (L1/L5), 21 L9. u32 direct-mapped zero table.
- MUST: 6B verify (mask 0xFFFFFFFFFFFF), NOT 8B memcmp. Top 2 bytes ignored both paths.
- MUST: NO minlen const. Takes rep>=2, hash>=6 emergent. Assert takes, never length rule.
- MUST: reproduce VISITS step 1+(pos-anchor)>>8, anchor init 1, anchor=matchend. Parity decides.
- MUST: fill loop inserts EVERY skipped pos. Backext <=7 capped pos-anchor. Rep0 2B immediate take. Guard pos+9<=size. Entry pos1 + first byte literal.
- MUST: oracle per-cell Apple-bytes compare. Add odd-P L6-HIT (501,6,28) + P1000 step-4 L8-miss cells as parity proofs.
