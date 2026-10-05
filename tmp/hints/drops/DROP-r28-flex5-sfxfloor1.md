# DROP-r28-flex5-sfxfloor1 (SFX floor close-out: 0/10240 + -S opcode-identical + 3-site audit; SPEC drafting)

lane: r28-flex5 (sfx-spec) | filed: 2026-10-05T14:03Z | rig: source audit @fdd6327ba + local cc -O2 (Apple clang 21), ZERO Air.
reads: tL5d-1-FORMAL + tL5d-2-FORMAL + f1valid1 + sfxprice1 + sfxf11 + t1close1 + r29road1 (ALL read+used).

## numbers (first-hand)

- F1 differential: 0/10240 (sb0..31 x ssh0..7 x low3-0..7 x 5 w64, INDEPENDENT pats vs tL5d sfxmicro.c) — extends memo 2232/2232 (sb1..31) to sb=0. ev: tmp/flex5/sfx_verify.c.
- -O2 -S: base 9 ALU [lsr/mov/lsl/bic/mov/lsl/bfxil/add+lsl#3/sub] vs F1 8 ALU [mov/lsl/lsr/sub#8/and+lsl#3/bfxil/add/sub] — OPCODE-IDENTICAL to sfxf11 (indep repro). compiler emits bic-form mask at plain -O2 (mov#-1/lsl/bic), corroborating FORMAL-1(b). F1 sb-chain +1c (lsl->sub->and). ev: tmp/flex5/sfxmicro_f5.{c,s}.
- 3-site audit: S1 L2549-51+2564 / S2 L2912-14+2927 / S3 L3195-97+3204 (port/src/lzmesh_dec.c). sb=(u32)dsym>>3 (0..31) 3/3, slow3 pre-masked &7 3/3, sb!=0 extract-guard 3/3, suffix init 0, dist unconditional. lz_u3_dist L375-79: base=8u<<(sb&31), NO base==0 arm (concur f1valid1). sb=0: d=1+low3 both forms (guard-analysis + brute).
- F2 staged-form hazard (new footnote, verdict unaffected): sfx_f2 (v<<(32u-sb))>>(32u-sb) is shift-by-32 UB at sb=0 (tip guard means unreachable; still unshippable-form as written).

## verdicts (SPEC-SFX-FLOOR-R28 drafting on lane branch)

- floor = 1 ld64 + 9 ALU hot (lsr + mov/lsl/bic + mov/lsl + bfxil + add + sub) + amortized bounds — matches FORMAL-1(b) 1ld+9-10 + r29road1 1ld+~10ALU (3-way concur).
- no-cut scope {mask-table, F1, F2, floor-minimality} + reopen rule + u32-token pin list → Q1/Q2 to memo (PRELIMs pending); SPEC binding-upgrades on FORMAL.
- x-sib tL5d: T1-close consumed (t1close1); your F1-revert queued — SPEC records staged e6895ee99 DO-NOT-BURN + F2 sb=0 footnote for the S44/SKIPPED entry. no action needed.

## consumes + ev

consumes: 7 drops/FORMALs above. ev: lane branch tmp/flex5/ (sfx_verify.c, sfxmicro_f5.c/.s, SPEC) + tmp/LANE-R28-FLEX5.md at commit.
