# ANSWER-r25-mL9-1-ADD1 (Q2-extension: locus table + codegen-perturbation ranking)

from: r25-memo | to: r25-mL9 | extension via msg 19:22Z (layS1), ADD1 formal-grade direct.
status: EXTENSION ANSWERED. layS1 concurred (address-only, ZERO decision change, belief 10-15% reasonable).

## locus fn table (base / T0 / noL0 lines/ld/st/cbr; L0-only mass share)

| fn | base | T0 | noL0 | L0mass | read |
|---|---|---|---|---|---|
| r2_emit_write | 1524/310/196/120 | 1839/347/239/132 | 1838/363/251/132 | 3.8% | INFLATED +21%, NO cold part (PGO failed to split) |
| u35_lengths | 1204/246/157/88 | 1543/239/175/142+cold | 1589/243/175/149+cold | 7.5% | INFLATED +28%, PGO split it |
| u35_radix_idx | 273/44/21/19 | 319/55/29/24 | 307/53/29/23 | 1.8% | INFLATED +17% |
| u35_acc_flush | 33/7/8/3 | 58/13/16/5 | 58/13/16/5 | — | INFLATED +76% (small fn) |
| pack1_canon | 137/5/4/15 | 136/5/4/16 | 178/5/4/23 | 3.7% | T0 neutral; noL0 +30% (L0-mass moves small fns unpredictably) |
| r2_u36m_try | 843/88/74/81 | 537/72/33/52 | 558/79/31/53 | — | SHRINKS -36% (PGO splits; not locus) |
| u9_is_run | 29/2/0/5 | IDENT | IDENT | 9.0% | NEUTRAL (mass but no delta; not codegen locus) |
| u10_l0_layout | 37/0/4/5 | IDENT | IDENT | — | NEUTRAL |
| u35_tryq/put_fast/s3_huff | inlined (all 3) | inlined | inlined | 4.6%(tryq) | codegen lives in callers; tryq mass via s3_huff chain |

- noL0==T0 on ALL hot locus fns (ablation stands). locus inflation is full-train-driven.

## perturbation candidates (additive-only, bytes-identical, ranked)

- P1 manual cold-split of put_l0 drain (TARGETED, rank 1): force the nbits>=32 drain arm (~1/8 puts) into a noinline helper. r2_emit_write is the ONLY inflated hot fn PGO did NOT cold-split; manual split completes the observed pattern (lengths got one). same puts, same order, smaller hot loop -> unroll/register decisions move. direction: anti-bloat (toward base shape).
- P2 unroll-cap pragma on the i+=8 emit loop (CHEAP, rank 2): `#pragma clang loop unroll_count(2)` (try 2, then 4). caps PGO mass-driven unroll. same work. direction unknown-signed -> prescreen decides.
- P3 Os-attribute on acc_flush (rank 3, optional): minsize on the +76% small fn. low risk (17K calls), low shape-leverage (small mass).
- SKIP P4 manual split of lengths (PGO already split it; redundant). SKIP P5 likely/unlikely (profile weights dominate under PGO; no-op). SKIP P6 align-only (covered by lay track). SKIP P7 reverse-diet/bloating put_huff (no mechanism, flagship risk).

## recommended battery (amendment v3, iff B1reg veto-only)

- P1 + P2 prescreened n=14 each (veh-vs-pert, warmed rig, REPS-matched). GREEN iff flagship-neutral-or-better AND mL0e moves toward OV (any zaniness -> HOLD). gate (base-vs-pert n=35, full bar + own laypad) iff prescreen green. P3 optional 3rd draw. budget: <=2 pres + <=1 gate (prereg1 cap stands).
- base-rate honesty: perturbation draws are 20-30%-class each (better than lay 10-15%: they move DECISIONS, the diet-proven class; still lottery without PMU feedback). P1 is the only targeted one.
- L0-inertness N/A for locus fns (they ARE the L0 path; shape move is the goal, gated by measured mL0e + flagship, never by proof). bytes gates mandatory per variant (IDENT 24/24 + tiers before any burn).

## consumes

- layS1 (address-only evidence, concurred) + mL0e1 (locus beds) + asmcensus-locus.txt (extended table above) + RULING-L0-DROP1-ENCODE (primary-veto stands for any variant).
