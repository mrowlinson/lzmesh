# COMP-VERIFY-R4.md — COMP-byte verification round4 (2026-09-17 07:12 EDT)

Harness: `round4/harness.py` (179 cells + EXP sweep) -> `results.jsonl`, `exp.jsonl`, `SUMMARY.txt`; `m12proof.py` -> `m12proof.json` (4-leg proof).
Binaries: port_cli sha256 95aeac3f… (74920 B, built 06:52:41, M18-final) +
oracle_probe 5bd4fef5… (R3-identical black-box stdio, DECODE_SIZE for dec).
No source read (DECISIONS.md + stat metadata only). No commits.

Corpus: R3's 165 cells byte-verbatim (delta-exact) + 14 new: M12/u16 set
(L0 65535/65536/32768/100000 e00 + general 62881 x e01/e05/e09) + U15
SHAPE-P-LONG set (AABA64/100/300 + AAAB100 + AABABA100 x e05 + AABA100 x
e01/e09). EXP sweep separate: 3 shapes x (port- + oracle-sourced COMP) x
caps 511/512/513/1536/full/slack + giant-ds mutant x caps 512/1536.

## 1. Merge confirm (M18 closed)

Waited out live merge: M18 IN-PROGRESS @06:47:59, enc 65964→73436 @06:50:33
(u16+u15), CLI rebuild @06:52:41, u15 landing caught mid-window (enc
06:49:38) + re-merged, M18 close entry 06:56:02, stability re-verified
07:00:00 (4 min zero moves). M18 = enc-u16 M12 multi-block (L0 n>62880
2-block COMP, fires only there) + enc-u15 SHAPE-P-LONG (AABA-class long
periodic COMP where u12==0) + dec untouched (u6k EXP/REV current).
`make all` nothing-to-do; `make unit` re-run exit 0 (318/0 M18 baseline
holds; L0cap XFAILs confirm 53B emission + fail-closed decode).

## 2. COMP rate (port enc): 117 -> 130 (118 on R3-subset)

179 cells: COMP=130 RAW=45 END=4 fail=0. Oracle: COMP=135 RAW=40 END=4.
Per-selector port COMP: e00=20 e01=30 e05=50 e09=30 (self-pass 18/30/50/30).
R3-subset flips +1: g4neg-e05 (AABA400) RAW->COMP 32B (E-B2 partial close
via u15). New COMP +12: 7/7 U15 + L0-32768 + 3x general-62881 + L0-65535
(all shapes oracle also COMP). L0-65536/100000 stay port-RAW by design
(U10-CNT cap, legal output, both cross-decode legs PASS).

## 3. Self-roundtrip port dec(port enc): 116/117 -> 128/130

173/179 PASS overall; COMP 128/130 + RAW 45/45. Both COMP misses are M12
L0 multi-block (run62881-e00 53B + run65535-e00 53B: port self-rejects
exit-10 AND oracle rejects exit-10 — fail-closed both sides, zero bytes,
no corruption). R3-subset COMP 117/118 (was 116/117). General 62881 3/3
PASS byte-identical 27B. Determinism: re-encode byte-identical (0 nondet).
Zero crashes/timeouts. 4 n=0 cells exit-10 symmetric with oracle (same
empty-framing artifact as R1/R2/R3).

## 4. Oracle cross-check

- enc byte-ident 159/165 -> 162/179 (R3-subset 159, unchanged; +3 new =
  general-62881 27B all levels). All 13 non-ident n>0 explained: seq/text
  (E-B2 open), 8x U15 (1-2B style deltas, port accepted by oracle),
  run62880/32768 (block-split style: port single 27B vs oracle multi
  53/79B), run62881/65535 (M12 fail-closed both sides), 65536/100000
  (port-RAW-by-design vs oracle-COMP, both legs still PASS).
- oracle dec(port enc): 160/165 -> 173/179 (misses = 4x n=0 + 2 M12).
  Apple accepts ALL port U15 bytes (28v29/32v33/28v26/30v28) + all SHAPE-P
  + all single-block runs.
- port dec(oracle enc): 161/165 -> 175/179 (misses = 4x n=0 ONLY).
  Port decodes every oracle byte incl all 135 oracle-COMP — multiblock
  79B/53B, Huffman, periodic, U15 shapes, 100000/79B.
- N35 pin HOLDS: p2-n35 e01/e05/e09 tok@11..12 = 7f00, 25B byte-identical
  (untouched by u15/u16). MTF V1/V2 merge-forges untouched by this corpus
  (M16 re-verified byte-exact); rep-bearing oracle shapes all decode PASS.

## 5. Expansion capped (M17 P0 + R4 sweep)

Legit-input sweep: 32/32 cap cells port==oracle byte-identical with correct
prefix (run62880 27B/79B x 6 caps, p2-n1000 29B x 5 caps, run5000 27B x 5
caps, both port- and oracle-sourced COMP; caps 511/512/513/1536/full/slack).
Short cap returns exactly cap bytes; full cap returns ds never cap; no
over-emit anywhere (max emitted = min(cap, ds)). M17 P0 (consistent
ds+len giant mutant → 1536B both identical) stands unre-run (merge-proven,
not re-forged here to avoid 1.5GB allocs).
Edge (1, lane-owned, fail-closed): ds-ONLY inconsistent mutant (ds
0x200->0x5B000200, len small) at cap512: port rc=10 0B vs oracle 512B
prefix (DIVERGE, port stricter); at cap1536 both rc=10 0B (agree). No
corruption, no overrun — port emits less, never more. Reads as
cap-stop-vs-end-check order (S4.3/S4.5, R-015/R-016 OPEN), not an EXP-cap
break: the EXP guards (emit ≤ cap) hold on all 34 EXP rows.

## 6. Residual gaps (lane-owned, all fail-closed or legal-RAW)

- Enc M12: L0 (62880,65535] multi-block emits oracle-refuted 53B (both
  sides exit-10). Needs emit-side rework (split schedule / later-block
  header); decoder proven innocent (leg3 eats oracle 79B exact).
- Enc E-B2 remainder: seq/text still port-RAW vs oracle-COMP (needs
  Huffman lane/bit packer + scheduler; unchanged since R1).
- Enc U15-G4LONG 1B style delta (28v29/32v33 + 28v26/30v28 on AAAB/AABABA):
  legal non-parity per S5.9.a, oracle-accepts, byte-identity open (G8).
- Dec: ZERO refuses on n>0 except the 2 M12 self-legs (port's own bytes).
  Giant-ds ds-only cap512 strictness (S5) + u6j T/R proof + ZA fuzz-rerun
  closure count + REV-16 count still open (M18).

## Round3 -> Round4 delta

| metric | R3 (165) | R4 (R3-subset 165) | R4 full (179) |
| port COMP emitted | 117 | 118 (+1 g4neg) | 130 (+12 new) |
| COMP self-roundtrip | 116/117 | 117/118 | 128/130 (2 M12 fail-closed) |
| oracle dec(port) | 160 | 160 | 173 (rest: 4 zero-artifact + 2 M12) |
| port dec(oracle) | 161 | 161 | 175 (rest: 4 zero-artifact) |
| enc byte-ident | 159 | 159 | 162 (+3 gen62881) |
| EXP capped (new) | — | — | 32/32 legit ident; 1 mutant edge |
| crashes/nondet | 0 | 0 | 0 |

VERDICT: U15 SHAPE-P-LONG CONFIRMED merged (8/8 flips self-exact +
oracle-accepts, pins 28B/32B hold); general-62881 3/3 byte-identical;
decoder still refuses NOTHING above n=0 except M12 self-legs; expansion
CAPPED on all legit inputs (32/32) with no over-emit. M12 62881 roundtrip
still FAILS fail-closed both sides (53B emission live, M17 grounds
reproduced) — stays OPEN for enc-lane rework. Remaining enc gaps (M12
multi-block shape, seq/text, U15 1B delta) are known lane-owned items.
