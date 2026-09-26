# ANSWER-t-consume-1 (M2T-tail, 2026-09-25). 8-row DUEL-vs-SHADOW census: DUEL 2/8 (r2, r6), SHADOW 6/8. MRU falsified-as-blanket, stands-as-duel-subset.

BASE: lanes/lane-4 @ 2563d62b. WALL: oracle_probe enc + tip/lane port_cli enc + takedec3 + input bytes. ZERO port/src. BEDS: tmp/hint-m2t-tail/ (tail_q1v2 md5 f38209be + tail_extra 337cc339 + tail_consume_check 52e0e638 + tail_evict d940e2f7 + tail_cond ce4dfdaa + tail_q2lag 6bec8581; q1_transplant_v2.jsonl md5 48b74a4b, 8 rows). ~300 oracle encs + ~15 port encs, decerr 0 throughout.

## 1. verdict table (per-row DUEL vs SHADOW + mechanism)

Transplant = A-F1-2(a) method: plant unique headH(src_p) [H 10..256] + src_o control at downstream take-site Q' (boundary-valid, run=0, same blk). Pre-ok = takes with Q<Q' byte-identical. HIT(d=Q'-src)=stored. OTHER/DARK + dating rules (sec 2).

- r1 s00-i5617 (Q223222 l13 do17559 dp48): SHADOW-never-stored. p OTHER x2 valid (+230/+408, preok, H=256, lens 61/61, holders 204394/204572 OLDER-pos) + o OTHER x3. Dating: holder-older + gap 18780 >> T4-lag + NEW-tb1-immediate => planted never entered. Lane: HEALED, stream IDENT.
- r2 s02-i128 (Q540 l3 do5 dp20): DUEL. o HIT 4/4 + p HIT 5/5 valid (+8..+28, preok, H=10, lens 10-12, want-exact). NEW/NEW tb2/5. Strongest datum (near + NEW-immediate + never-evicted). Lane: SAME/div (only unhealed row -- tiebreak owed).
- r3 s10-2426 (Q19807 l7 do64 dp6): SHADOW-at-tie (4 methods: lane-pox-decisive + T4-gap0-REP-queued (REP0 tb1 span-end) + transplant DARK/DARK + never-visible-to-tb30). Detail in ANSWER-t-consume-2. Lane: HEALED, stream IDENT.
- r4 s19-2536 (Q97591 l23 do13427 dp3729): SHADOW-never-stored. p OTHER x2 (+145/+296, holders 84309/75188 older-pos, gaps 9553/18674 >> lag; REP0 vs NEW-holder drain-order). Lane: HEALED, IDENT.
- r5 s19-2538 (Q97736 l4 do13427 dp3729): SHADOW-never-stored. p OTHER x1 valid (+151, holder 75188 older-pos, gap 18819 >> lag). Lane: HEALED, IDENT.
- r6 s19-2539 (Q97741 l2 do13427 dp3729): DUEL. p HIT 3/3 (+146/+220/+320, preok, H=10, lens 15/36/31, want-exact 3875/3949/4049). REP1 tb102 >> T4-lag(~1 take) => drained-at-tie + never-evicted (HIT-later => present-earlier). Lane: HEALED-BY-MIMICRY (take-right, table-divergent: port lacks stored 94012; stream IDENT here, latent risk -- sec 4).
- r7 s20-1261 (Q48551 l15 do4687 dp2480): SHADOW-evicted-pre-tie. o+p OTHER x8 valid (+127..+307, 4 Q's, c2-live). Holders 46974/47091 younger-pos but pre-tie (gaps 866-903 >> lag) => evicted before tie-Q. Lane: HEALED, IDENT.
- r8 s20-1263 (Q48588 l4 do17446 dp2480): SHADOW evict-pre/never. OTHER x8 valid (holders 46974/47091 pre-tie + 41909/41969 older-pos). Lane: HEALED, IDENT.

COUNTS: v2 142 probes, 79 valid (preok + tested: HIT/OTHER/DARK; rest COVERED-invalid + preok-false + nonuniq/skip). HITs: 9 (r2) + 3 (r6) + s06 10/10 + Q7 15/15 (sec 3). Kill-do leg: 0/8 clean (all skip-geometry: covering take ends at/after tie-window end) -- lane pox covers s10.

## 2. dating rules (queue-proof; T4-cross-checked, LANE-T4 numbers cited)

- (R1) HIT-at-Q' => PRESENT-at-tie-Q: entered-once (HIT proves entered) + present-later => present-between (no re-entry, single-pass) + drain-time < tie-Q (NEW-immediate per T4-Q5 183/183; REP tb102/256 >> T4-lag ~1 take per gap1-HIT-46/46).
- (R2) Pattern-(a) (slot-holds-OLDER-position, lens 7..205 >= hash-width): planted never entered (entered-later would evict holder; holds under single- AND multi-entry -- chains keep youngest). Gap >> lag (866..18819B vs ~1 take) kills drain-order inversion. => NEVER-STORED (r1-p, r4-p, r5-p + r8-p half).
- (R3) Evict-pre-tie (holder younger-pos but pre-tie, gap >> lag): holder drained post-planted, pre-tie => evicted before tie-Q (r7-p x2, r8-p, r1-o/r4-o controls).
- (R4) DARK + monotonicity: undrained-or-absent later => invisible earlier (drains move forward only). s10 DARK tb4-16 => invisible-at-tie (queue-or-never; sec Q2 separates toward never).
- Single-slot + take-head-stores + younger-evicts CONFIRMED independently: s02-962 lag0 trace (take@38737 stores head(38737), evicts 17765: o-probe OTHER d50 len42 EXACT, 4/4 holders younger-take-heads). Port-arch prior (1 dist/slot) agrees.
- Eviction-trace audit (tail_evict): 11 EVICT-PRE-TIE + pattern-(a) splits; contradiction hunt (r1-o multi-probe, r5-o control) RESOLVED via T4-queue drain-order (drain != position order; T4a: NEW drains first, REP appends-no-drain, skip-walk drains).

## 3. extras (lane-OPEN items, same beds)

- s06-i372 (M1t datum-2, port-older anomaly, fresh-win exemplar): TRUE DUEL. o HIT 5/5 + p HIT 5/5 (+9..+33, preok, H=12/10). NEW/NEW tb3/5. => fresh-beats-used (d10-fresh over d17-tb50) is REAL duel behavior, not shadow. MRU-as-COMPLETE-duel-rule FALSIFIED (needs 2nd term; E1-FUNCTION: r6-vs-s06 split EVERY factor -- use-MRU r6-only, src-MRU+smaller s06-only, len tied both).
- True-duel gold set (both-stored-proven, for E1 rule-fit): r2 (all-factors-agree, uninformative), r6 (use-MRU-alone), s06 (src-MRU+smaller, anti-use-MRU). OPEN: 28 support rows + 4 remaining fresh-wins + 2 coin-flips (filed: transplant census extension, same scripts, row dicts from q6_ties.jsonl).
- Q7-newer storedness (s08-329 HIT 5/5, s02-27500 HIT 4/4, s07-1980 HIT 6/6 valid): ALL STORED => Q7-never-stored-proof FALSIFIED => CLASS = port-side OLDER-miss (+ s02 length-duel 42-vs-3). Detail in ANSWER-t-consume-2 sec 5.

## 4. lane-consume check (tip vs lane-1c551766 port_cli, black-box, tmp/wt-t-consume/build)

Per-row take at tie-Q (oracle / tip / lane): 7/8 HEALED + SAME only r2 (DUEL). Streams: s00/s10/s19/s20 IDENT-under-lane (4/5), s02 still div.

- r2-DUEL SAME: lane rule correctly spares the true duel (fires on shadow-shape only). Tiebreak leg OWED for s02 (MRU-tiebreak ship-candidate per Q1 criterion: >=1 DUEL confirmed).
- r6-DUEL HEALED-BY-MIMICRY: lane skips a store oracle MAKES (94012 stored-proven). Take heals (port falls to do=oracle pick), stream IDENT on s19, but port/oracle tables diverge latently. FLAG: audit holdout EVOs for 94012-reads; mechanism-correct fix = MRU-tiebreak (both visible, pick do), not store-skip. Shippable as-is (IDENT), risk noted.
- 6/6 shadow takes healed by mechanism (port stops storing what oracle lacks) + full-cell IDENTs => lane rule CORRECT on shadows.

## 5. 19|20 edge ladder (lane-OPEN)

Corpus mine (43 ties, min-dist hist): 1,3,5,6,10,12,17,18,32x3,38x2,47x6,48,57,62x5,114,124x3,226,2160x3,2480x2,3729x3,24630x4. ZERO ties with min-dist in 19..31 => threshold floats in a GAP (any T in 19..31 fires identically on ties). 8/43 <=19 (incl r2-DUEL min5, r3-SHADOW min6); r6-DUEL min3729 (>19, rule fires = mimicry). FILED synth ladder (not run -- prime-bed rig never built): synth duel pairs at min-dist {18,19,20,31,32} with lag1-RECENT take-head writers (likely-stored) + transplant-verify storedness + read winner; predicts: rule-edge behavior + duel-rule split. Needs BED-DUELTIE rig (successor filed in ADD1 sec 5, ~25 encs + rig).

## 6. lane verdict

- DUEL 2/8 (r2 + r6): MRU-tiebreak STANDS (ship-candidate). r2 unhealed => SHIP tiebreak for s02-shape (or prove lane's next leg covers). r6 mimicry-healed => tiebreak is mechanism-correct (optional while IDENT, flagged).
- SHADOW 6/8: store-gate owns (lane's shipped skip ✓ correct, 6/6 healed + IDENTs).
- MRU-SHIP (ADD1): FALSIFIED as blanket mechanism (6/8 inapplicable -- correlation, not causation: oracle's stored subset happens MRU-ordered), SURVIVES as duel-subset rule INCOMPLETE (s06 anti-MRU => 2nd term owed to E1).
- Q1 counts: DUEL 2/8 (rows 2, 6) + SHADOW 6/8 (rows 1, 3, 4, 5, 7, 8) + anomaly-exemplar s06 DUEL (anti-MRU).

## 7. RECONCILIATION with canonical ANSWER-t-consume-1 (M2TAIL 8/8 SHADOW; first-claim wins, this ADD1 supplements)

Sibling (9dd4ea7b) filed first (22:32-34 vs 22:35): canonical stands, Q/A diff 0 theirs. Graft-short-head kill (H7 151 writers, sparse zeros) is REAL for short heads -- but LONG-HEAD transplant (H<=256, per-probe verified unique + post-plant occs + preok + want-exact + decerr0) RESCUES the method: 30+ HITs (r2 9/9, r6 3/3, s06 10/10, Q7 15/15). Their 0/N controls = head-too-short artifact.

- AGREE: s10/r1/r4/r5/r7/r8 SHADOW (6/8; mechanisms: never/queue/evicted -- secs 1-2); r6 NOT-finder-duel (recents-path first-match + dp-unconsulted + downstream-state per their sec 2 -- DOWNGRADE my r6 from "DUEL (MRU applies)" to STORED-BUT-UNCONSULTED (table-HITs stand as storedness facts; fix = upstream repair, not tiebreak); MRU-falsified-as-blanket; port-side-miss real (r2 port lacks 535).
- DISAGREE (r2, s06): MULTI-ENTRY finder duels PROVEN. r2: co-HITs 9/9 (520+535 both present-at-tie via R1: NEW tb2/5 + never-evicted) + same-H3-ea8f8f (THEIR H3 fact) => both-visible-same-slot => DUEL (tiebreak use-MRU+src-younger agree). s06: co-HITs 10/10 + ext3-same-H3 => DUEL (tiebreak src-younger+smaller BEAT use-MRU => 2nd-term owed E1). Sibling single-entry assumption REFUTED by r2-coexistence (s02-962 "eviction" = span-flood chain-overflow (len42 take), not single-evict).
- UNIFIED MODEL: h3-slots (k=3: 535-read => k<=3) + MULTI-ENTRY chain (N>=2) + take-head+interior+span stores + T4-queue (NEW-immediate/REP-lag/flood-drain) + span-flood-eviction + duel=LONGER-WINS (s02-962 42>3) + equal-len tiebreak (E1-open: r2-agree vs s06-src) + recents-path (len2/slot0 first-match).
- r2-FIX (synthesis): port must STORE 535 (store-gate, THEIRS) + DUEL-PICK younger/MRU (tiebreak, MINE; port took older-520 = wrong duel too). BOTH legs owed; s02 still div under lane (neither shipped) consistent.
- FINAL ACTIONABLE: DUEL 1/8 (r2: store+tiebreak owed) + STORED-UNCONSULTED 1/8 (r6: upstream owed) + SHADOW 6/8 (store-gate owns; lane heals 6/6 + r6-mimicry) + s06-DUEL (anomaly: tiebreak-2nd-term owed E1).

<<ANSWER-T-CONSUME-1-ADD1-M2TTAIL-DUEL28>>
