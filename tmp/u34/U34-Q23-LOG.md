# U34-Q23-LOG (probe hunter, DEF-2 discriminator round 23)

Wall: read Q22-apply + SPECFINAL-v3 + MAILBOX tail only; oq black-box
(docstring + trial runs, source never read); zero port/evidence/main-LZMESH
contact; writes q23/ + this file only; no commits.

## 0. Verdict up front

- DEF-2 row (a) L00-path: SELECTABLE. 8/8 tc1 listed lanes emit B-TAB
  exact (U-u128-f0..f7 lane1 (7,6) P=32); all other lanes clean-zero.
- DEF-2 row (b) distc=0 -> emit: REFUTED as universal. 11/12 non-L00
  multi-token listed lanes do NOT emit B-TAB (4 exact-0 + 7 small).
- Comparison pads==B-TAB vs pads==0 REACHED on non-L00 dc=0 (Q22: never
  reached): 1 B-exact (f37) / 4 zero / 7 small-neither.
- Refutation shapes: 67 new unlisted multi-token dc=0 cells (shapes 8-74).
- u35-gate separation: discriminator class is L1-only here; e05/e09 never
  dc=0 (456/456 COMP rows); L5~L9 (8/10 both-COMP pairs footer-identical).

## 1. Probe design (B-TAB vs u35-gate separation)

| Series | Texture | Levels | n |
|---|---|---|---|
| S | sk1 20:1 (7x200+37x10, u=44), seeds f0-199 | e01/e05/e09 | 600 |
| M | skews 18-23.5:1 (7xN+37x10), f17/42/7 | x3 | 54 |
| S2 | sk1, seeds f200-499 | e01 | 300 |
| U | uniform u=64/128/256, n=1770, f0-24 | e01 | 75 |
| U4k | uniform u=256, n=4000, f0-9 | e01 | 10 |
| G (u35-leg) | u256n1770 / u256n500 / sk1n500, f0-9 | e05/e09 | 60 |

Total 1099 oracle encodes, 1099/1099 rt-ok (decode bytes == input).

## 2. Sweep census (footers only)

- e01 single-HUF lit-only dc=0: S 18x2100 + 10x2000; S2 31x2100 + 20x2000;
  M 1x2000 (nhi=180,f42); U 50x2100 (46 tc1 + 4 tc2: u64-f6/f8/f13,
  u128-f8). Target pool 130.
- Q22-regime calibration: m=2200 dc=0 tc 11-25 litc~1720-1750 @e01
  (192: S 81 + S2 103 + M 4 incl sk21/22.5/23.5) — reproduces Q22
  f17/f42/sk24 class. Q22 was e01.
- e05/e09: ZERO dc=0 anywhere (456/456 COMP rows dc>=39; m=2222 448/456,
  rest 2220/2200/2202). Same input L1->dc0 vs L5/L9->dc39+. L5~L9:
  8/10 both-COMP G pairs footer-identical; 2 near-miss (sk1n500-f6 dc
  56/55 tc 59/58; f7 outlen 364/363 same dc).
- u=256 uniform @e01 -> RAW tag00 outlen n+6 (diagnosed x2; all 35 U/U4k
  u=256 cells parse_err=RAW). G small-n parse_errs (40) undiagnosed
  individually, presumed RAW; pins in sweep23b.json.

## 3. Decode: 98 cells TRUE-parsed (parse1.py, single-table method)

Index invert -> 8 lane payloads -> lane0 33b meta + 32b bitmap -> meta
Kraft-32 -> used=8*popcount lengths round-robin -> scatter ascending ->
main Kraft-1024 -> litc symbols round-robin (continuous index; used%8==0
so phase continuity is unobservable). Per lane: C, lastL (meta then main
overwrite), k=8L-C, m=C mod 8, P (pad field), listed=(lastL,k) in B-TAB.
V1->V3 fix pre-filing: wire yields canonical bits MSB-first; accumulate
code=(code<<1)|bit (shortest-first on bit-reversed values misfires by
suffix-relation; caught by lane-overrun assert, fixed, zero filed impact).
- 98/98: Kraft 1024 exact, k in 0..7 all 784 lanes, syms==litc, submult.
- Replay 98/98 byte-exact (replay23.py): all sel=0 rep0, all dist=1,
  terminator +2 clamp universal (total==ds+2, clamped at last token),
  tok 0xC0 (+1 variant byte on m=2000 cells), len-consumption == lc.
- Bulletproof 20/20 listed lanes (verify23b.py): last-code bits sliced
  from raw lane bytes match canonical code; P sliced bit-exact.
- Codebooks: all S/S2/M share lensdist {3:6,4:1,7:11,8:26} (maxlen 8);
  U-u64 flat {6:64}; U-u128 flat {7:128}.

## 4. Listed hits: 20 lanes / 19 cells

Multi-token non-L00 dc=0 (the discriminator class), 11 cells / 12 lanes:

| Cell | m | tc | lane | lastL | k | P | B-TAB | Class |
|---|---|---|---|---|---|---|---|---|
| S-sk1f37 | 2000 | 6 | 0 | 7 | 7 | 96 | 96 | B-EXACT |
| S2-sk1f249 | 2100 | 8 | 5 | 7 | 6 | 0 | 32 | ZERO |
| S2-sk1f275 | 2100 | 7 | 4 | 7 | 7 | 0 | 96 | ZERO |
| S2-sk1f437 | 2100 | 17 | 6 | 7 | 6 | 0 | 32 | ZERO |
| S2-sk1f480 | 2000 | 10 | 3 | 7 | 6 | 0 | 32 | ZERO |
| S-sk1f111 | 2100 | 12 | 3 | 7 | 6 | 3 | 32 | small |
| S-sk1f182 | 2000 | 6 | 3 | 7 | 6 | 1 | 32 | small |
| S2-sk1f261 | 2100 | 4 | 0 | 7 | 7 | 1 | 96 | small |
| S2-sk1f291 | 2100 | 15 | 0 | 7 | 6 | 1 | 32 | small |
| S2-sk1f313 | 2100 | 5 | 0 | 7 | 7 | 65 | 96 | small |
| S2-sk1f487 | 2100 | 19 | 0 | 7 | 7 | 1 | 96 | small |
| S2-sk1f487 | 2100 | 19 | 5 | 7 | 6 | 16 | 32 | small |

tc1 L00 dc=0, 8 cells / 8 lanes: U-u128-f0..f7 lane1 (7,6) P=32=B-TAB
EXACT 8/8; other 7 lanes per cell all P=0 (nzpad=1 each).

Same-(lastL,k) -> different-P on non-L00: (7,6)->{0,1,3,16},
(7,7)->{0,1,65,96}. The gate is NOT a pure function of
(lastL,k)+block-dc on non-L00. No lastL 9/10 observed anywhere
(maxlen 8 S/S2; flat-7 u128; u256->RAW).

## 5. DEF-2 row adjudication (hunter-grade; DEFS owned by apply lane)

- Row (a) L00-path -> B-TAB: SELECTED. tc1 listed lanes 8/8 B-exact with
  clean-zero elsewhere; non-L00 decline leg consistent (4 exact-0 +
  Q22 24/24 unlisted + residue theory below).
- Row (b) distc=0 -> emit: REFUTED as universal (11/12 non-emit).
- Owed theory (G3 F1): (i) f37 lone B-emit: 1/128-class residue fluke
  vs gate refinement — needs P==B recurrence-rate data (more (7,k)
  samples); lane-0-always-B REFUTED 4-1 (f261/f291/f313/f487l0 small).
  (ii) 7 smalls {1x5,3,16,65}: stale speculative bytes (S5.5.b) vs
  writer-set third behavior. Residue-in-pads UNOBSERVED per pack6f-h6
  (n=1 rollback sample, mailbox #70) — smalls here are NOT rollback
  residue (lit-HUF won); candidate source is speculative tok-HUF
  bytes predating lit layout, or writer-set values.

## 6. Refutation shapes 8-74 (67 cells) + 12 clean pins

- 67 multi-token unlisted dc=0 (26 S + 41 S2): zero (lastL,k) in B-TAB
  domain; pads mixed 0/small (nzpad 2-8/cell); all replay-OK.
- 12 tc1/tc2 all-zero-pad pins: U-u64 f0-8 (maxlen 6, gate unreachable),
  U-u128-f8 (tc2), S2 f311/f452 (tc1 sk1).
- PAD1 side-finding: pack6e prediction (dc=0 -> padbit0=0) HOLDS tc<=2
  (20/20 PAD1-clean: 12 all-zero + 8 with exactly the listed B-TAB pad
  whose bit0=0) but FAILS tc>=4 multi-token (padbit0=1 widespread, incl
  Q22-attested shape). PAD1 exactness is tc/L00-scoped, not dc-scoped.

## 7. Gaps / next-hunt input

1. f37 recurrence rate: S seeds 500+, other 20:1-family shuffles.
2. Small-pad origin: needs tok-speculation visibility (packer-side).
3. lastL 9/10: mid alphabets (u=96/160-200, skewed u=100+) or larger n
   @e01; u128-flat-7 -> u256-RAW gap unbridged.
4. G parse_errs (40) presumed small-n RAW, undiagnosed individually.
5. U seeds 9-24 (32 cells) filed as footer-pins only (pattern saturated).
6. M-series 1/54: off-20:1 skew disfavored for single-HUF dc0.

## 8. Files

q23/: sweep23.py sweep23b.py parse1.py decode23.py replay23.py
verify23.py verify23b.py sweep23.json sweep23b.json res_q23.json
(98 cells: in_hex/out_hex/lane_hex/lithex/footer/lanes).
Primary exact x3: S-sk1f37 (B-emit) / S2-sk1f249 (clean decline) /
U-u128-f0 (L00 B-emit) — spans all three outcome classes; full 98 filed.
