# U34-DEFS-APPLY — DEFS applied to B-TAB + u35-gate lifts

Date: 2026-09-17. Implementer lane (ENC), packer role.
Wall: sibling ONLY. Reads: U34-DEFS.md + U34-Q19-APPLY.md (0/2 WHY) +
Q19-ANSWERS.md (in-text ONLY; res_q19_*.json never opened; run_q11.py/
run_q17.py never opened) + tmp/implenc/lzmesh_enc.c + MAILBOX tail.
Probes keines LZMESH/ contact. No commits.

## Defs read (ex U34-DEFS)

- DEF-1 lastL = bit-length of LAST Huffman code per lane (bits, ~2..10).
  Code's `btab(L,kk)` with L = lane BYTE-len (u35_layout L7298) is REFUTED
  as a definition (lanes run 21..700+ bytes; lastL lives ~2..10 bits).
- DEF-2 L00-path discriminator: first in-wall candidates H-j2/B-j4/B-j5
  (E01, dc=0, m1=2 lit-HUF). Row (a) pads==0 on listed cells -> L00-path,
  zero-pad correct. Row (b) pads==B-TAB values -> distc=0, must emit.
  No listed hit -> OPEN.
- DEF-3 per-lane decode (L/C/k/m/bitC/pad) + trigger + values. Code's
  value tables (`lzmesh_u4_btab` L740, `lzmesh_pack1_btab` L6383) already
  match DEF-3 exactly on all 8 cells; `pack1_padhi` L6409 already gates
  on l00. No value lift needed. u35 never calls padhi (declines instead).
- INPUTS: 6 shuf/stride/runs IN_HEX verbatim (H-h1/H-h4/H-j1/H-j2/B-j4/
  B-j5). H-j2 OUT full 750B in-text (Q19) -> lane fully reconstructible
  (OUT[16:739], bo=16 laneB=723). B-j4/B-j5 OUT head/tail-only -> lanes
  NOT reconstructible in-text (G1-remaining).

## In-lane probes (transient e1/e1b/e1c/e2/e3, all removed after)

### E1: H-j2 per-lane (lastL,k,pad) decode — VALIDATED 1018/1018

Index/header/canon mirrors from lzmesh_enc.c only (index_pack L6279,
u35_emit L7426-7455, pack1 canon/bitmap/gather).
Byte pins: OUT sha256 FULL-MATCH (6ed16103...), IN len 1020/u44/head
MATCH (sha16 6a6c39779c8b2ce5).

- Index: stored ib=7 (pin), lens [96,89,89,89,88,89,88,88] sum 716.
- Header: mlens sane, bitmap 0x3f, used=48, main table 44 nonzero
  (u=44), maxlen=6.
- Main: litc=1018 dealt i%8 continuous; k in 0..7 on all 8 lanes.
- Attribution: continuous exact 783/1018, then token-2 break. Model E
  (continuous deal + adjacent skip-2 at P) HITS P=782/783 (ambiguity
  benign: IN[782]==IN[784]==0x01, 1-position slide). 1018/1018 exact
  on all 8 lanes. Split/rotation models: no other fit (A: none).
  Replay VALIDATED: syms = IN minus 2-byte match at ~782, no
  deal reset across the tc=2 boundary.

Per-lane cells (E01 dc=0 oracle truth):
lane: L C k m lastL pad bitC
0: 96 767 1 7 6 0 0
1: 89 708 4 4 6 0 0
2: 89 706 6 2 6 0 0
3: 89 705 7 1 6 0 0
4: 88 703 1 7 5 0 0
5: 89 711 1 7 5 0 0
6: 88 704 0 0 5 0 0
7: 88 703 1 7 6 0 0

- Zero listed-cell hits (all lastL in {5,6} -> clean per DEF-3).
- Structural: table maxlen=6 makes a listed hit IMPOSSIBLE on H-j2
  (needs lastL in {7,9,10}; main phase overwrites meta on all lanes).
  H-j2's U3-cell candidacy is REFUTED, not just unhit. ib=7 proxy
  falsified as listedness evidence (as DEFS warned).
- DEF-2: OPEN (no listed hit). Discriminator now rides ONLY on
  B-j4/B-j5 filed lanes (parent-side; not in-text).

### E2: fixture true-lastL audit — 64/64 lanes clean

All 8 reenc fixtures (h1 h2 i1 i2 j1 j3 k3 l1, all IDENT) via static-
access probe: per-lane trueLastL in {5,6}, btab(L,k)=0 AND
btab(true,k)=0 everywhere, pads all 0. No tc=1 oracle pin exists for
either gate row under either predicate. Suite-blindness CONFIRMED
under the true predicate too.

### E3: B-input audit + true-predicate fuzz tax

- B-j4 input (4080B, sha16 pin OK): our want=0 (no-quad cert fails;
  layout=1, maxlen=6, used=48, zero listed both predicates), emit=0
  DECLINED vs oracle 2846B COMP tc=1. Gap is CERT conservatism
  (oracle takes no match; our sufficient-not-necessary cert refuses),
  not B-TAB. Same for B-j5 (want=0, layout=1, maxlen=6, clean).
  No pin compare possible (we decline). Our-side maxlen=6 on both B
  inputs; oracle-side maxlen unprovable in-lane (solver identity
  unproven there) -> logged as parent-side hypothesis, not a claim.
- Fuzz (12000 inputs, n=16..600, 44 syms, 2 seeds): want ~67.4%
  (matches Q19), layout-pass ~86.8%, L-listed ~7.4% (matches Q19 ~7%),
  TRUE-listed ~5.1% (615/12000). True-predicate coverage tax ~5%.

## Lift attempts

- B-TAB (decline -> zero-emit or B-TAB-emit): NO-GO. DEF-2 OPEN
  (H-j2 refuted, B lanes not in-text). E2 proves zero fixture
  coverage under both predicates, so any pad-behavior change stays
  green in-lane and moves unverified bytes on ~5-7% of fuzz inputs
  (615-883/12000) with zero oracle cover — the exact case
  REFUSE-AND-REVERT exists for. No edit.
- L1-only / u35-gate (level!=1 gate L7332 + cert): NO-GO. DEFS G2
  untouched by design: no L5/L9 VIS/predicate defs, no j1/i1-class
  L5/L9 bytes. h1 P=328 dense-VIS pin still open; narrow predicate
  (no-triple + no-rep-anywhere) still has zero oracle L5/L9 cover.
  Lifting the bare gate still mis-emits (h2/j3 triples). No edit.
- lzmesh_enc.c: ZERO edits (fresh compile 0 warnings, 131000B = enc.o).

## Suite counts (this run, prebuilt + fresh-link parity)

Fresh link: `cc -std=c11 -Wall -Wextra -I.` zero warnings; fresh
enc.o 131000B = in-lane enc.o. Transient probes run, verified, then
removed. Fixtures untouched. Each harness run once (unchanged code).

| Harness | Prebuilt |
|---|---|
| reenc h1 h2 i1 i2 j1 j3 k3 l1 | 8/8 IDENT |
| bigcheck | ALL-OK |
| ncapcheck | TOTAL mismatches=0 |
| selftest | fails=0 |
| litcheck h3 i3 i4 j2 k1 k2 | 6/6 tx-dif 0 |
| audit_exact | exit 0 silent |
| e5probe | SELF-CONSISTENT + FILED-MATCH |

Probe scorecard (new this run, transient): E1 H-j2 replay 1018/1018
VALIDATED, 0 listed hits, maxlen 6 (U3 candidacy refuted); E2 64/64
fixture lanes true-clean; E3 B-inputs want=0/layout=1/maxlen=6/clean,
fuzz true-tax 615/12000 (~5.1%) vs L-tax 883/12000 (~7.4%).

## Result

- Landed this run: 0 code lifts. DEFS closed the definitional half it
  promised (lastL def REFUTES the L7298 predicate shape; DEF-2
  procedure + H-j2/B inputs filed), and E1 closes G1 for H-j2
  in-wall — but the outcome is a REFUTATION (maxlen 6, no listed
  cell), so the discriminator stays OPEN and both code gates stay
  safe-declines. Refusals are evidence-backed, not byte-missing.
- Held: 2/2 code gates remain (B-TAB, L1-only u35 gate). Fallback
  handles; suites green 7/7.
- Previously landed (CERT-COMP + NCAP): undisturbed.
- Gaps owed (parent/next probe): B-j4/B-j5 filed-lane per-lane decode
  (G1-remaining; ONLY remaining DEF-2 path) + oracle-maxlen check
  (our-side 6 on both B inputs, unproven oracle-side); L5/L9 VIS
  model + certs (u35-gate, h1 P=328 pin stands); j1/i1-class L5/L9
  bytes; B-input cert conservatism (want=0 vs oracle tc=1 COMP:
  sufficient-not-necessary no-quad cert, needs probe/VIS defs —
  same open family as u35-gate); CT multi-token shapes (general
  scheduler); A1-MODULO (ex Q18); VIS-triple floor pin; n>65536.
