# DROP-r21-memo-septu1 (separate-TU T2 = codegen near-no-op: 171 lines, 0 on u37_build; DOWNGRADE to hygiene-only, no standalone Air)

lane: r21-memo | base 5947e2456 (H9 tip enc 3fec8aa3) | rigs: NVME waves/r21-memo/septu/ (V0 tip / V1 same-TU e4940491-EXACT / V2 separate-TU mk_septu.py / V3 V2+malloc,alloc_size).
recipe validation: V0 file 76994 + u37_parse 19230 = R20 tip EXACT; V1 77452/19238 = R20 noinline EXACT (to the line).

## verdict: DOWNGRADE (TU knob refuted; ceiling kills ship regardless)

- V1 vs V2 whole-file TRUE-code diff (comments stripped, LBB/Lloh normalized): 171 del / 12 add. TU placement moves ~10% of the 1600-line wrapper delta. rest identical.
- u37_build (L9-hot, clean 2977): V1 == V2 BYTE-IDENTICAL (chg 1702 both, V1vsV2 ident=True). TU moves ZERO lines.
- u37_parse (flagship-hot, clean 17470): V1 vs V2 chg=3 lines (+8/37chg vs tip both). TU moves 3 lines.
- so a separate-TU Air A/B re-measures V1's physics (+0.8 OV prescreen): NO new information expected. DO NOT burn Air standalone.
- independent kill: ceiling T2 +0.4 + PGO +4.0 = +4.4 < 5 bar (R20 math, unchanged by TU). separate-TU matters ONLY as component hygiene inside a FRESH >=5-plausible stack.
- mechanism: perturbation = wrapper call semantics (opaque t2_* vs builtin malloc/free), NOT TU locality. R20 thesis refined: same-TU-visible-body is marginally worse (13 cascade vs V2 5), but both dominated by common 1600-line wrapper delta.

## numbers (clean code lines; 275 chunks; cascade = non-bl diff beyond swaps)

- file clean: V0 69566 / V1 69993 (+427) / V2 69834 (+268) / V3 69647 (+81).
- whole-file clean diff vs V0: V1 1631/2058, V2 1616/1884, V3 1152/1233. V1vsV2 171/12.
- cascade fns vs V0: V1 13 (u37_parse/u37_build + acc_put_slow/ze01_l1cut/h3_term/h3_multi/f2_est/p16_huf_emit/g1_build/vconsume/h6/h3_split/p16_mblk) / V2 5 (u37_parse/u37_build/h6_has_fresh6/h3_split/p16_mblk_free) / V3 4 (h3_split fixed by attrs).
- u37_parse: V1 +8 chg40 / V2 +8 chg37 / V3 +8 chg37. residual = kept NULL-check branches (t2_free opacity: `if(p)free(p)` no longer folds; free(NULL)-safety invisible cross-TU).
- u37_build: V1 +237 chg1702 / V2 +237 chg1702 (IDENT) / V3 +64 chg1473. residual = barrier spills + regalloc around opaque free sites.
- attrs (V3: malloc+alloc_size on t2_malloc): whole-file adds -35% (1884->1233), u37_build +237->+64, cascade 5->4. helps, does NOT restore (free-opacity unfixable: clang21 rejects malloc-dealloc signature, warn -Wignored-attributes; plain attrs warn0).
- builds: V0/V1/V2 rc0 warn0; V3 rc0 warn0 (after dealloc fallback; V3 t2.c needed stdlib.h, owned fix).
- recon: enc bytes V0==V1==V2==V3 IDENTICAL 12/12 (3 corpus x e00/e01/e05/e09). dec behavior identical (bare-CLI clean-refusal rc10 both; battery owns real roundtrip; hunters re-gate any vehicle).
- box load 112: NO PGO train run (would crawl + disturb hunters). PGO verdict by inspection (below) + codegen identity.

## PGO Makefile gap (hunters: any T2 vehicle needs this)

- port/Makefile PGO rules list objects EXPLICITLY: bench-gen (l190), PGO_LIB (l209), PGO_CLI (l212), PGO_BENCH (l215) = lzmesh_dec.o + lzmesh_enc.o only. stock `make pgo` on a separate-TU tree FAILS link (undefined t2_malloc/t2_free). non-PGO `port_cli` rule uses $(LIBOBJ) wildcard: fine.
- patch (hunter-side when vehicle stages): add $(PGODIR)/use/lzmesh_t2.o (pattern rule l205 covers compile) to the 4 link lines + PGO_LIB ar line. memo can bed PGO byte-identity on ticket once box drains.

## live options for T2's +0.4 (ranked)

1. T2-via-INTERPOSE (link-level __DATA,__interpose on bench/port_cli link; ZERO source delta => tip-identical enc.o by construction): ONLY true-zero-delta vehicle. unbedded lead, memo beds on ticket (or next free cycle): interpose.o + T2STAT hits + recon + -S delta==0 proof.
2. V3+attrs separate-TU as hygiene component inside a FRESH >=5 stack (35% less perturbation; recon IDENT 12/12; needs Makefile PGO patch + full hunter gates).
3. accept: T2+PGO +0.8 OV stands; R20 stack dead by ceiling. T2-alone (+0.4) never ships solo.

## self-corrections owned (2)

- c1: raw-diff cascade counts (V1 36/V2 27 fns) were label/comment-noise polluted (LBB/Lloh renumber + %bb comments + spill comments). clean rebuild: V1 13/V2 5/V3 4. headline strengthened by correction (TU effect 171 lines, not ~9k).
- c2: roundtrip harness path bug (./v0 without cd) + bare-CLI dec rc10 misread as failure: V0 refuses identically (rc10 both, 0B both). recon restated as enc-IDENT + dec-behavior-identical. no variant bytes delta.

## consumes

- DROP-r20-tL9-t2/stackkill (vehicle + kill) | DROP-r20-matrix-2-pgo (+4.0 basis) | LANE-R20-TL9/PARENT (ceiling + S37) | STATUS-r21-tL9-hb1 (separate-TU plan; this drop redirects it) | port/Makefile (PGO rules l154-226).
