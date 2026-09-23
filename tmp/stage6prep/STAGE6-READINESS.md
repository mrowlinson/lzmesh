# STAGE6-READINESS — convergence readiness (03 Stage 6, R3.43 behavior-only)

Role: cleanroom-re prep. Wall intact: reads = KICKOFF-CLEANROOM; 03 full; 02 L1–1001;
10 L133–298; FINDINGS.md L1–140 (v0.1; v0.2 concurrent below L140 unread);
DERIVATION-CLEANROOM.md; tmp top-level *.md finding files. No port contact of any kind.
No LZMESH tmp, no Part B, no other docs, no git content. This file stages seeds +
owner procedure only. Stage 6 execution is OWNER's (sole party touching both sides).

## 0. Read guide

- §1 = DIVERGENCE-SEED list. Each seed: discriminating input (+regen) | Apple-observed
  output | clause tested | evidence pointer (allowed file + line). Port-observable only.
- §2 = CORRECT register (Part A wording fixes port must follow, not Part A text).
- §3 = OWNER-PROCEDURE (owner runs; this side never does).
- §4 = wall limits: what Stage 6 CANNOT do from this side + what owner must supply.
- §5 = gaps + unresolved.
- Terse fragments. Counts lead.

## 1. DIVERGENCE-SEED list

### 1a. Encoder seeds — port encoder must emit byte-exact Apple bytes (0xE05 unless noted)

| ID | Input (+regen) | Apple output | Clause | Evidence |
|---|---|---|---|---|
| ENC-001 | empty (0 B) | `ff`, len 1 | S2.7/S2.7.a | blackbox/RESULTS.md L31; container L22 |
| ENC-002 | `41` (1 B) | `00 01 00 00 00 41 ff`, len 7 | S2.7 | blackbox L33; container L23 |
| ENC-003 | `41 42` (2 B) | `00 02 00 00 00 41 42 ff`, len 8 | S2.7 | blackbox L37; container L24 |
| ENC-004 | 1 B `00` | `00 01 00 00 00 00 ff` | S2.7/S2.2 | blackbox L32 |
| ENC-005 | 1 B `ff` | `00 01 00 00 00 ff ff` | S2.7 (tag-confusion edge) | blackbox L34 |
| ENC-006 | 2 B `00 00`, `41 41` | `00 02 00 00 00 <payload> ff` | S2.7/S2.2 | blackbox L35-36 |
| ENC-007 | `41`×3 | `00 03 00 00 00 41 41 41 ff`, len 9 | S2.7 | blackbox L38 |
| ENC-008 | `41`×21 | stored, len 27: `00 15 00 00 00`+41×21+`ff` | S2.2/S2.9 threshold edge | blackbox L43,46 |
| ENC-009 | `41`×22 | comp, len 23: `01 16 00 00 00 0c 00 0c 00 41 07 0c 49 00 01 00 01 00 01 00 00 00 ff` | stored→comp flip (THRESHOLD=22) | blackbox L44,47 |
| ENC-010 | `41`×64 | comp, len 23: `01 40 00 00 00 0c 00 0c 00 41 07 36 49 00 01 00 01 00 01 00 00 00 ff` | S2.3/S3.13 shape | blackbox L48 |
| ENC-011 | `41`×65536 | comp, len 27: `01 00 00 01 00 10 00 10 00 41 07 ff f6 ff 00 00 09 00 01 00 05 00 01 00 00 00 ff` | S3.13 shape @64K (u32 extra 65526) | blackbox L49 |
| ENC-012 | `41`×16777216 | comp, len 27: `01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff` | S3.13 worked vector (u32 extra 16777206) | fallback/FALLBACK.md L9 (MEASURED exact) |
| ENC-013 | `41`×100 | comp, len 23: `01 64 00 00 00 0c 00 0c 00 41 07 5a 49 00 01 00 01 00 01 00 00 00 ff` | S3.9/S3.10 single-token (tok 07, len 90) | replay/REPLAY.md L20-21 |
| ENC-014 | `AB`×500 | comp 29 B; lit `41 42`, tok `7f`, len `ff c5 03 00 00`, dist `01`; regen: replay harness | S3.9 widen (new1 len31esc), S3.11 dist | replay L22-23 |
| ENC-015 | period3 ×1000B | lit `XYZ`, tok `bf`, len esc→997 @d3, dist `02`; regen: replay harness | S3.9 lit2/new1, S3.11 | replay L24 |
| ENC-016 | zeros 4K @E00 | 27 B: `01 00 10 00 00 10 00 10 00 00 c0 ff fc 0f 00 00 09 00 01 00 05 00 00 10 00 00 ff` (f3=4096 lits, REPEAT) | S5.7.c L0 literals-only | levels/LEVELS.md L183 |
| ENC-017 | zeros 4K @E01/E05/E09 | 27 B same len, diff bytes (1 lit + match); regen: levels harness (full hex not on record) | L0 vs L1+ grammar split | levels L183-184 (partial) |
| ENC-018 | 8-cycle pattern 4K @E01=E05=E09 | 36 B: `01 00 10 00 00 19 00 19 00 41 42 43 44 45 46 47 48 ff 04 ff d7 0f 00 00 07 08 02 01 00 06 00 08 00 01 00 ff` | cross-level byte-identity case | blackbox L69 (`41..48` = 8 bytes) |
| ENC-019 | `41`×4096 @E00 vs @E05 | both len 27, bytes differ (E00 `…41 c0 ff fc 0f…` vs E05 `…41 07 ff f6 0f…`); regen: blackbox harness (partial on record) | L0/L5 structural split | blackbox L70 (partial) |
| ENC-020 | text_4k (levels corpus) | sizes E00 2403 / E01 1021 / E05=E09 833, E05≠E09 bytes; regen: levels/enc_all | S5.7.b/c ratio + byte-diff | levels L44,161 |
| ENC-021 | period64-capped26 64K | E01 67 B const (all sizes 1K–256K) vs E05/E09 722 B; E00 linear ~0.59 | S5.8 lazy fragmentation (E05 "worse" is Apple-correct) | levels L85,248-260 |
| ENC-022 | binary_1m; repblk8ktext | E09=E05+4 (84200 vs 84196); E09=E05+15; stable 3/3 | S5.7.d hash-size caution (L9 regression is Apple-correct) | levels L60-62,88,91 |
| ENC-023 | 2-symbol random 16K | E00 2099 < E01 2964, E05 2910, E09 2912 (E00 wins ~800 B) | S5.7.c (higher-level overhead hurts) | levels L190 |
| ENC-024 | alphabet sweep 64K, A=2..256 | 8×4 size table, order inverted E00<E01<E09≤E05 for A≤64, tie @128/256; regen: levels/alphabet_sweep | S5.7 level ordering (non-universal) | levels L191-204 |
| ENC-025 | entropy anchors (seed 20260916) | A2/64K→12056 (ratio 1.47174); A256→N+6 exact (16K/64K/256K); text_repeat→295 B; salad→14325 B | S3-frame Huffman-family coarse gate | entropycurves/CURVES.md L24-38,73-98 |
| ENC-026 | budget splits seed12345 | a4-500K ds: 16721/39167/76735/76919/…; a8: 9446/22041/48451/51202/…; a128: 16385/32768/62448…; regen: budget/gen.py+sweep.py | S5.4.a/b budgets 16384/32768/62448, S1 weight 5 | budget/BUDGET.md L20-66,74-108 |
| ENC-027 | OVER blocks (C6 edge) | ds847/fo846 (over+4) + ds855/fo853, ds847/fo844, ds847/fo843; exact header/footer/region bytes on record | S5.3-step3 CORRECTED trigger = C6 (fo<ds), not tot<raw | fallback L21-33,211 |
| ENC-028 | tie blocks (whole-fallback edge) | single ds1500/fo1490 kept (enclen 1501); multi blk1 ds23615/fo23600 kept (sum==inlen) | S5.3-step4 CORRECTED: collapse iff sum_blocks> inlen (excl ff), ties kept | fallback L86-93,212-216 |
| ENC-029 | seed0 50K dst-fit sweep | cap46921→46921 CCC; 46920→0; 46919/46918→46917 CCR; 46916→0; determ ×3 | S5.3 dst-fit + ff-no-reserve quirk | fallback L48-68 |
| ENC-030 | terminator blocks | 16× last-token `c0` (lit3/new0/rep0/len0, match2 truncated); non-term lasts: `07`/`c7`/`cf`/`ff` long exact | S5.3.a terminator (len2 rep0, truncated) | fallback L122-150 |
| ENC-031 | h_tiny60 | dsyms `0c 0a 09 14`→sb[1,1,1,2]; lanes `02 03 03 05`→suf[0,1,1,1]→dist[13,19,18,37]; 60/60 exact; regen: lanes corpus | S3.11 dist decode + S3.2 RAW-dist suffix rule | lanes/LANES.md L126-131 |
| ENC-032 | length ladder runs | N263 `fd`; N264 `fe`; N265 `ff ff 00 00 00`; N266 `ff 00 01 00 00`; N310 `ff 2c 01 00 00`; N65536 `ff f6 ff 00 00`; 1M `ff 36 42 0f 00` | S3.10 decode_len + 255→u32 + 5B redundancy @255 | grammar/GRAMMAR.md L99-112 |
| ENC-033 | new/lit escapes | N35 `00` (31+0); N36 `01`; N60 `19`; per4 `00`; per5 `01`; per10 `06`; per4 order lit-first `00 a3` | S3.10 esc 31/3 + cursor order | grammar L108-112,60 |
| ENC-034 | token directs (20+) | `07`,`74`,`7e`,`7f`,`bf`,`ff`,`c0`,`c6`,`c7`,`a4`,`28`,`13`,`0f`,`17`,`4f`, forged-`1f`-rep3-legal; widening 3b→5b | S3.9 bit layout + len_limit 31/7 | grammar L29-47 |
| ENC-035 | A100+Btail sweep | tail1–9→lits+terminator; tail10→real match9 (`07 47`, ml9); AB5 rep8 (ml8<9 taken); L1 new4 ml6 taken | S3.9.c CORRECTED: min9 = E05-fresh only, not L1, not rep | grammar L81-85 |
| ENC-036 | minmatch D1024 seedA | L1–13 gain 0 (ea 4781 flat); L14 gain 2; L15+ +1/B; confirmatory 14/15/16; D2048 outlier ≈100; large-D thresholds 512/16–32K | S3.9.c threshold context-dependence | container L100-114 |
| ENC-037 | window sweep | L4096 gains 4059→2666/1798 @16M (WINDOW_OK=16777216 both seeds); L256 zeroes ≥4M; CROSS_BLOCK 3/3 | S4.2.a/c cross-block + output-buffer window | container L122-133 |
| ENC-038 | determinism | 10× 64K random-pattern → 65542 identical; 10× A64K → 27 identical; NULL-vs-explicit scratch equal (4102=4102) | S5.1.a determinism | blackbox L54-56 |
| ENC-039 | E00 text_1m splits | ds 16385/32768/62448×16/255; sA 15×18 + 11×1; all f=`10 1 5 ds 0` | S5.7.c L0 budget-cut shape | levels L120,133 |
| ENC-040 | random corpora | all sels → 1 stored + ff, n+6, byte-identical 5/5 sizes | S2.2.b/S5.3-step4 whole fallback | levels L66-74 |
| ENC-041 | repblk gain table | E00 gain 0–1.9% linear vs E01/E05 const 1064 B (98%) @4K–256K | S5.7.c L0 = no match finding | levels L171-179 |
| ENC-042 | append-gain L sweep | L=9: g00 0 vs g01 7 / g05 10 / g09 7; L≤8 all ~0–4; full table L1–2048 | S3.9.c L=9 step present L1+ absent L0 | levels L210-228 |
| ENC-043 | footer census 184 blocks | f0∈{0,9,10,74,144,520,1168,1170} only; hi-nibble 0 always; E00 f1=1,f4=0,f3=ds 85/85 | S2.5 footer/counts + S5.7 level values | levels L124-140 |
| ENC-044 | mode census 120 blocks | 14 combos; (2,2,2,2)×54; all-RAW×13; modes∈{0,1,2} only; HUFFMAN→non-empty 115/115 | S3.2 modes + S3.2.c (one direction) | lanes L122-125 |
| ENC-045 | lane-index census 115 | ib∈{1,4,5,6,7,8,9,10,11,12,13}; ib=bitlen(maxlane) 115/115; idx formula exact 115/115 incl ib=1→4 branch | S3.3 layout/formula/enc-choice | lanes L21-49 |
| ENC-046 | header census 331 | Kraft==1 exact 331/331 (meta + table); meta_max≤5 (degen-2×1b 44/331); table_max≤9; group-of-8, 0 failures | S3.7.c/S3.8 (accept side) | lanes L96-118 |
| ENC-047 | CRC sandwich persist | blk2 REPEAT `c7`/`cf` rep-long dist0 after 32768 B RAW; regen: fallback harness | S3.12.b recents persist across RAW | fallback L154-160 |
| ENC-048 | mixed walks | mixed200k 3-block [C66324][R32768][C100908]; mixed2M 19-block; sA≥9/sA≤sB/sB<ds 184/184 | S2.1.a mixed + S2.4 C4–C6 (encoder output validity) | container L30-43; vectors/mixed200k_3blk (exact bytes on disk) |

### 1b. Decoder seeds — port decoder must return Apple-identical (ret + bytes) on Apple bytes + mutants

Mutants = Apple bytes patched in place (framing repaired where noted, every mutant
re-walked). Regen: resbits*.c / mut.py / xcodec.c / sweep.c in named dirs.

| ID | Input (+regen) | Apple output | Clause | Evidence |
|---|---|---|---|---|
| DEC-001 | tags 0x02–0xFE forged into single-block stream; 5 second-block tags; single bytes 00/01/02/7F/FE | 253/253 → 0; 5/5 → 0; singletons → 0 (`ff`-alone = success-with-0, same return) | S2.1.b badtag | container L57-59 |
| DEC-002 | truncations: 4 streams × 9–10 cuts (0,1,2,5,9,len/4,len/2,len−10,len−2,len−1), cap=true | 39/39 → 0; full controls decode | S4.5 trunc | container L50-51 |
| DEC-003 | footer-boundary cuts: FO-EXACT (f2+10, no terminator); TR0/TR1/TR5; FO-BIG; full C-TR-F0..F10 sweep 11 cuts × 5 inputs | 5/5 + 15/15 + 5/5 + 55/55 → 0 | S2.4 C7 strict (footer + ≥1 byte must follow) | resbits L132-139 |
| DEC-004 | undersized dst: 4 streams × 7 caps | cap<true → ret=cap, prefix exact, no signal (21/21); cap0→0; cap≥true→true | S4.5 undersize + S4.8.a | container L53-55; replay L104-108 (30 probes) |
| DEC-005 | trailing 1/1/4/10 B after FF (1 B, 100K, empty streams); early-FF cuts | 12/12 trailing ignored, full decode; early-FF → exact prefix (66324 / 99092) | S2.8 walk (zero-trailing = encoder property, not decoder check) | container L61-64 |
| DEC-006 | foreign→LZMESH: ZLIB/LZFSE/LZ4/LZMA payloads (10 single + 6 multi shapes) | 46/46 → 0 (first-byte tag in 02–FE explains) | S4.5 foreign-reject (LZMESH-decodes-foreign direction) | xcodec L71-83; container L66-67 (4/4) |
| DEC-007 | footer flags ^=0x1000/0x2000/0x4000/0x8000, \|=0xF000, ^=0xF000; 15 streams (RAW/REPEAT/Huffman, empty+nonempty bitstream) | 80/80 ACCEPT-EXACT (byte-identical output) | S2.5.b CORRECTED: flags[15:12] ignored, never read | resbits L34-52 |
| DEC-008 | each mode field ← 3,4,5,6,7 (other bits preserved); 15 streams | 180/180 → 0 (incl minimal 1-bit `0002→0003`) | S2.5.b reserved modes rejected | resbits L54-72; replay L116 |
| DEC-009 | decoded_size ← 0 (comp first-block; raw too) | 16/16 → 0 all caps | S2.4 C2 | resbits L81-84; container L84 |
| DEC-010 | comp ds \|=0x80000000 / ←0x80000001 / ←0x80000000; control ds←0x7FFFFFFF | bit31: 35/35 → 0 at exact+big+1M caps; 0x7FFFFFFF exact-dst ACCEPTS (clamped) | S1.6 MAX_SIZE / OF-02 bit31 guard (comp side; raw side confounded, weak) | resbits L149-166 |
| DEC-011 | comp-single ds ← true+1/+1000/0x7FFFFFFF | exact-dst: 15/15 ACCEPT-EXACT (clamped); big-dst: all → 0 (1 anomaly: textmix P1-big → 30001, extra byte, OPEN) | S4.3 C17 clamp-vs-reject interaction | resbits L86-104 |
| DEC-012 | forged-ds regimes (sweep −1000..+1000): few-token single (tc 1–7); ALPHA tc1699 single; multi uniform nb7–9; MIXED all-RAW | wide-minus→forged+prefix / plus→0; narrow-plus [+1,+2] extras `0f`/`0f 08` determ ×3; multi narrow-minus [−2,−1]; MIXED narrow-plus extras `84`/`f2 84`; x2/0/MAX/MAXSIZE/BIT31 → 0 (65/65) | S4.5 FORGED-SIZE REFUTED-universal → 4 regimes | xcodec L94-147,179-187 |
| DEC-013 | tiny forged ds: F-zeros (f2=16) ds 0..18,100,1K,5K,9999; c05/c04 thresholds | ≤16 → 0; ≥17 → ret=ds prefix-exact (boundary exactly f2<ds); c05 THRESH=69; c04 THRESH=17 | S2.4 C6 f2<ds strict (decoder side) | resbits L106-116; container L89-92 |
| DEC-014 | F1 ← 0/1/8/10 (F-alpha16 true 9); F1 ← 15/9/8/17 (I2 true 16= F2); F2 ±1,±2 | F1=9 ACCEPT (no-op); 8/10/0/1/7 → 0; F1=F2 ACCEPT, F2+1 → 0; F2 shifts → 0 | S2.4 C4 (F1≥9) + C5 (F1≤F2) + footer-pos strict | resbits L118-130 |
| DEC-015 | token_count ← 0 (15 streams); ← ±1 (incl 1→2) | 15/15 → 0; ±1 → 0; no-op control ACCEPTS | S2.6 C8 + count exactness | resbits L141-147 |
| DEC-016 | first-byte: run100 b9=42; abab b9=43; period3 b9=41; litc=0 ×3 variants; splice rawB+comp ×6; no-refire-adjusted ×2 | `B`×100 / `CB`×500 / `AYZ…` exact; litc=0 → 0; splices → 0; adjusted → 100 `B`×100 / 1000 `B`×1000 exact | S4.1.a/b/c (pre-emit, litc≥1 @offset0 only, fires once) | replay L28-45 |
| DEC-017 | abab dist←d1/d3/d8 (@written 2); run0-variant d2/d1 (@written 1) | d3/d8/d2 → 0; d1 → 1000 `AB`+`B`×998 / 999 `A`×999 exact | S4.3 C13 (d>written half; d==0 unrepresentable, untestable) | replay L50-54 |
| DEC-018 | C14: distc→0 / new_dist-on-distc0; C15: litc 2→1; C16: lenc escape-truncate ×2 | 5/5 → 0 (controls accept) | S4.3 C14/C15/C16 | replay L56-66 |
| DEC-019 | C18/19/20: leftover lit/len/dist (REPEAT+RAW) ×6; C21: tokc 1→2 / decoded=1 ×2; carveout cap=50 | 6/6 → 0; C21 → 0 (mechanism ambiguous: C21 vs next-token-overflow); cap=50 → 50 exact | S4.3 C18–C21 + truncation carve-out | replay L70-81 |
| DEC-020 | run100 ds ← 99/50/48/…/15 (12 vals) / 101/200; abab 999/1001; text 8999; lorem1m +1 | over-write CLAMPED: ret=ds prefix-exact 12/12; under-write → 0; true+1 → 0 (3/3, contradicts S4.5 text) | S4.3 C17 REFINED (clamp down, reject under) | replay L83-90 |
| DEC-021 | run100 len 100→101 (b11=5b,w321=101) ± seed flip; abab/per3 dist mutants | 101 `A`/`B` exact (seed tracked); d2×998 / d3×997 exact | S4.4.a forward overlapping copy (memcpy-style refuted) | replay L94-102 |
| DEC-022 | caps sweep run100/abab/text/lorem1m (30 probes incl cap 1,2) | ret=min(cap,true), prefix exact, no signal, no min-match on clamps | S4.4.b clamps | replay L104-108 |
| DEC-023 | dist→REPEAT @distc0; lit→REPEAT @litc0; lit→HUFFMAN @litc1/0 (empty bitstream) | 4/4 → 0 (controls accept) | NEW: empty⇒RAW enforced (S3.2.b is a check); S3.2.c HUFFMAN⇒non-empty | replay L112-116 |
| DEC-024 | second-block litc=0 (RAW, splice) | ret=100 exact (`B`×100) | "every comp block litc≥1" FALSE; only global-offset-0 needs it | replay L119-120 |
| DEC-025 | bitflips c03 (46) / c05 (79): structural vs payload | structural (f0/f1/mid/footer) → 0 both caps; SILENT payload off9–50 first_diff=off−9; SAME-masked unmask 8/8→0 @big-cap | S4.6 no-checksum (SILENT) + structural reject | container L73-81 |
| DEC-026 | Apple-byte corpora: lanes 83 files; container vectors/ 8 streams; levels 100 streams | port decode must equal original inputs byte-exact (83/83, 16/16, 100/100 on Apple) | end-to-end decode conformance gate | lanes L9-10; container L167-171; levels L38 |
| DEC-027 | 4 streams × 4 live decoders (2 corpora sets) | 16/16 + 160/160 roundtrip; 12/12 dead-selector → 0; 0/60 rejected-sel decode | S5.7.b single decoder, selector-set validation | blackbox L66-68; levels L143-158 |
| DEC-028 | LZMESH→ZLIB: single-comp-small (4 shapes); multi comp-first (5); raw-first F1; levels TEXT | ret=en−5 out=LZMESH[5..] verbatim / ret=ds0 / staged 92794 / 0 on ds0-low16=0 + single-raw | S4.7.a (Apple-ZLIB stored-deflate rule; port-relevant ONLY if port ships dispatcher/sniffer) | xcodec L21-69,149-161 |
| DEC-029 | empty `ff` → ret 0 / 0 bytes (success) | port must return 0 bytes, not error | S2.7.a empty edge | replay L16; container L59 |

SEED COUNT: ENC 48 + DEC 29 = 77 discriminating seeds.

Excluded (measured but NOT port-observable, R3.43): dispatch addrs/mask mechanics
(EVIDENCE §7.4, VERDICT3 DISPATCH — acceptance set covered by DEC-027);
copy-loop PCs (9 sites — grammar covered by ENC-034/DEC-016..019);
cursor-forward legs (family support, not port I/O);
scratch extents/post-shapes/Kraft-1 array (VERDICT3, LENGTHS — R3.28 corroboration only);
static table bytes rep_distance×3/maxDistance (VERDICT1/STAGE1-TABLES/stage5diff/a64everify —
Apple-internal constants; port behavior covered by ENC/DEC seeds);
bucket/Kraft/LUT/FSE/rANS/range/stretch static non-fires (entropy/VERDICT2 — family exclusion);
symbol counts/sizes/sections (v0.1 CR-001..011, TARGETS, CENSUS, BUILDS — provenance, not I/O);
mechanism corrections (+3152 exact-hit, T3 head/tail, T4 non-scalar — internal).
APPLE-DOC Q8 prose (DOCFACTS L96, lzfse/COMPRESSION_LZMESH.md L39-51) supports spec
frame (LZ77+Huffman+lazy, blocks, footer, reserved bits, buffer-only, 64KB) — no byte seed.

## 2. CORRECT register — port follows Apple, not Part A text, on these

| ID | Part A claim | Apple-measured correction | Seed(s) |
|---|---|---|---|
| C-A | S5.3-step3 "COMP not strictly smaller than raw" | trigger = C6 (fo<ds); 4 OVER blocks kept (over +1..+4) | ENC-027 |
| C-B | S5.3-step4 "total output exceeds input" | collapse iff sum_blocks (excl ff) > inlen, strict; ties kept (single + multi) | ENC-028 |
| C-C | S5.3-step3 dst-fit (no detail) | per-block-alone check, ff NOT reserved; cap==pos+COMP exact → 0 (non-monotonic 46920 fails / 46919 succeeds) | ENC-029 |
| C-D | S3.10.b "writes min(value,255) + full u32 when value≥255" | wording corrected; bytes: 255→5B `ff ff 00 00 00`, 254→1B, 256→5B | ENC-032 |
| C-E | S3.9.c "never fresh <9" | holds @E05-fresh only; E01 emits new4/ml6; rep8 (ml8) taken @E05 | ENC-035 |
| C-F | S4.5 FORGED-SIZE "wrong→0 except true+1→true+1" | REFUTED universal → 4 regimes (wide-minus / narrow-plus+extras / multi narrow-minus / MIXED narrow-plus) | DEC-012, DEC-020 |
| C-G | S4.3 C17 "bytes_written==decoded" | REFINED: clamp down (ret=ds, prefix), reject under | DEC-020 |
| C-H | S4.7.a "1991 B garbage"; "LZFSE false-accepts ZLIB" | 1991 = one instance of en−5/ds0 rule (observed 22/44/111/284/ds0s/92794); LZFSE-on-ZLIB 0/6 NOT reproduced | DEC-028 |
| C-I | S3.3.f "load MUST have 4 bytes available" (in-region reading) | CORRECTED: availability = remaining source (lane6 load overruns region on all large blocks) | ENC-045 |
| C-J | S2.9c "~53K steady after 9.5K/22K" | REFINED: a8-only; a4 ~76840, a2 ~89K, a16 ~38.5K, a32 ~50K, a128 exact budgets; warm-up ×2,×2,×1 universal | ENC-026 |
| C-K | S2.5.b "ref ignores flags[15:12]" (ref-impl note) | CONFIRMED on Apple: 80/80 ACCEPT-EXACT → decoder MUST ignore | DEC-007 |
| C-L | S4.7.b dispatch warning | CONFIRMED + strengthen: ZLIB stored-deflate rule predicts every ret | DEC-028 |
| C-M | S3.2.b "empty substream given RAW" (convention reading) | CORRECTED: enforced — REPEAT/HUFFMAN @count0 → 0 | DEC-023 |
| C-N | S5.4a/b budgets + spend (hypothesis) | CONFIRMED: 16384/32768/62448, S1 weight 5 (MAE 2–8 vs 300–36000), +0..+7 terminator | ENC-026 |
| C-O | S2.9a/S2.9b (hypothesis) | CONFIRMED @E05: smooth slopes, prefix byte-identity 17–43K common; L9 hash-size untested | ENC-026, budget §3–4 |
| C-P | "no transmitted table / adaptive coder" (old black-box verdict) | SUPERSEDED by structure: per-substream transmitted group-bitmap tables, 331/331 Kraft-valid | ENC-046 |
| C-Q | GRAMMAR.md S3.10.b tail + S3.11/S3.12 sections | FILE TRUNCATED mid-word ("Redundanc" + baked-in truncation marker, 127 lines); ~9.4 KB findings lost; distance/recents seeds fall back to lanes-B2 / fallback-§3 / replay-§2 | §5 gaps |

## 3. OWNER-PROCEDURE (owner runs; clean-room side never runs this)

Preconditions: Apple-silicon macOS 27 host (same build as seeds: 26A428; else
record build + re-run Apple side first). Owner has: this file, cleanroom finding
dirs (harnesses + vectors), port tree, Apple oracle (system libcompression).

P0. Record versions. `sw_vers`; `xcodebuild -version`; port commit/version string;
`shasum -a 256` of every seed artifact used. One log file per run, append-only.

P1. Rebuild Apple-side harnesses from source (never reuse binaries across builds).
Per-dir build lines (all exist in cleanroom tmp/<dir>/):
- blackbox: `xcrun clang -g -O0 -o mesh_probe mesh_probe.c -lcompression` (+mesh_ext, mesh_dump).
- container: `xcrun clang -g -O2 -o cre cre.c -lcompression` (+foreign, xdec); vectors/ holds 8 exact Apple streams (no regen needed for DEC-026 subset).
- levels: `xcrun clang -O2 -o <t> <t>.c -lcompression` for gen_corpora/probe_selectors/enc_all/walk/xdecode/period_sweep/matchgain2/alphabet_sweep/append_gain2.
- lanes: `enc_probe.c` + parse.py/huff_decode.py/raw_decode.py; 83 .bin/.lz pairs on disk.
- grammar: mesh_enc/mesh_dec/mesh_dump (partial: file truncated; §1 single-token vectors intact, S3.11+ lost).
- resbits: resbits/resbits2/resbits3/c6check + task-*.log (349+290+53+11 VERDICT lines = expected values).
- replay: mesh_replay.c + walk.py/mut.py.
- fallback: probe.c/tokdump.c.
- budget: walk/foot/scratch + gen.py/sweep.py/budget_fit.py/fit_search.py/prefix.py/nofixed.py.
- xcodec: xcodec/xmulti/survey/firstblock/sweep/zanalyze/f1analyze/extra/finalx/zl + *.txt expected logs.
- entropycurves: enc.c + curves.py (seed 20260916).
Re-verify Apple outputs match §1 on the owner's host BEFORE touching the port.
Any Apple-side mismatch = seed/harness bug or OS-build drift: STOP, record, resolve
before proceeding (Apple is the arbiter; a drifting oracle voids the seed).

P2. Build the port per its own docs. Record exact build command + version.
This procedure never names port paths (unknown on this side); owner substitutes.

P3. Run the matrix. For each ENC seed: feed the stated input bytes to the port
encoder at the stated selector → capture output bytes. For each DEC seed: feed the
stated Apple bytes / mutant bytes (+ stated dst cap) to the port decoder at the
stated selector → capture (ret, output bytes). Determinism: run each seed 3×.

P4. Compare (method, in order):
1. `cmp` port bytes vs Apple bytes (ENC) / expected mutant bytes (DEC): byte-exact PASS/FAIL.
2. `shasum -a 256` both sides; record hashes (port-behavior output only — hashes and bytes may cross back to clean room; port source/identifiers never may).
3. ret equality (DEC): exact integer match incl 0-vs-cap edge (cap=0, cap=true, cap>true).
4. Prefix check on truncation/clamp seeds: `dout == orig[:len(dout)]` + first-diff offset.
5. Locus: on mismatch, `cmp -l` first-diff offset + walk.py block parse (which block/field).

P5. Record per seed: `SEED <id> <PASS|DIVERGE> apple=<sha/ret> port=<sha/ret>
locus=<block.field@off or ret> notes=<one line>`. PASS = bytes + ret identical 3/3.
DIVERGE = anything else (incl flaky 2/3: record as DIVERGE-flaky, never PASS).

P6. Adjudicate each DIVERGE against Apple (Apple is arbiter, 03 §9 Stage 6):
1. Re-probe Apple on the EXACT diverging input (same bytes, same selector, same cap) ×3.
2. If Apple reproduces §1 value → port bug. Record: discriminating input, Apple output, port output, suspected clause (§1/§2), minimal reduction (bisect input/mutant to smallest diverger).
3. If Apple reproduces the PORT's value → seed/spec error. Record + file spec-query (amend spec, bump version; never hand port info to clean room).
4. If Apple is nondeterministic or build differs → void seed, record build, re-derive.
Exit artifact per 03: divergence list with one discriminating differential test case
per item + verdict naming which side is wrong as judged against Apple.

P7. Close-out. All 77 PASS → Stage 6 gate green for this seed set (within §4 limits).
Any DIVERGE → list stands as Stage 6 output; port fixes on its side, clean room
never sees the fix, re-run from P0 with new port version recorded.

## 4. Wall limits — what Stage 6 CANNOT do from this side

W1. This side MUST NOT read, build, run, or be told about port source, port
binaries, port errors/diffs, or port-track transcripts (R3.1/R3.43). Comparison is
against port OBSERVABLE BEHAVIOR only, and only the owner may observe it.
W2. This side CANNOT run §3 (execution requires touching the port). It can only
stage seeds + procedure + record port-behavior outputs the owner reports back
(ret values, output bytes/hashes — never source, identifiers, or diffs).
W3. Seeds bind ONLY what Apple was observed to do on macOS 27.0 26A428 host.
Second-build validation (R3.41) is OPEN for nearly all behavior seeds (static
tables hold on sim+device+26.5 per VERDICT5B/stage5diff/CROSSCHECK; behavior
cross-build NOT run). A DIVERGE on a single-build seed blames the port only
after the owner re-probes Apple on the diverging input (P6) — build drift is
a live alternative hypothesis.
W4. 26.5 Pal evidence is structure-only (R3.6); zero behavior seeds derive from it.
W5. This side CANNOT supply: bytes for inputs never encoded here (owner probes
Apple); GRAMMAR.md lost tail (C-Q); Kraft-reject / mode-rollback / lazy-const /
hash-bits / S5.4c-caps / S5.4d-reject / S4.8-termination probes (never run on Apple
— §5). If Stage 6 needs them, the owner (or a new clean-room probe task) must
measure Apple first; the port's behavior on those inputs is NOT evidence of
Apple's.
W6. Owner MUST supply back behavior-only records (§3 P5–P6 format): seed id,
PASS/DIVERGE, Apple sha/ret, port sha/ret, locus, notes. No port source, no
symbol/identifier names, no diffs, no "port does X internally". A report
containing port internals contaminates this track: STOP + report if received.
W7. v0.2+ findings (FINDINGS.md below L140, concurrent writer) were unread here.
Owner re-extracts seeds from v0.2+ before calling Stage 6 complete; seed count
77 is a floor, not a ceiling.

## 5. Gaps + unresolved (this side)

G1. GRAMMAR.md truncated (C-Q): S3.11 distance-formula + S3.12 recents-update
black-box detail lost. Mitigation: lanes B2/Q2 (suffix lane rule + 12/12 exact),
fallback §3b (persist), replay C13/C14 (checks). Full S3.11.a encoder-inverse +
S3.12.a MTF vectors need re-derivation task.
G2. Decoder rejection of malformed tables untested on Apple: Kraft≠1024,
maxlen>10, meta_max 6–7, group_bitmap=0, ib∈{0,2,3,14–23,24+} (lanes U1/U3).
Port MUST NOT be failed on these without an owner Apple-probe first.
G3. Mode-selection boundaries untested: count 10-vs-11, huffbits≥8cnt rollback,
1-distinct edge (lanes Q2 min-counts only; S5.5). Encoder byte-identity near
boundaries is unseeded.
G4. Lazy/hash internals unseeded: S5.8 constants (7/39/+5/4×/+4/+8), S5.7.d
hash_bits steps, S5.4c 0x4000 caps, S5.4d 0xF40 reject, S5.6.b pad-zero beyond
consumed bits, suffix-tail '1' mechanism (lanes B3/U4/U5). Covered only via
whole-output byte-compare (ENC-020..026, ENC-041/042).
G5. Forged-size regime determinant unknown (xcodec open-1): tc alone fails;
plus-extra byte source unknown (open-2); multi-minus tail divergence unexplained
(open-3). Seeds pin behavior, not mechanism — port must match outputs regardless.
G6. Anomalies on record, unexplained: resbits U3 textmix P1-big +1 byte;
U4 alpha64-P1 ACCEPT vs alpha4/16-P1 REJECT; levels period64 mechanism;
E09 +4/+15 regressions; budget S1 outliers (−10..−29, 3 blocks) + a8 drift +1500;
container D2048 outlier + tiny-forged thresholds 69/17 mechanism. Seeds stand
(deterministic, re-measured); mechanisms OPEN.
G7. Single-Apple-build binding (§4 W3): strongest second-build risk = encoder
byte-identity + forged-regime windows. Owner should spot-probe Apple on a second
build (sim/device per R3.11/R3.41) for ENC-009..013, DEC-012, DEC-020 before
final verdict.
G8. S4.8 termination loop + S4.8.b exact-buf trunc-look, S5.9 non-ident ports,
S4.7.b dispatcher guidance: no Apple probe on record. Not seeds.
G9. ZLIB/LZFSE/LZ4/LZMA-side behaviors (DEC-028, scratch sizes in xcodec §0):
Apple-other-codec facts, port-relevant only for dispatcher designs. Do not fail
an LZMESH-only port on them.
G10. v0.1 itself: zero [APPLE-DOC] clauses, zero Part A contradictions in settled
scope, 7 OPEN rows (OPEN-001..007 → Q-004..Q-010). Stage 6 seeds inherit v0.1's
scope: strong on container/errors/grammar-lanes/budget/levels, thin on
entropy-family internals (static only + scratch corroboration).

EVIDENCE: SEEDS=77 (ENC-001..048 + DEC-001..029). PROCEDURE=this file §3.
ARTIFACT=/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/stage6prep/STAGE6-READINESS.md.
WALL: intact, no port contact, no forbidden reads. UNRESOLVED=G1..G10 above.

