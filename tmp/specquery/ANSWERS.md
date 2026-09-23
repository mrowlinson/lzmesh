# SPECQUERY ANSWERS — 37 escalated queries, evidence-side rulings

Lane: spec-answerer. Sources: SPECFINAL S1-S7+AppA-E, FINDINGS CR ids, 02 scaffold (lines 1-1001), KICKOFF, 10 §10.2 window. No implementer files read. Order MAJOR→MINOR. Confidence: PROVEN (multi/byte-exact) / PROBABLE (single-leg or normative-interim) / OPEN-guess (no evidence + probe instruction).

## MAJOR

### Q1 (dec-u1 G2+G3) COMP header widths/base/len — RULE Opt A
RULE: COMP header MUST be tag(1) + ds u32LE @1 + bo u16LE @5 + fo u16LE @7; offsets from block byte 0; block len = fo+10. Reject B/C.
Evidence: KICKOFF (two u16le, advance 10+second); 02 S2.3; SPECFINAL S2.3; CR-042 (184/184 fo checks), CR-053 (walk 16/16), CR-102 (S3.13 bo16 fo16), CR-125 (5200 walk-exact), CR-585 (smoke `01 64000000 0c00 0c00`).
Confidence: PROVEN.

### Q8 (dec-u1 G5) RAW-1000 reject mechanism — RULE Opt C primary
RULE: C7 strict no-trailing gate on walk/sizer side MUST reject when END does not land exactly (trailing bytes past END / gap). Decoder-side MUST return on END and ignore trailing (S4.8). Pin vectors: RAW-1000+END exact → sizer accept; RAW-1000+END+k trailing → sizer 0 AND decoder 1000. Fallback branch: probe lacking END entirely → S4.8 exhaustion rule (written==cap ? written : 0).
Evidence: SPECFINAL S2.4 (C7 strict, no-trailing rejects; 16 trailing ignored), S4.8, S2.8; G1/G4 sizer-strict vs decoder-lenient split; CR-053, CR-092, CR-093, CR-094, CR-095, CR-125, CR-127.
Confidence: PROBABLE (probe bytes unseen; both branches falsifiable).

### Q9 (dec-u1 G6, links R-010) sizer depth — RULE Opt A
RULE: sizer MUST be framing-only: tags + C1–C7 + truncation + END-exact + zero trailing (02 S2.8 walk verbatim). Payload-invalid (footer modes/counts, Kraft, replay C13–C21) MUST be decoder-only. Proof: walk-ok + decode-0 forges exist.
Evidence: 02 S2.8 (reads tags/offsets/END only) + S1.8/S4.5.a (size by walking); CR-076/077/078 (walk-ok forges → 0: C15/C18/C19/C20/C17), CR-042, CR-053, CR-125.
Confidence: PROVEN.

### Q2 (dec-u2 G3 + u3b G-u3-2) m1..m4 map — RULE Opt B (flip chosen A)
RULE: m1=lit, m2=tok, m3=len, m4=dist (fetch order). Mode nibbles ascend bits 2:0/5:3/8:6/11:9 = lit/tok/len/dist; Append/Fetch call order A1..A4/F1..F4 = lit,tok,len,dist; pack m1|m2<<3|m3<<6|m4<<9. Footer COUNT slots stay tok,len,lit,dist (separate fact, unchanged). Harness modes-[1,1,1,0] (=0x49) is symmetric, cannot disambiguate; confirm with asymmetric-modes vector.
Evidence: 02 S2.5 flags layout; SPECFINAL S2.5 + S3.1; CR-050 (per-mode-bit forges 180/180), CR-073 (331/331), CR-332 (F1=+6 lit, F2=+2 tok, F3=+4 len, F4=+8 dist; A1=lit..A4=dist).
Confidence: PROVEN.

### Q3 (dec-u2 G12 + u3b GAP-F1) lane layout in [bo,fo) — RULE layout pin
RULE: no lane-header at region start. Region MUST be lane payloads [bo,bo+payload) + index at END (payload..fo). index_bits = last_byte>>3 (1..23); index_size = max(4,(7*ib+12)>>3); 7 packed LSB-first fields = lane0..6 byte lens; lane7 = remainder; starts cumulative, each <= payload; field read via u32le load (S3.3.f; interim-u32 CONFIRMED as read idiom, not a header struct). Substream boundaries are lane bit-positions (headers chain per S3.6), not byte offsets. Dissection vector: c_code200k ib5 index `39 ca 18 5f 2c` → fields 25,17,18,17,17,15,17 lane7=18; empty case S3.13 (bo==fo==16).
Evidence: 02 S3.3/S3.3.f; SPECFINAL S3.3; CR-069 (115/115), CR-070 (lane7 implicit, spare bits), CR-100 (68/68 ib + OR-top5), CR-101.
Confidence: PROVEN.

### Q4 (u3b GAP-H1) Huffman two-level layout + table-build inputs — RULE pin
RULE: per HUFFMAN substream from lane 0 MUST: refill → 11×3b meta → refill → 32b group bitmap (LSB-first, nonzero) → build meta table (Kraft 1024) → decode used=8*popcount lengths via S3.5 batched round-robin across ALL 8 lanes (no re-align) → scatter ascending (set bit g ← next 8 values → length[8g..8g+7]) → build 256-symbol table (Kraft 1024) → decode count symbols. Codes canonical ascending, bit-reversed LSB-first, 2^maxlen table-index; maxlen 10/5. Decoder inputs = transmitted lengths (package-merge encoder-side only). Dissection vector: h_skew250 lane0 `09 00 00 00 00 02 00 00 0c` (meta0=1 meta1=1 rest 0; bitmap 0x100).
Evidence: 02 S3.7/S3.8; SPECFINAL S3.7/S3.8; CR-073 (331/331 parse, 0 Kraft failures), CR-074 (groups 180/180, Kraft 331/331), CR-020/021 (runtime lengths Kraft=1 ×4 corpora).
Confidence: PROVEN.

### Q5 (u3b GAP-L1) lit-run extension codec — RULE pin
RULE: decode_len(short,escape) MUST: short!=escape → short; else extra=*cur++, extra==255 → u32le (cursor+=4), return escape+extra. Escapes: lit 3, rep-len 7, new-len 31. Value 255 → 5B (`ff ff 00 00 00`). lit_run = lit-1 (first-byte pre-emit; total=(first?1:0)+Σlit_run+Σml==ds). Only exact byte-count step: extra 254→1B / 255→5B (lit_run 257→1B / 258→5B). "L195" names no separate boundary in evidence; implement escape+extra rule. Worked: S3.13 (`07` + `ff f6 ff ff 00` → mc16777213 ml16777215); N263/264/265 ladder.
Evidence: 02 S3.10; SPECFINAL S3.10; CR-066 (ladder 3/4/7/8/31/32/255/256/300/64K), CR-064 (total identity, mc0 legal), CR-102/103 (S3.13 replay).
Confidence: PROVEN.

### Q6 (u3b GAP-L2-codec) match-len codec — RULE pin
RULE: rep (new=0): len_short 0..6 direct, 7→escape. New (new=1): 0..30 direct, 31→escape. Base = escape+extra via lenbytes (ff→u32 chain per Q5). match_length = match_code+2; mc0 legal (FORMAT min 2). Vectors: run64 `07`+`36` (mc61 ml63); N34 `74` (len20); N35 `7f`+`00` (mc31 ml33); rep7esc `c7`+`41 01 01`; N200p3 `bf`+`a4`.
Evidence: 02 S3.9/S3.10; SPECFINAL S3.9/S3.10; CR-063 (20+ tokens, widening), CR-066.
Confidence: PROVEN.

### Q7 (u3b GAP-D1) dist-symbol + suffix fetch — RULE pin
RULE: symbol MUST be (sb<<3)|low3; d=(8<<sb)+low3+8*suffix-7 (u32). Suffix i MUST come from lane i%8 LSB-first, in a separate pass after the 4th substream from continued bitpos (no re-align), batch-16 all-lanes refill. Slot MUST advance over ALL distances incl sb=0 (0 bits). Wrap-concat across rounds. Worked: B2 RAW suffix h_tiny60 dsyms `0c 0a 09 14` → sb1,1,1,2 bytes `02 03 03 05` → suf 0,1,1,1 → d 13,19,18,37; M2 dc8 / M3 dc9 (suf8→lane0) / M4 dc19 (no mark at 16). Corners sb0-HUFFMAN + unaligned-sb3 → Q19/R-011.
Evidence: 02 S3.11/S3.5.b/S3.6.b; SPECFINAL S3.11/S6.1/S3.5; CR-158 (reader sb0..21), CR-156 (i%8, 602/602 + 33500/33500 replays), CR-157 (separate pass), CR-074 (B2 vector).
Confidence: PROVEN (modulo R-011 corners).

### Q20 (enc-u1 G1) level representation — RULE layered (B at boundary, A interior)
RULE: no conflict; scope differs. API boundary MUST accept FULL 0xE00-form ONLY (0xE00/0xE01/0xE05/0xE09; all else → 0; full-integer match, no low-byte masking). Interior MUST dispatch on BARE value after sub-0xE00 (0→L0 1→L1 5→L5 9→L9 else fail-0). Port entry comparison MUST match full-form (flip chosen-A line at entry); bare below strip point. One-line flip at entry.
Evidence: 02 S5.7.a (low byte = level); SPECFINAL S1.2/S1.3/S5.3/CONST#23; CR-022 (sub 0xE00, cmp 9, mask 0x223), CR-964 (bare cmp w5 routes), CR-040 (sweep 4/16), CR-1010/1012/1013 (16/16 dispatch, invalid pre-S0 DISP x0).
Confidence: PROVEN.

### Q34 (enc-u3 G-E01FLOOR) E01 fresh floor — RULE A-nominal, no flip
RULE: neither bare constant universal; floor is geometry/texture-dependent inside S7.3's (3,7] envelope. B(4) REFUTED (L4 MISS 13/13 d8..d512). A(6) stands nominal (clean-gap: 6/6 seeds L6+ hit); L1FAST geometry shows 7 (L6 MISS / L7 HIT adjacent). Implement probe/minlen rule (Q28), gate E01 fresh-6/7 cells per-cell vs Apple, never assert a universal constant. S5.7c/S5.8 "6" = nominal row; S7.3 "(3,7]" = cross-texture envelope. No flip.
Evidence: SPECFINAL S5.7c/S5.8/S7.3; CR-148 (tiers, step 6 clean), CR-897 (L6 MISS/L7 HIT), CR-898 (L4 13/13 MISS), CR-900 (M1 minlen 7 L1FAST).
Confidence: PROBABLE (envelope edges + mechanism → R-024).

### Q28 (enc-u2 G-VIS + enc-u3 G-VIS) P-VIS/S-VIS + anchor update — RULE pin
RULE: step(pos) MUST be 1+((pos-anchor)>>8), anchor init 1. VIS chain: v0=anchor, v_{n+1}=v_n+step(v_n) (step1: every pos ≤257; step2: anchor-parity only 257..511; step3: every 3rd from 513: 513,516,519,522,525…). P-VIS ⟺ probe P ∈ chain. S-VIS ⟺ source S=P-d ∈ chain (visited ⇒ inserted; skipped miss-gaps NEVER inserted). L1 take ⟺ P-VIS AND S-VIS. Anchor update: on take at P, anchor ← P (take shifts anchor; flips step2 parity). L1 row: rep0-2B check + single-hash probe, no lazy, miss-gaps not filled. Goldens: P255 HIT; P258 MISS; P259 HIT; P513 HIT; P516 MISS (VIS + S488 UNV); P519 HIT. Residuals U1..U5 (profitability arithmetic, rep-partial, step3+ beyond 525, hash-only anchor-flip, even-VIS S) stay gated per-cell.
Evidence: CR-1004 (deck/step/anchor), CR-1005 (288/288 refined), CR-1006 (P516/S488 lldb), CR-1007/1008 (MUSTs), CR-896..900 (L1FAST: blind L≤6, rep0-2B, single-hash); SPECFINAL S5.7c.
Confidence: PROVEN (core rule; U1..U5 OPEN per CR-1007).

### Q29 (enc-u2/u3 G-F5) F5 finder-skip trigger — RULE R-002 interim (tracked)
RULE: trigger mechanism OPEN per R-002 (known: NOT run length; correlates far-probe). Interim normative: implement AND-gate + step fn as shipped; NO byte-identity claim on skip-affected cells until R-002 predicts F5 delays byte-exact; decoder unaffected.
Evidence: SPECFINAL S5.8 OPEN MAJOR R-002 + App E R-002 battery (shift-map/insert/L-sweep/alphabet/early-miss/rhythm/load/T2-lottery).
Confidence: PROBABLE (normative interim; mechanism OPEN).

## MINOR

### Q10 (dec-u1 G7) sizer entry gate — RULE Opt A interim
RULE: sizer MUST gate by analogy (reject src with bit31 set, mirroring S6.5 entry gate). >2G unprobed either way (U4) → gate conformance on ≤2G inputs only.
Evidence: SPECFINAL S6.5 (entry gate src_len|dst_cap bit31; per-block C3 ds=MAX accept / MAX+1 reject; U4 srclen-half unprobed) via CR-1144/1188/1189/1190/1291; 02 S1.6 MAX scope.
Confidence: PROBABLE.

### Q19 (u3b GAP-R1) sb0-HUFFMAN + unaligned-sb3 — RULE R-011 interim (tracked)
RULE: implement i%8 + all-slots-advance incl sb=0 (Q7); gate conformance on RAW-lane vectors until R-011 closes via H1 harness (D01-D05 sb0-HUFFMAN + E04 unaligned-sb3).
Evidence: SPECFINAL S3.11 OPEN R-011 + App E R-011.
Confidence: PROBABLE (normative interim; corners OPEN).

### Q12 (dec-u2 G1) C8..C12 gate names — RULE Opt B (naming only)
RULE: C8..C12 MUST keep 02 S2.6 count-gate meanings (C8 tok!=0; C9 tok<=ds; C10 len<=ds; C11 lit<=ds; C12 dist<=tok). Inferred modes/count0/lane/Kraft/bitmap concepts belong to S2.6/S3.3/S3.7/S3.8 fetch/header clauses; label fetch gates distinctly, never C8..C12.
Evidence: 02 S2.6; CR-052 (TOK0 15/15 reject, TOK±1 reject; C9–C12 309/309 consistency), CR-042.
Confidence: PROVEN.

### Q13 (dec-u2 G4) end-check order C17..C21 — RULE Opt A interim (tracked R-116)
RULE: implement numeric/E1-model order interim; gate on dst-prefix vectors + dual-fault cells vs Apple, never on order asserts. Relative order OPEN per R-116.
Evidence: SPECFINAL S4.3 OPEN R-116 + App E R-116.
Confidence: PROBABLE (normative interim; order OPEN).

### Q14 (dec-u2 G5 + u3b G-u3-5 residual) C18 scope — RULE pin
RULE: C15 MUST be unobservable as pre-check (collapses into C18). Mid-loop lit-copy MUST zero-fill overrun without pre-reject. All lit accounting enforced at block end: consumed<litc → C18 reject; token-run overhang → zero-fill then C18 reject; MATCH overhang → truncate to ds (C17 clamp-down); tokens-remain-after-fill → C21. Matrix: underuse→C18 / exact→pass / overhang→C18 / match-over→truncate.
Evidence: SPECFINAL S4.3/S4.4/S4.1; CR-076 (C15→0), CR-077 (C18/C19/C20 6/6 walk-ok→0; C21), CR-078 (C17 clamp-down/reject-under).
Confidence: PROBABLE (full overhang-vs-leftover matrix awaits battery).

### Q15 (dec-u2 G7) C14-vs-C16 order — RULE Opt A interim (tracked R-015)
RULE: implement E1 C14-first interim; gate on dst-prefix vectors per S4.3, never on order asserts. PC order OPEN per R-015 (W6-71 lldb).
Evidence: SPECFINAL S4.3 OPEN R-015/R-016 + App E R-015.
Confidence: PROBABLE (normative interim; order OPEN).

### Q16 (dec-u2 G10 + u3b L2-floor) len<2 floor — RULE Opt A
RULE: accept/no-floor. S3.9.b is an accept-rule (mc0 legal, MUST accept), not a reject-rule; grammar-expressible ml≥2 always; nothing to reject. B misreads S3.9.b. Harness len<2 vector MUST expect accept (mc0 → ml2).
Evidence: 02 S3.9.b; SPECFINAL S3.9/S7.3; CR-064 (mc0 legal MUST-accept, terminators OVER+2), CR-145 (real rep-0 L2 non-terminator).
Confidence: PROVEN.

### Q17 (dec-u2 G11 vs u3b G-u3-4) sel5..7 — RULE Opt A, conflict resolved for dec-u2
RULE: accept. Category correction: no sel field exists for new=1; sel 5/6/7 = new-dist tokens with len_short 8..15/16..23/24..31 (bits 4:3 are len-hi). Rejecting them breaks most real matches. sel3 (rep3): decoder MUST accept all 32 values; encoder MUST never emit. u3b G-u3-4 fail-closed MUST flip. Harness sel5/6/7 forge MUST expect accept.
Evidence: 02 S3.9 bit table; CR-063 (New8 `28` sel5; N24 `74` sel6; N34 `7e` sel7; rep3 forged legal), CR-963 (MUST accept rep3 32 values; MUST NOT emit), SPECFINAL S3.9/P-D9.
Confidence: PROVEN.

### Q18 (dec-u2 G13) first-block lit0 — RULE Opt B (flip chosen A)
RULE: lit_count==0. 02 S4.1.b verbatim: first block compressed AND literal_count==0 → reject. First token's lit field irrelevant (first-byte rule emits literals[0] pre-token; litc==0 ⇒ no literals[0]). One-line flip.
Evidence: 02 S4.1.b; SPECFINAL S4.1; CR-075 (litc==0 forges →0), CR-080 (first-block global0 requires litc≥1; 2nd-block litc0-RAW accepted).
Confidence: PROVEN.

### Q11 (dec-u1 G9 + enc-u1 G5) NULL/crash — RULE Opt A (harness ruling)
RULE: harness MUST expect 0, no crash. App C M1 SIGSEGV documents APPLE's UB on SDK-Nonnull violation (measurement), not a port MUST. Ports MUST fail closed (return 0) and MUST NOT deliberately crash. Needs spec amendment scoping M1 Apple-observed vs port-MUST.
Evidence: App C M1 + CR-1206/1209/1212; CR-128 (SDK Nonnull, crash allowed), CR-129 (NULL matrix, 7 SIGSEGV cells, enc/dec asymmetries).
Confidence: PROBABLE (harness ratification needed).

### Q24 (enc-u1 G11) M2 residue — RULE Opt B interim (harness ruling)
RULE: harness MUST NOT assert past-ret bytes. No exact residue-byte model proven; determinism + cap-respecting shape PROVEN. Upgrade to A needs new OPEN (residue model).
Evidence: App C M2 (3B/9B determ, cap-respecting); SPECFINAL S5.5 (rollback residue in pads); CR-132 (enc staging 9/11/16/26).
Confidence: PROBABLE.

### Q21 (enc-u1 G4) n=0 + invalid level — RULE Opt A interim (tracked R-102)
RULE: 0; dispatch runs pre-S0. Invalid dispatch rejects before S0 zero-handling (DISP x0 all 12 invalid; T2 absent). n=0+valid → ff. Invalid+n=0 untested → R-102 closes via 2-cell deck.
Evidence: SPECFINAL S1.2/S1.7 + App E R-102; CR-964 (S0 dispatch-first), CR-1010 (12 invalid no-T1/T2), CR-1012 (OPEN invalid+n0; NOT DISP-hit-then-fail), CR-130 (enc0=ff valid-only).
Confidence: PROBABLE (normative interim; cell OPEN).

### Q22 (enc-u1 G8) S6.5 gate scope on encode — RULE Opt A interim
RULE: src_size-only. Encode dst writes bounded by needed (cap is pure bound, unsigned compare, no signed-arithmetic hazard); src_len bit31 breaks size arithmetic → gate src. B would over-reject valid large-cap encodes. Decisive probe: small src + cap≥0x80000000 → A predicts success, B predicts 0. Tracks U4/R-106 (>2G).
Evidence: SPECFINAL S6.5 + CONST#22 (separate enc guard); S4.5 (encode no trunc-cap).
Confidence: PROBABLE.

### Q23 (enc-u1 G9) >MAX encode inputs — RULE Opt A
RULE: reject 0. 02 S1.6 MAX bounds INPUT size; S6.5 entry gate (src bit31) bars >2G src from running at all; B (multi-RAW split) requires encoding a barred input. Apple >MAX unprobed (U4) — zero B evidence exists.
Evidence: 02 S1.6; SPECFINAL S6.5/U4.
Confidence: PROBABLE.

### Q25 (enc-u2 G-END) hash word load order — RULE Opt A
RULE: LE p[0]-low. Platform + format LE convention (all ints LE; u32 vector pins LE); hash words follow. One-line flip check: byte-identity on any hashed (non-tiny) cell decides finally.
Evidence: 02 S1.5 (LE); SPECFINAL S1.7/S5.7.d/CONST#5; CR-942/1307/1316 (consts + formulas).
Confidence: PROBABLE.

### Q26 (enc-u2 G-COL) h1/h2 same-slot winner — RULE A stands interim, OPEN-guess
RULE: h1 last-write stands interim (one-line flip). No in-scope evidence pins insert order; R-002 battery (insert/order limbs) subsumes.
Guess instruction: forge same-slot collision cell (two heads → same slot, distinct positions/takes), byte-compare vs Apple; flip to h2 on mismatch. Do NOT assert winner in conformance until cell runs.
Evidence: SPECFINAL S5.8 + App E R-002 (no pinning CR in scope).
Confidence: OPEN-guess.

### Q27 (enc-u2 G-REC) probe-recency residual — RULE Opt A interim
RULE: dist-equality vs live recents stands (R==H REP-code / H-alone NEW-code, NOT fixed rep-first). Residual order detail beyond the pinned part tracked (R-020/R-021/R-043/R-044 duel/tie batteries); no byte-identity claim on duel cells meanwhile.
Evidence: SPECFINAL S5.8 (pins R==H part).
Confidence: PROBABLE.

### Q30 (enc-u2 G-SHORT) short-tail hashing — RULE Opt A stands, byte-invisible
RULE: loadable-heads-only stands; choice byte-invisible. Parser 9B look-ahead gate (S5.4 pos+9<=size; both-paths) dominates: rem<9 takes never happen regardless of hashing; tail hashing pollutes nothing observable (stream end; no later positions). A/B/C byte-identical at stream tail. Keep A (no overread).
Evidence: SPECFINAL S5.4 (9B floor); CR-150 (rem sweep 8 MISS / 9 HIT both paths; parser-not-hasher), CR-330 (no overread <8B remain).
Confidence: PROBABLE.

### Q31 (enc-u2 G-H2W) h2 word width/packing — RULE Opt A interim
RULE: 5B-head zero-extended 64-bit stands. LE low-byte packing per format convention. One-fn flip check via byte-identity on 5B-head cells.
Evidence: 02 S1.5; SPECFINAL S5.8 (7B/5B/3B heads, ext-start 7/5/3) + CONST#5; CR-149/151 (3B width proof).
Confidence: PROBABLE.

### Q32 (enc-u3 G-SB) sb inverse width model — RULE Opt A
RULE: sb bits, max 2^(sb+4)-8. Exact S3.11.a inverse: v=d+7, sb=floor(log2 v)-3; d_max(sb)=2^(sb+4)-8 (sb0→8, sb8→4088 ✓). One-fn flip (no flip needed).
Evidence: 02 S3.11.a; CR-109 (k ranges 0..28 table), CR-158 (sb0..21 recon).
Confidence: PROVEN.

### Q33 (enc-u3 G-SHORTDIR) L5 Dlen/Dsb direction — RULE Opt A
RULE: next-minus-cur, dl>0. Skip-iff-next-sufficiently-longer is the coherent lazy reading; B (skip-iff-current-longer) inverts lazy intent. Caller-flippable; decide finally via L5 byte-identity on short-rule cells.
Evidence: SPECFINAL S5.8 (L5 short rule, P≥10 nom 12, thresh6); short/lazy batteries R-020/R-022/R-041.
Confidence: PROBABLE.

### Q35 (enc-u3 G-EXTLIT) +1 rival extralits — RULE Opt A
RULE: +1 skipped literal. Grammar-forced: rival parse at p+1 MUST cover byte p as a literal (coverage identity total=(first?1:0)+Σlit_run+Σml==ds). One-arg flip (no flip needed).
Evidence: 02 S3.9.a; SPECFINAL S5.8 (score -4*extralits); CR-064 (total identity), CR-137 (deferral exists).
Confidence: PROVEN.

### Q36 (enc-u3 G-ORDER) lazy precedence — RULE Opt A interim
RULE: short-block-first; +2 after +1-loses; S5.8 chain backext→long→cost→+1rep0→+1hash→+2rep0-only. Step5-vs-6 fine order explicitly OPEN; no byte-identity claim on order-sensitive cells meanwhile (R-020/R-039/R-044).
Evidence: SPECFINAL S5.8; CR-339 (rep-first consistent), CR-340 (step5-vs-6 UNTESTED OPEN).
Confidence: PROBABLE.

### Q37 (enc-u3 G-FO) fo model — RULE R-100 interim (tracked)
RULE: gates take (D,fo)/(outpos,n) as inputs; implement TIER-1 D>fo + TIER-2 outpos≤n exactly; gate on boundary pairs (21/22, 110/111, 74/75, 41/42, 52/53, tails D9/D13). n=1 fo=10 shape + general fo model await R-100.
Evidence: SPECFINAL S5.3 OPEN R-100 + App E R-100; CR-1010 (gates 55/55, goldens), CR-1012/1013 (OPEN fo model).
Confidence: PROBABLE (normative interim; model OPEN).

## Counts + unresolved

Answered 37/37. PROVEN 16 (Q1 Q9 Q2 Q3 Q4 Q5 Q6 Q7 Q20 Q28 Q12 Q16 Q17 Q18 Q32 Q35). PROBABLE 20 (Q8 Q34 Q29 Q10 Q19 Q13 Q14 Q15 Q11 Q24 Q21 Q22 Q23 Q25 Q27 Q30 Q31 Q33 Q36 Q37). OPEN-guess 1 (Q26, collision-cell probe specified).
Flips required: Q2 (labels A→B), Q17 (u3b fail-closed → accept), Q18 (A→B), Q20 (entry line → full-form). No-flip defended: Q34 (A nominal + envelope), Q9/Q16/Q32/Q35 (chosen stands, proven).
Unresolved list: Q26 (only OPEN-guess); tracked-OPEN interims Q29/R-002 Q13/R-116 Q15/R-015 Q19/R-011 Q21/R-102 Q37/R-100 Q34/R-024 Q28-U1..U5; harness ratifications Q11 Q24; Q8 fallback branch if probe lacks END.
Wall: zero forbidden contacts. No implementer files read. No commits.

