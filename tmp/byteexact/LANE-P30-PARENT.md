# LANE-P30-PARENT (W9 chain-delete SHIP; g6big/skipback DOUBLE-KILL)

verdict: PROGRESS-SHIP (chain-delete text-L5 +1.1 SEP, 23 OVERLAP,
0 slower; g6big prize-killed + cover-bet proven; FULL/HOLD/FRESH
NEW=0 FIXED=0 x3; Q/A 1/2, Q2 OPEN-carried, non-blocking)
base: lanes/lane-4 @e4d30839 (tip verified, drift 0)
landed: lanes/p30-chain @b3fedee7 + lanes/p30-memo @946b32f2
 (0 conflicts; merges 52bd5679 + 22484fa9)
box: counts/beds LOCAL; timing + byte gates Air M1 (easy-ssh submit,
serial) | variants built: 2 (base/cd) | Air submits: 1 (~1.5h wall)

## 1. Ship arm (CHAIN-DELETE, Air n=70 = RUNS-10 x REPS-7, v2 protocol)

- Verify-0 (LOCAL, FULL scale): forced-QPICK=1 vs base 0/12784 DIV
  + 0 W9TAKE total (seeds 0..16 x e00,e01,e05,e09). Memo 0/1883
  zero holds at FULL scale. Structural: qlink never written since
  P23 V5 => walk body unreachable by construction.
- Delete: port/src/lzmesh_enc.c +21/-140, one file (W9 walk + W9Q
  trace + qpick/qtrace/taketrace fns + qlink field/alloc/memset/
  frees + sprev threading). YF verbatim. nm: 0 W9 syms;
  __TEXT -1840B (-0.9%). Default-path allocs + OOM shape identical.
- Air timing (load 1.44-1.57, 0 refusals): 1 SEP / 23 OVERLAP /
  0 slower. text enc L0 -0.0 / L1 -0.1 / L5 +1.1 SEP / L9 +0.0;
  mixed enc L5 +1.5 OVER / L9 +0.8 OVER; dec all +0.0-1.0 OVER
  (untouched path); zeros-L5 +5.0 OVER = timer quantization
  (bands 2976-3125 both sides), not signal.
- port/ diff vs base: 1 file, +21/-140 (5320b78e); merge result
  byte-identical to ship tip (sha256 17b62bddeb301b56...8a9ec02,
  blob 3555d5b1; matches filed cd enc-sha16).

## 2. Kill arm (G6BIG double-kill: prize + safety; skipback prize-killed)

- Prize (LOCAL counter probe, T2-interior = runlen>=2):
  bigint+sbint/enc = 0+0 text / 5+5 mixed / 0+0 zeros on the GATED
  corpus (<=150ns vs n=70 bands +-10-30us, 200-600x below
  resolution). FULL-wide (6392 e05+e09 cells): big 632/112722
  (0.56%), sb 38567/8332645 (0.46%). Probe validated (text
  g6int=3684 = ANSWER-p29mf-1 T2-interiors). Side: e09 never
  calls G6 stores; zeros: zero stores of any kind. No diet built
  (check cost on 830 mixed big-calls alone exceeds 5-store prize
  ~40x). Kill stands on prize alone.
- Safety (ANSWER-p30chain-1, consumed): big-table interior reads
  PROVEN 24,806x strict h-wins w/ oracle transfer (witness
  s03-n53-alphabet-e05 take#3; 320,942 IDENT tier-plausible) --
  g6big-skip 0/758 survives only via small-table cover over 320k+
  takes. Boundary-duel take-cover: 1 hit (rc-per-d16-L8192-emb-e09
  DIV, port-side).
- Skipback: prize-killed on gated corpus (sbint/enc 0/5/0);
  QUESTION-p30chain-2 (skipback-2 transfer + narrowest rule)
  OPEN-carried, record-only (kill stands on prize + ANSWER-1).

## 3. Memo arm (HINT-P30-CHAINADJUD: dead-proofs + boundary matrix)

- Chain-delete SAFE, 3 independent dead-proofs post-fuse: D1
  static (qlink = malloc+memset-EMPTY only, default-off=>NULL;
  w9_prev_record deleted P23 V5); D2 gate (L9 + sprev + QPICK=0;
  QTRACE=-1 unreachable); D3 dynamic re-verify post-fuse
  (QPICK=1 0/1883 DIV, W9TAKE 0).
- Boundary matrix (prefix-P x L x d, port vs oracle, 252 cells):
  DIV 76/252, monotone thresholds, no speckle. Discriminators:
  (i) P<=64 always IDENT, P>=256 diverges (duel needs >=256B
  random prefix); (ii) L5 heals with prefix (onset 96->192->
  512->none d32), L9 does not (P-flat); (iii) L32 IDENT
  everywhere (extends P29 emb 18/18); (iv) d257 = L<d IDENT +
  L512-only DIV.
- NEEDS honored: N1 FULL gates (step-1 gated; step-2 unbuilt);
  N2 PMU unavailable noted. Staged on ASK: P64/P256 threshold
  ladder, L5-heal drill, cover census, h-win rate by band.

## 4. Byte gates (Air, all GREEN; parent re-verified from filed JSONs)

- oracle-gate 12/12 pinned (12-line pin-set filed).
- builds rc=0 warn=0 x2; units 1076 PASS rc=0 x2 x {default,scalar}
  (grep-counted 1076 PASS both cd logs).
- FULL(17/0) 12784: base 0 / cd 0. HOLD(4/17) 3008: 0 / 0.
  FRESH(4/21) 3008: 5 / 5 (standing alphabet ENC_DIFFs, findings
  files byte-IDENTICAL by cmp).
- newdiff NEW=0 FIXED=0 all 3 tiers. enc-sha16: base
  747384afb4b1282e (= P29 ship) / cd 17b62bddeb301b56.
- Caveats (carried, bytes unaffected): FULL-cd wall 1192s vs
  FULL-base 304s (Air noise mid-run, load ~3.9, no competitor;
  timing phase quiet w/ own load gate); zeros-dec L0 n=67/66
  (filtered reps, OVERLAP, same as P29).

## 5. Filing + merge proof

- Merges: 2 real merges (--no-ff), 0 conflicts (disjoint sets).
- Filing: QUESTION-p30chain-1/2 + PARTIAL-p30-chain force-added,
  cmp-identical to main-disk copies. Q1 closed (consumed);
  Q2 OPEN-carried (routed on arrival). ANSWER-p30chain-1 arrived
  via memo merge, cmp-SAME vs main-disk copy. Q/A 1/2 + carry.
- port/ merge result cmp-identical to lanes/p30-chain ship bytes
  (blob 3555d5b1 both sides; sha256 17b62bdd...8a9ec02).
- Deviations: main tmp/CLAIM-p30-chain.md already absent (nothing
  to remove). Prior result 1 carried no inspected evidence; parent
  proceeded on first-hand gate verification (zero FAILs found).

## NEXT (P31, per close-pointers + Round-1 matrix)

P29 close-pointers status: (1) chain-delete + g6big adjudication
CLOSED (shipped + double-killed); (2) memo backfill (boundary
matrix + take-source decode) CLOSED (HINT + ANSWER-1); (3) do-NOTs
extended below.
Round-1 matrix = P30 boundary discriminators + staged-on-ASK.

1. ROUTE on arrival: ANSWER-p30chain-2 (skipback-2 transfer +
   narrowest rule) -> record-close; kill stands regardless.
2. SHIP-CANDIDATE: remaining peek-cost bets keep full cascade
   semantics: duel-compare shave (V4 legs), skip-ahead
   (takes-gated). Duel work must respect matrix: P<=64 + L32
   shapes are duel-quiet; P>=256 L>=64 boundary behavior
   preserved and FULL-gated.
3. MEMO BACKFILL on ASK (staged Round-2): P64/P256 threshold pin
   (P=96/128/192 ladder); L5-prefix-heal mechanism drill;
   small-table cover census (new C); h-win rate by band (prize
   sizing); lane cur-side duel legs on the 1 boundary hit +
   any FULL DIV (port take-trace knob, memo cannot see them).
4. Do-NOTs (all bedded dead): no g6big re-bed (prize-killed +
   cover proven); no skipback salvage without a Q2 rule
   (prize-killed on gated corpus); no 7B-only re-bed; no runskip
   re-bed (dead to T4096); no chain beds (code deleted).
