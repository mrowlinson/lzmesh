# ENC0 — encoder zero-return probing (live host codec, own harness)

- STYLE: numbers first, terse fragments. Tags: MEASURED / APPLE-DOC / INFERRED+chain.
- SRC: enc0_probe.c, enc0_phase2.c, enc0_phase3.c, enc0_phase4.c + enc0_raw.txt, enc0_phase2_raw.txt, enc0_phase3_raw.txt, enc0_phase4_raw.txt (this dir).
- ALG: 0xE05 primary, 0xE00 contrast. Host: macOS 27, libcompression buffer API, scratch NULL.
- APPLE-DOC (task-provided Apple prose): encode returns 0 if input can't fit in dst or on error.

## 1. Exact 0-threshold — MEASURED

- Threshold = needed, 1-byte granularity, all corpora, both levels. cap>=needed → ret=needed. cap=needed-1 → ret=0. Never partial positive.
- AMPLE needed (srclen → needed, nblocks, ratio):
  - E05 text300k: 300000 → 73569, 5 blocks [6570,13157,25070,25158,3613]+END, 0.2452
  - E05 alpha32-200k: 200000 → 130208, 6 blocks [8724,16939,32433,32418,32409,7284]+END, 0.6510
  - E05 ABCD-60k: 60000 → 32, 1 block [31]+END, 0.0005
  - E05 alpha4-1k: 1000 → 423, 1 block [422]+END, 0.4230
  - E05 A22: 22 → 23, 1 block [22]+END, 1.0455
  - E00 text300k: 300000 → 193554, 7 blocks [10169,21205,40292,40324,40445,40405,713]+END, 0.6452
  - E00 alpha32-200k: 200000 → 125266, 5 blocks [10293,20533,39085,39085,16269]+END, 0.6263
  - E00 ABCD-60k: 60000 → 15153, 3 blocks [4147,8244,2761]+END, 0.2525
  - E00 alpha4-1k: 1000 → 296, 1 block [295]+END, 0.2960
  - E00 A22: 22 → 23, 1 block [22]+END, 1.0455
  - E05 rand256-20k (incompressible): 20000 → 20006, 1 raw block [20005]+END, 1.0003
  - E05 rand256-100: 100 → 106, 1 raw block [105]+END, 1.0600
  - E00 rand256-20k: 20000 → 20006, 1 raw [20005]+END
  - E05 empty: 0 → 1 (`ff`), 0 blocks +END
  - E05 onebyte 'Z': 1 → 7 (`00 01 00 00 00 5a ff`), 1 raw [6]+END
- LADDER needed-10..needed+2 (all above): needed-10,-5,-3,-2 → 0; needed-1 → 0; needed,+1,+2 → needed. No exception (10 multi/single cases ×2 levels + raw/empty/onebyte).
- cap>needed: ret=needed (not cap), bytes [needed..cap) untouched, beyond-ample untouched. MEASURED: text300k E05 cap73570 ret73569 extent73569 beyond0; all caps beyond0=0 always (no overrun past cap, no writes past ret).

## 2. Partial writes on 0 — MEASURED (dst touched? yes, structured)

- cap=0 → extent0 untouched, ret0. cap=1,2,5,6,7,8 → extent0 untouched, ret0 (all corpora). First write at cap>=9.
- cap=needed-1 → extent=needed-1, firstdiff=-1 (exact ample prefix, all blocks complete, missing only END `ff`). MEASURED:
  - text300k E05 cap73568 ext73568 firstdiff-1 tags 01/01 ×5
  - alpha32 E05 cap130207 ext130207 firstdiff-1
  - rand20k E05 cap20005 ext20005 firstdiff-1 (raw block, no END)
  - onebyte cap6 ext6 dst=`00 01 00 00 00 5a` (raw block, no END)
- cap=needed-2 (and needed-3) → extent=needed-11 (multi-block) or block_start+footer_offset, firstdiff=last-block-start, failing tag 00 vs ample 01. Earlier blocks intact 01/01. MEASURED:
  - text300k E05 cap73567 ext73558 firstdiff69955 dst00/ample01; cap73566 same ext73558
  - alpha32 E05 cap130206 ext130197 firstdiff122923 tag00/01
  - text300k E00 cap193552 ext193543 firstdiff192840 tag00/01
  - Single-block E05 ABCD-60k cap30 ext21?/phase1; phase2 equivalent: tag00/01 at 0, rest prefix until footer gap.
- Failing compressed block = up-to-footer written, 10B footer missing, tag stays 00. extent = block_start + footer_offset = cap-9 (when cap=block_end-1). MEASURED phase4:
  - E05 blk0 ds26068 bo1471 fo6560 blen6570: cap6569 ext6560 tag00; cap6570 ext6570 tag01 (commit)
  - E00 blk0 ds16385 bo15 fo10159 blen10169: cap10168 ext10159 tag00; cap10169 ext10169 tag01
- Atomicity hierarchy (each all-or-nothing except noted) — MEASURED phase4:
  - 7B header prefix (tag+u32+bitstream_offset): cap8→0B, cap9→7B. Footer_offset 2B (bytes7-8) NOT in prefix; written after bitstream (gap a5a5 until fo known). E00 cap10 dst=`00 01 40 00 00 0f 00 a5 a5 c0` (bytes7-8 gap, payload byte9 written).
  - byte-region substreams atomic each: E05 literals RAW 1462B: cap1470→7B (none), cap1471→1471B (all). E00 tokens REPEAT 1B + lengths RAW 5B: cap14→10B (tokens only), cap15→15B (all).
  - bitstream atomic: E05 cap6559→1471B (none of 5089B bitstream), cap6560→6560B (all). E00 cap10158→15B, cap10159→10159B.
  - footer 10B atomic: E05 cap6569→6560B, cap6570→6570B. E00 cap10168→10159B, cap10169→10169B.
  - tag flip 00→01 = block commit, after footer. Failing block tag00, complete 01.
  - END `ff` 1B atomic last: cap=needed-1 → all blocks 01, END missing, ret0.
- beyond-cap untouched always: beyond0=0 in every probe (100+ points). No overrun.
- Small-cap stall: E05 cap9..20 → ext7 (first substream 1462B doesn't fit, nothing beyond prefix). E00 cap10..14 → ext10, cap15..20 → ext15 (per above). Level difference = byte-region sizes only, same logic.

## 3. Per-block vs whole-stream — MEASURED + INFERRED

- Failing unit = per-block (first non-fitting block, at sub-component granularity above). Success criterion = whole-stream (all blocks + END). Evidence:
  - cap=cum_k (exact first-k-blocks): ret0, ext=cum_k, firstdiff-1 (k blocks 01/01, rest untouched). E.g. text300k E05 cap6570 ext6570 firstdiff-1; cap19727 ext19727; cap44797; cap69955. Same all multi-block both levels.
  - cap=cum_k+1: ret0, ext=cum_k (extra byte untouched a5), firstdiff=cum_k (next tag gap). E.g. cap6571 ext6570. No partial next-header when remaining<9.
  - cap=cum_k-1: ret0, ext=cum_k-10 (failing block up-to-footer), firstdiff=cum_{k-1} (failing tag00/01), earlier 01/01. E.g. cap6569 firstdiff0 tag00; cap19726 firstdiff6570; cap44796 firstdiff19727.
- S5.3-step-3 dst-fit clause ("compressed not strictly smaller OR does not fit remaining dst → restore recents + emit raw instead"):
  - Per-block fit-check CONFIRMED as 0-trigger: failing block (compressed or raw attempt) that doesn't fit remaining → ret0, partial up-to-footer/previous-blocks left, no further blocks attempted.
  - Raw-fallback-on-dst-fit SUCCESS path NOT OBSERVED, likely unreachable when compressed<raw (raw larger, also doesn't fit). INFERRED chain: compressible multi-block failing dst shows compressed partial (tag00 + offsets + payload), never raw substitution; incompressible single-raw failing dst at cap=need-2 shows compressed attempt header (rand100 cap104 ext9 dst=`00 64 00 00 00 6f 00 6f 00` vs ample raw `00 64 00 00 00 33 ff de a0`), not raw prefix — both compressed (121B) and raw (105B) exceed cap104 → 0. When raw fits (cap105) dst IS raw (block ok, fail only at END) — but raw<compressed there, so first-condition (not smaller) already selects raw; dst-fit redundant. No cap yields success via dst-fit alone.
  - Recent-restore (S3.12.c) unobservable via dst on failure (no success case to compare recents); no verdict.
- Incompressible multi-chunk interaction (S5.3-step-4 whole-input raw):
  - rand20k ample = single raw 20005+END (step-4 overwrite). Failing cap20004 dst = loop state before step-4: blk0 raw complete (tag00 ds16385 len16390 payload_vs_src=1) + blk1 header partial (`00 1f 0e 00 00 2e 0e 2e 0e 00` = tag00 ds3615 bo3630 fo3630 +1B) ext16400. Firstdiff at 1 (16385 vs 20000). Proves loop writes per-block raw into dst, step-4 overwrites with single raw only on success path.
  - INFERRED chain: dst on failure = prefix of loop output (multi-block), dst on success = single raw; step-4 overwrite requires whole-stream fit, else 0 with loop prefix left.

## 4. dst NULL / src NULL — MEASURED

- Size-query idiom (dstNULL,0) → 0, NOT needed. No query support.
  - E05 dstNULL cap0 srclen100 → 0 no-crash; E00 same → 0
  - E05 dstNULL cap0 srclen0 (valid src) → 0; E00 same → 0; dstNULL srcNULL 0 → 0
- dstNULL cap<needed (non-empty) → 0 no-crash (fit-check before deref, avoids crash):
  - E05 dstNULL cap100 srclen100 (need106) → 0; cap105 srclen100 → 0; cap6 srclen1 (need7) → 0
- dstNULL cap>=needed → CRASH SIGSEGV (no NULL guard, derefs on write attempt):
  - E05 dstNULL cap1000 srclen100 → SIG11; cap106 srclen100 → SIG11; cap7 srclen1 → SIG11; cap16 srclen0 → SIG11; cap1 srclen0 → SIG11
  - E00 dstNULL cap1000 srclen100 → SIG11
  - Threshold crash/no-crash = needed (same as 0/success): cap105→0, cap106→crash (rand100, need106); cap6→0, cap7→crash (onebyte, need7); cap0→0, cap1→crash (empty, need1).
- srcNULL len0 (valid dst) → SUCCESS 1, dst0=`ff`, no deref. E05 ret1 dst0ff; E00 ret1 dst0ff. Same as valid-src empty (ret1 dst0ff).
- srcNULL len>0 → CRASH SIG11 (derefs src). E05 srcNULL len100 → SIG11; E00 same → SIG11.
- dstOK cap0 srclen100 → 0 (both levels). Empty cap0 → 0 untouched; cap1 → 1 `ff`.
- INFERRED chain: no explicit NULL checks on either pointer; dst fit-check (`remaining < next-component`) returns 0 before first deref when cap<needed, masking NULL-dst crash for small caps; src has no analogous pre-check for len>0 (always derefs). Crash-vs-0 boundary = needed proves fit-check precedes writes.

## 5. Level contrast 0xE05 vs 0xE00 — MEASURED verdict: identical 0-semantics

- Thresholds identical: needed-1→0, needed→needed, for every corpus (text300k, alpha32, ABCD, alpha4, A22, rand20k). E00 needed differs (ratios: text 0.6452 vs 0.2452; alpha32 0.6263 vs 0.6510; ABCD 0.2525 vs 0.0005) but 1-byte cliff same.
- Failure mechanics identical: exact-prefix at needed-1, tag00/01 split at needed-2, cum/cum±1 trio (ext=cum, ext=cum, ext=cum-10), cap<9 untouched, cap9 7B prefix, substream/bitstream/footer atomicity, END-last, beyond0=0, NULL crash boundary=needed, srcNULL0 success / srcNULL>0 crash.
- Only differences = block splits/sizes (E00 7 blocks vs E05 5 on text300k; E00 byte-region 6B vs E05 1462B on blk0) and consequent extents; logic same.

## Verdicts

1. [MEASURED] 0-threshold = needed exactly, 1-byte cliff, multi-block included (needed-2..needed+1: 0,0,0,needed,needed). No partial positive ever; encode is atomic 0-or-needed (unlike decode partial-prefix-no-signal per S4.5 — contrast noted, not re-measured here).
2. [MEASURED] Partial writes on 0: YES, extensive and structured (prefix blocks complete 01, failing block up-to-footer tag00, END missing; tiny caps <9 untouched; never beyond cap).
3. [MEASURED] Failing unit = per-block (first non-fitting block, sub-component atomicity: 7B prefix → substreams → bitstream → 10B footer → tag01 commit → END). Whole-stream fit required for success.
4. [INFERRED chain: failing dst = compressed partial, never raw substitution when compressed<raw; raw-fits-but-compressed-doesn't requires raw<compressed which already selects raw via size] S5.3-step-3 dst-fit check confirmed as 0-trigger; raw-instead-on-dst-fit success branch unobserved/unreachable as isolated cause.
5. [MEASURED] dstNULL+0 → 0 (no size-query); dstNULL+cap>=needed → SIG11; srcNULL+0 → 1 `ff`; srcNULL+>0 → SIG11. No NULL guards; dst crash masked by pre-write fit-check when cap<needed.
6. [MEASURED] E00 contrast: 0-semantics level-independent.

## Unresolved

- Footer_offset write timing for empty-bitstream blocks (rand100 cap9 wrote 9B incl fo, multi-block cap9 wrote 7B excl fo): hypothesized fo==bo known early vs fo-after-bitstream, needs 1 targeted dump (fo bytes at cap==bo for E05) to close.
- Recent-distance restore on dst-fit fallback (S5.3-step-3 second half): needs success-path recents comparison, not observable via dst bytes on 0; no probe designed.
- Scratch-NULL vs scratch-supplied 0-behavior: all probes scratch NULL; explicit scratch (1388428 E05, 323468 E00 per probe header) not contrasted.
- Selectors 0xE01/0xE09: only E05+E00 probed (brief required 1 contrast); E01/E09 0-cliff assumed same, not measured.
- Oversize inputs (near MAX_SIZE 0x7fffffff): only ≤300k probed; budget-cap block counts and needed formulas at scale not probed.
