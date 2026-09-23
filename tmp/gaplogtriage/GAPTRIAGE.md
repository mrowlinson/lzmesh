# GAPTRIAGE — Stage-6 gaplog consolidation

Sources: SPECFINAL.md (S1-S7 + App A-E) + 6 GAPLOGs (dec u1/u2/u3b, enc u1/u2/u3).
Method: per gap, SPEC clause if answerable else escalated query.
Counts: 32 resolved-from-spec, 37 escalated (0 BLOCKER / 13 MAJOR / 24 MINOR), 13 lane-internal (no query).

## Resolved table (gap -> clause -> resolution)

### dec-u1
- G1 END-trailing split -> S2.8 + S4.8: sizer strict (END-exact, zero trailing), decoder lenient (return on END, ignore trailing). Choice matches. DONE.
- G4 C7 scope -> S2.4 + S4.8: C7 strict on walk (no-gap, END-exact); post-END bytes ignored by decoder, no over-read. Choice matches. DONE. (Consolidates dec-u2 G2.)
- G8 total overflow -> S4.5 + S1.8: errors 0-only; size_t overflow = error -> 0. 64-bit assumed. 2x1G/3x1G PARTIAL-exact per S6.5 unaffected (totals fit 64-bit). DONE.
- G10 trunc-vs-short-dst -> S4.5: cap-stop order pins it (cap5 stops before bad tag ret5; cap20 hits it ret0); silent trunc-prefix when prefix bytes present. DONE.
- G14 ret0-dst garbage -> S4.4 OPEN R-014: "do NOT emit speculative bytes; gate on prefix vectors." Validated-prefix-only correct. DONE.
- G15 endianness -> S1.7 + S2.7: vector `00 01 00 00 00 41 ff` pins LE. DONE. (Same ruling enc-u1 G7.)
- G16 bo==fo ACCEPT -> S2.3 C5 (bo<=fo, equality allowed) + S3.2 ("bitstream without H legal"). DONE.

### dec-u2
- G2 C7 split -> consolidated into dec-u1 G4 ruling. DONE.
- G6 C21 = wblk!=ds -> S4.3: C21 = whole-token remainder end check. Choice matches semantics. DONE.
- G8 Kraft dual forms -> S3.7 (==0x10000 fixed-point) + S3.8 (1024 both levels): both forms spec-pinned, both predicates correct. DONE.
- G9 meta max7 vs maxlen5 -> S3.8 (meta value cap 7) + S3.7 (table maxlen 5): distinct clauses, separate predicates correct. DONE.
- G14 C13 w cumulative -> S4.3 explicit: "w = total bytes written so far." DONE.

### dec-u3b
- G-u3-1 MTF push -> S3.12.a: "move-to-front shift per token"; push-d-to-front IS MTF. DONE.
- G-u3-3 sel3 -> recent[3] -> S3.9: token sel encodes rep index (rep in {0,1,2}, sel3 dead-but-legal); sel3 = rep idx 3. DONE.
- G-u3-5 lit overrun -> C18 -> S4.3 + S4.4: LIT overhang MUST reject C18. Choice matches. DONE.
- G-u3-6 T62912/13 ceiling -> S4.2: byte-model F1 (2576+32+32+round32up) pinned; tok-count reading excluded. Implement F1 model. DONE.

### enc-u1
- G2 cmp-vs-mask -> S5.3 + CONST#23: plain cmp w5 mandated. DONE.
- G3 rejected-level set -> S1.2 + S1.3: `default: return 0` covers all (G1-dependent set). DONE.
- G7 u32 LE -> S1.7 vector pins LE. DONE. (Same ruling dec-u1 G15.)
- G10 single-RAW fallback -> S5.9: non-parity ports MAY emit one parse, MUST label, MUST NOT gate on byte-identity. DONE.
- G12 memmove overlap -> App C M8 (never alias): legal inputs unaffected; safer overlap = no spec conflict. DONE.
- G13 scratch ignored (RAW) -> S1.6: NULL==explicit holds trivially on scratch-free path. DONE.
- G16 tiny-dst -> S4.5: "Encode has no trunc-cap (caps1..10 all ret0)"; need=n+6 else 0. DONE.

### enc-u2
- G-FLEN 7/5/3 heads -> S5.8 explicit ("7B/5B/3B heads, ext-start 7/5/3"). SPEC WINS over task label. DONE.
- G-WIN no horizon -> S6.6 OPEN: "implement plateau/decay/floor shape; gate byte-identity on plateau only." Gate-on-plateau correct; mechanism stays under tracked R-103/R-108. DONE.
- G-EXT uncapped extension -> no cap in spec; consistent with S5.8 backext extend-to-mismatch. DONE.

### enc-u3
- G-LONG38 len>38 -> S5.8 OPEN R-026: "implement observed 38->39 flip; record, do not fix." DONE (tracked R-026).
- G-P P clamp -> S5.8: "P>=10 nominal 12"; clamp P<10 to 10, nominal = caller config. DONE.
- G-BACKEXT threshold -> S5.8: cap-7 DEAD; >0 vs >=1 identical for integer lengths. No gap. DONE.
- G-L9SCOPE scope-blind -> S5.9: identical cost models both paths. DONE.
- G-SPLIT x1+0 branch -> S5.4 OPEN CAPS/R-057: "implement the static branch; gate on observed caps." DONE (tracked R-057).
- G-TOK16385 gate -> S5.4c: interior tok<=16384; tail-race 16385 exists but Apple decoders reject. Gate correct; race policy = scheduler. DONE.

## Lane-internal, no spec query (13)
- dec-u1 G11/G12/G13: COMP-wire/recents/overhang deferred to u3 landing. Not spec gaps.
- dec-u2 G15: u3 integration review. Merge-lane task.
- dec-u3b G-u3-7/G-u3-8: scratch-alloc strategy + COMP-truncation interim. Merge/fetch-lane tasks.
- enc-u1 G6/G17: spec-verbatim / no-ambiguity notes. G14/G15: N/A until COMP lands (merge must add restore-on-fallback + terminator). G18: include hoist (merge hygiene). G19: determinism by construction.
- enc-u2 G-TAB: table-carve derivation (fits all 4 scratch sizes exactly). Internal design; spec constrains sizes + byte-identity only. Merge-lane confirms carve vs base.
- enc-u3 G-TERM: u4-owned emission site.

## Escalated queries (37)

### DEC framing
- Q1 MAJOR | dec-u1 G2+G3 | COMP header: bo/fo field widths + base + block len? | Opt: A u16LE hdr9 block-start base len fo+10 (chosen) / B u32 widths / C mixed | Affects: dec-u1 walker, dec-u3b footer parse, harness byte-layout pin vector.
- Q8 MAJOR | dec-u1 G5 | What rejects RAW-1000 (S2.4 cites, no mechanism)? | Opt: A size cap / B TIER gate / C C7 / D other gate + vector | Affects: dec-u1 (over-ACCEPT risk), harness.
- Q9 MAJOR | dec-u1 G6 (links R-010) | Sizer depth: framing-only (C2-C6+tags+trunc) or also payload-invalid (footer modes/counts, Kraft, replay C13-C21)? | Opt: A framing-only (chosen) / B full-reject parity with decoder | Affects: dec-u1, harness sizer-vs-decoder matrix.
- Q10 MINOR | dec-u1 G7 | Entry gate on sizer (src>MAX -> 0)? | Opt: A gate by analogy (chosen) / B decode-only, sizer over-rejects | Affects: dec-u1. Note U4 >2G unprobed either way.

### DEC COMP decode (fetch path)
- Q2 MAJOR | dec-u2 G3 + u3b G-u3-2 | m1..m4 -> substream map? | Opt: A footer order tok,len,lit,dist (chosen) / B fetch order lit,tok,len,dist | Affects: dec-u2/u3b, harness modes-[1,1,1,0] vector (fresh-22 pair S3.13).
- Q3 MAJOR | dec-u2 G12 + u3b GAP-F1 | Lane-header layout in [bo,fo): field widths/positions, ib/region/starts, substream boundaries? | Opt: need layout pin + dissection vector (u32 assumed interim) | Affects: dec-u2/u3b — COMP blocked until closed.
- Q4 MAJOR | u3b GAP-H1 | Huffman two-level bit layout (11x3b meta packing, bitmap lane0 position, packed-lengths/symbols round-robin order S3.8) + table-build inputs (group->length map)? | Opt: need bit-level header dissection of one HUFFMAN substream | Affects: dec-u3b — COMP blocked.
- Q5 MAJOR | u3b GAP-L1 | Lit-run extension codec algorithm (S3.10 escapes 3/7|0x1f, ff+u32, lit_run=lit-1, L195/258 step)? | Opt: need lenbytes worked example | Affects: dec-u3b — COMP blocked.
- Q6 MAJOR | u3b GAP-L2-codec | Match-len codec: inline len-field base, escape chain? | Opt: need decode vectors | Affects: dec-u3b — COMP blocked.
- Q7 MAJOR | u3b GAP-D1 | Dist-symbol format (sb/low3 packing) + suffix bit fetch (lane bitpos advance, batch-16 refill S3.5/S6.1)? | Opt: need dist-stream dissection incl sb0-advance + wrap-concat round 2 | Affects: dec-u3b — COMP blocked.
- Q19 MINOR tracked R-011 | u3b GAP-R1 | sb0-HUFFMAN (D01-D05) + unaligned-sb3 (E04) via H1 harness. | Opt: per R-011 | Affects: dec-u3b, harness.

### DEC checks/semantics
- Q12 MINOR | dec-u2 G1 | C8..C12 gate-name pins (meanings inferred: modes/count0/lane/Kraft/bitmap)? | Opt: A inferred names stand / B rename per battery | Affects: dec-u2 (naming only).
- Q13 MINOR tracked R-116 | dec-u2 G4 | End-check relative order C17..C21? | Opt: A numeric (chosen) / B per dual-fault vectors | Affects: dec-u2.
- Q14 MINOR | dec-u2 G5 (+u3b G-u3-5 residual) | C18 scope: lit-underuse routing + C15-collapse shape? | Opt: need LIT-overhang-vs-leftover matrix | Affects: dec-u2/u3b.
- Q15 MINOR tracked R-015 | dec-u2 G7 | C14-vs-match-C16 order? | Opt: A E1 C14-first (chosen) / B reverse | Affects: dec-u2/u3b. Gate on dst-prefix vectors per S4.3.
- Q16 MINOR | dec-u2 G10 + u3b L2-floor | Decoder min-len2 floor: reject len<2 or accept? | Opt: A accept/no-floor (chosen) / B reject per S3.9.b | Affects: dec-u2/u3b, harness len<2 vector.
- Q17 MINOR + LANE CONFLICT | dec-u2 G11 (no reject) vs u3b G-u3-4 (reject fail-closed) | sel 5..7 legal? | Opt: A accept / B reject | Affects: dec-u2/u3b — conflict must rule one way; harness sel5/6/7 forge.
- Q18 MINOR | dec-u2 G13 | First-block lit0 (S4.1.b): first token's lit field, or lit_count==0? | Opt: A first-token lit (chosen) / B lit_count==0 | Affects: dec-u2.

### Cross-lane API/harness rulings
- Q11 MINOR | dec-u1 G9 + enc-u1 G5 | NULL/crash divergence: spec (App C M1) says SIGSEGV; both ports return 0. | Opt: A harness expects 0, no crash (requested) / B reproduce crash | Affects: dec-u1, enc-u1, harness (all NULL vectors).
- Q24 MINOR | enc-u1 G11 | M2 residue (dst[ret..cap) 3B/9B): model or waiver? | Opt: A supply residue model / B harness never asserts past-ret bytes (requested) | Affects: enc-u1, harness.

### ENC dispatch/levels
- Q20 MAJOR (spec-internal conflict: S1.2 full 0xE00-form vs S5.3/CONST#23/D5 bare) | enc-u1 G1 | Level representation? | Opt: A bare-only 0/1/5/9 (chosen) / B full-only 0xE00-form / C accept both | Affects: enc-u1, harness (all selector vectors). One-line flip.
- Q21 MINOR tracked R-102 | enc-u1 G4 | n=0 + invalid level: ff or 0? | Opt: A 0 dispatch-pre-S0 (chosen) / B ff | Affects: enc-u1.
- Q34 MAJOR (spec-internal conflict: S5.7c fresh>=6 vs S7.3 fresh in (3,7]) | enc-u3 G-E01FLOOR | E01 fresh floor? | Opt: A 6 spec-row-wins (chosen) / B 4 | Affects: enc-u3, harness E01 pairs. One-line flip.

### ENC encode-side gates
- Q22 MINOR | enc-u1 G8 (CONST#22 notes enc guard exists) | S6.5 gate scope on encode? | Opt: A src_size-only (chosen) / B src|dst like decode | Affects: enc-u1.
- Q23 MINOR | enc-u1 G9 | >MAX encode inputs? | Opt: A reject 0 (chosen) / B multi-RAW split | Affects: enc-u1. Apple >MAX behavior unknown.

### ENC finder/lazy
- Q25 MINOR | enc-u2 G-END | Hash word load order? | Opt: A LE p[0]-low (chosen) / B BE | Affects: enc-u2 byte-identity. One-line flip.
- Q26 MINOR | enc-u2 G-COL | h1/h2 same-table same-slot collision winner? | Opt: A h1 last-write (chosen) / B h2 | Affects: enc-u2 byte-identity.
- Q27 MINOR | enc-u2 G-REC | Probe-recency residual: true recency-order detail beyond R==H rule (S5.8 pins R==H REP-code part)? | Opt: A dist-equality vs live recents stands (chosen) / B refined order | Affects: enc-u2/u3.
- Q28 MAJOR | enc-u2 G-VIS + enc-u3 G-VIS | P-VIS/S-VIS predicates + anchor update rule? | Opt: need predicate definitions (AND-gate + step fn shipped) | Affects: enc-u2/u3, L1 byte-identity.
- Q29 MAJOR tracked R-002 | enc-u2/u3 G-F5 | F5 finder-skip +1..+5 trigger? | Opt: per R-002; no byte-identity claim on skip-affected cells meanwhile | Affects: enc-u2/u3, harness.
- Q30 MINOR | enc-u2 G-SHORT | Short-tail (<7B) hashing? | Opt: A loadable-heads-only (chosen) / B zero-pad / C skip | Affects: enc-u2.
- Q31 MINOR | enc-u2 G-H2W | h2 word width/packing? | Opt: A 5B-head zero-extended 64-bit (chosen) / B other | Affects: enc-u2.
- Q32 MINOR | enc-u3 G-SB | sb inverse: suffix width model? | Opt: A sb bits, max 2^(sb+4)-8 (chosen) / B other | Affects: enc-u3. One-fn flip.
- Q33 MINOR | enc-u3 G-SHORTDIR | L5 Dlen/Dsb direction in 4*Dlen>Dsb+4+P? | Opt: A next-minus-cur signed dl>0 (chosen) / B reverse | Affects: enc-u3. Caller-flippable.
- Q35 MINOR | enc-u3 G-EXTLIT | +1 rival extralits accounting? | Opt: A +1 skipped literal (chosen) / B same count | Affects: enc-u3. One-arg flip.
- Q36 MINOR | enc-u3 G-ORDER | Lazy precedence: short-block vs +1rep0/cost vs +2 order? | Opt: A short-block-first, +2-after-+1-loses (chosen) / B other | Affects: enc-u3.
- Q37 MINOR tracked R-100 | enc-u3 G-FO | fo model? | Opt: per R-100; gates take (D,fo)/(outpos,n) as inputs meanwhile | Affects: enc-u3, harness boundary pairs.

## Unresolved list (needs coordinator/spec-lane/harness action)
- All 37 queries above. Tracked-in-spec subset (no new spec work, await battery): Q13 R-116, Q15 R-015, Q19 R-011, Q21 R-102, Q29 R-002, Q37 R-100 (+ Q9 links R-010, enc-u2 G-WIN links R-103/R-108).
- Spec-internal conflicts needing ruling: Q20 (S1.2 vs S5.3/CONST#23), Q34 (S5.7c vs S7.3).
- Lane conflict needing ruling: Q17 (dec-u2 vs dec-u3b on sel5..7).
- Harness rulings needed: Q11 (NULL->0), Q24 (past-ret waiver/model).
- COMP-decode blocked until: Q2/Q3/Q4/Q5/Q6/Q7 (+Q19 for sb0-HUFFMAN corners).
- L1/E01 byte-identity blocked until: Q28 (+Q34 floor ruling).
