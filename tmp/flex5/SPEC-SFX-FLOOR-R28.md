# SPEC-SFX-FLOOR-R28 (SFX suffix-extract + dist-base floor: constructions, verdicts, no-cut)

lane: r28-flex5 (sfx-spec) | base: fdd6327ba (SHIP tip) | filed: 2026-10-05T14:05Z
status: BINDING (flex5-1-FORMAL + flex5-2-FORMAL consumed by land-tail 15:2xZ; sec 6/7 upgraded)
scope: decode-side suffix-extract + dist-base leg ONLY (T1). T2 solve-side (warmed lottery) NOT in scope (tL5d owns).
wall: own code/profiles/research + sibling drops/FORMALs only. no Apple disasm, no teardowns, no patents, no vendor bytes.

## 1. base construction (2 mask gens; tip, port/src/lzmesh_dec.c)

- extract (fast path, per site): `w64 = ld64(lane_p+sbyte); s = (u32)(w64>>ssh) & ((1u<<sb)-1)` (1 mask gen).
- dist (`lz_u3_dist` L375-79): `base = 8u<<(sb&31); d = base + (low3&7) + 8*suffix - 7` (1 mask gen).
- sites (3, audited first-hand): S1 L2549-51+2564 (window-first, local bitpos) / S2 L2912-14+2927 (+lane-NULL check) / S3 L3195-97+3204 (bounds-first, C14 leg). all: sb=(u32)dsym>>3 (0..31), slow3=(u32)dsym&7 pre-masked, `if (sb!=0)` extract-guard, suffix init 0, dist unconditional.
- envelope: sb=0 → extract skipped, suffix=0, d = 8+low3-7 = 1+low3 (well-defined, no UB: `1u<<0` legal, reached never). sb>=29 wrap-arm: base=8u<<(sb&31) is u32-defined (NO explicit base==0 arm in tip — concur f1valid1; tL5d's "arm" never existed). `8<<sb` SIGNED for sb>=29 = UB — port MUST keep u32 tokens (sec 7).

## 2. F1 mask+dist fold (1 mask gen; CLOSED valid-but-prizeless)

- canonical (u32-t, staged form, tL5d sfxmicro.c via git-show): `t = 8u<<(sb&31); v = w64>>ssh; x = (u32)((v<<3) & (u64)(t-8u)); d = t + (low3&7) + x - 7`.
- validity: memo brute 2232/2232 (sb1..31 x 9y x 8low3, f1valid1) + smoke 8/8 roundtrip (batch1) + tL5d 0/10240 differential (sb0..31, sfxf11) + FLEX5 0/10240 first-hand (sb0..31, independent pats, sfx_verify.c). wrap self-corrects mod 2^32 (sb>=29: t=0, t-8=0xFFF..F8 == 8*((1u<<sb)-1)); sb=0 exact (t-8=0, guard-analysis + brute).
- compiled price (tip-PGO, 3 sites, memo profdata 128495b7): comp_block DELTA +7 lines / -2 ld / +2 st / 0 cbr / 0 bl / +2 mov = static WASH (flag+cmov eats -1 lsl/site) + serial +1 depth (lsl3 in mask chain). local -O2 micro MISLED (-1 static/token); PGO-inlined context differs. staged e6895ee99 DO-NOT-BURN (tL5d revert queued; F1 bytes/gate/laypad MOOT).
- verdict: CLOSED (T1-F1 no vehicle). prize read pre-gate was 1-2% class, BELOW >=5 flagship bar alone — moot post-wash.

## 3. F2 double-shift extract (CLOSED valid-but-slower)

- canonical (staged form): `v = (u32)(w64>>ssh); suffix = (v<<(32u-sb))>>(32u-sb)` + stock dist.
- validity: memo 279/279 spec-exact-cast (tL5d-1-FORMAL(a)). CORRECTION owned by tL5d: their 248/10240 F2-mismatch was THEIR cast-inside miscode, not the spec (memo caught same-class miscode pre-burn; verdict unaffected).
- compiled price (memo profdata 5ff23742): DELTA -10 lines / -17 ld / 0 / 0 / +2 mov. -17 ld = CHURN (no mechanism: ALU-only change; PGO reshuffle). after-load depth 3 (lsr->lsl->lsr) vs 2 (lsr->and) → neutral-to-slower, likely measurable-slower.
- staged-form hazard (flex5 footnote): `(v<<(32u-sb))` is shift-by-32 UB at sb=0 (unreachable via tip sb!=0 guards, but unshippable-form as written; any revival must re-derive, not resurrect).
- verdict: CLOSED (T1-F2 no vehicle).

## 4. mask-table (CLOSED do-not-burn)

- per-site table = adrp+add+ldr(uxtw#2)+and (4 static; adrp/add hoistable → 2 hot + L1 latency) vs chain lsl+sub+and (3 hot ALU, 1c each, no memory). compiled (memo T0 d1pgo-vs-sfx): 5503/ld786/st582/cbr619/bl29/mov415 → 5514/ld788/…/mov414 (DELTA +11/+2/0/0/0/-1). replaces 2-3 single-cycle ALU with load-dependent serial chain (sb→load→and; L1 3-4c + D-pressure + size). bytes-identical by construction (32/32) but pointless. verdict: DO NOT BURN (sfxprice1). ubfx/bfxil 13=13 both (const-field only; variable-sb mask does NOT fuse — no 1-insn form exists).

## 5. floor theorem (bic-form; 3-way concur)

- per-site tip budget (FORMAL-1(b), binding pending Q1): ld64 (ldr) + lsr + mask (mov#-1 + lsl + bic = 3 ALU) + dist (lsl#3 + mov#8 + lsl + orr + add + sub = 6 ALU) ≈ 1 ld + 9-10 single-cycle ALU + amortized bounds-checks. L1-hit load, fully flattened (decleg1 shape-exhausted STANDS at ship tip).
- flex5 -O2 corroboration (sfxmicro_f5.s, Apple clang 21): base 9 ALU [lsr/mov/lsl/bic/mov/lsl/bfxil/add+lsl#3/sub], opcode-IDENTICAL to sfxf11's independent read. compiler emits bic-form at plain -O2 (beats source lsl+sub+and). F1 8 ALU [mov/lsl/lsr/sub#8/and+lsl#3/bfxil/add/sub], sb-chain +1c.
- ALU-minimum argument: any variable-width mask needs shift+mask-op (≥2-3 ALU); dist needs base+combine; extract needs ld+lsr. floor = ALU-minimum + 1 memory op. F1/F2/sfxprice1-table all AT-or-ABOVE floor. r29road1 concurring figure: 1ld+~10ALU.
- verdict: NO cut above floor. T1 = "SFX op-cut spec above priced floor?" ANSWERED: none exists (t1close1). T1 CLOSED no-vehicle.

## 6. no-cut scope + reopen rule (BINDING per flex5-1-FORMAL (a/b/c))

- scope (BINDING): T1-CLOSED covers {mask-table (sfxprice1 +11/+2, L1-serialized, DO-NOT-BURN), F1-fold (VALID 2232/2232 + 8/8 smoke, PRIZELESS +7 wash + serial +1), F2-dshift (VALID 279/279, SLOWER depth 3v2, -17ld churn), floor-minimality (decleg1 FULLY FLATTENED, headroom EXHAUSTED)} JOINTLY — no remaining op-cut on this leg; algorithmic-op hunt has no specimen.
- reopen (BINDING): future SFX work needs (i) NEW specimen class (algorithmic-op, not ALU-rewrite of mask/dist/extract), (ii) price-before-burn (tip-PGO -S delta first — local -O2 micro misled once), (iii) bytes-gate local-oracle THEN slot timing.
- floor figure (BINDING SKIPPED-entry): 1 ld64 + 9 hot ALU + amortized bounds (~= 1ld + 9-10 ALU); 9 hot = lsr + mask(mov/lsl/bic) + dist(mov/lsl + bfxil + add + sub); 3-way concur tL5d-1-FORMAL(b) + sfxfloor1 + r29road1.

## 7. u32 load-bearing tokens + PORT-CODE NOTE (BINDING per flex5-2-FORMAL (a/b/c))

- pinned tokens (COMPLETE, no additions): {`8u` base literal, u32 t, sb&31 in base-shift, low3&7 (call-site pre-mask + dist re-mask), (u32) of (y<<3)&(t-8)}. SPEC states 0..31 EXACT (sb=0 CLOSED 3 ways: sfxf11 0/10240 + flex5 0/10240 indep + guard-analysis 3/3).
- PORT-CODE NOTE (do-not-sign-change list): BOTH homes — this spec + lz_u3_dist code comment (different audiences, both cheap).
- F2 shift-by-32 footnote ACKNOWLEDGED (unreachable via guard; unshippable-form as written; verdict unaffected).
- standing hazards: signed `8<<sb` sb>=29 = UB; F2 shift-by-32 at sb=0 = UB; low3 MUST arrive pre-masked (slow3=dsym&7 at extraction 3/3 ✓).

## 8. SKIPPED-entry draft (for land/S44; land edits + files)

- S45 SFX op-cut: T1-CLOSED no-vehicle (floor 1ld+9-10 ALU/site bic-form; F1 VALID-but-PRIZELESS 2232/2232 + staged e6895ee99 DO-NOT-BURN; F2 VALID-but-SLOWER 279/279; mask-table DO-NOT-BURN). Reopen: (i) new algorithmic-op specimen class + (ii) price-before-burn (tip-PGO -S first) + (iii) bytes-gate local-oracle THEN slot timing. Src: tL5d-1-FORMAL + sfxfloor1. (Ledger format per flex5-1-FORMAL(a).)

## 9. reads ledger (used/ignored + reason)

- USED: tL5d-1-FORMAL (F1/F2/floor verdicts, sec 2/3/5) + tL5d-2-FORMAL (T2 boundary, scope) + f1valid1 (2232 proof, sec 2) + batch1 (compiled deltas + profdata md5s, sec 2/3) + sfxf11 (F1 spec + -1/token + stack-leg read, sec 2/5) + t1close1 (T1-CLOSED + revert queue, sec 2/5) + sfxprice1 (mask-table, sec 4) + r29road1 (floor concur + R28 close-out item 2, sec 5) + leanprice1 (T2 context, scope exclusion) + flex3-p1locus1 (warmth-read pointer, no conflict: data-dep 5K vs trips) + REPORT-r28-matrix + matrix-1/2 drops (wave context, veto noted, SFX unaffected).
- IGNORED: mL9-t4watch1 (encode-side mL5e; SFX decode-only — no mechanism overlap) + HINT-h1n1-solo-1/2 (encode splits; cited as non-overlap) + stackmath1 (encode stack; out of scope).
- ev: tmp/flex5/{sfx_verify.c, sfxmicro_f5.c, sfxmicro_f5.s} + SPEC (this file) + tmp/LANE-R28-FLEX5.md, all on lanes/r28-r28-flex5.
- USED (land-tail): ANSWER-r28-flex5-1-FORMAL (sec 6 BINDING) + ANSWER-r28-flex5-2-FORMAL (sec 7 BINDING).
