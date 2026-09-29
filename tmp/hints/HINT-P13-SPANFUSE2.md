# HINT-P13-SPANFUSE2 (p13-memo, fusion backing + store/query round 3)

BUILDS ON: HINT-P12-SPANFUSE (F1/F2/F3/F4) + LANE-P12-W8 span-fuse
beds (cross-call KILLED, within-call ROUTED here) + LANE-P12-STORES
(D5a DEAD mechanism, D5c shipped, D5d census). Backs sibling
p13-spanfuse (CLAIM-p13-spanfuse): F2 site map @0199f229 + F1
D5a-proof reframe + CSE verdict + L5 leftovers. Refs @0199f229.
Wall: own source + committed beds. No Air, no port/.

## S0. STATUS + BINDING (numbers first)

Gap: text-enc L9 +314%, L5 +126%, L1 +77%; mixed L9 +140%, L5 +27%
(README @0199f229, SEPARATED). L9 self (W8 re-profile): parse 38/33
+ catchup 29/25 tx/mx, i5_direct 6.1/4.2, slot_best 8/11. Census:
span iters 1.84M/865K, loadn calls 13.4M/6.8M, heq 11K/402K tx/mx
(pre-D5c base). STANDS: cross-call fuse KILLED (W20 ~0.5% ceil +
store order load-bearing, last-writer-wins). D5a LESSON (binds all
below): per-store branches bankrupt (-17.7% SEP); NO predicated
store on ARM. Every item here must be branch-NEUTRAL or better.

## S1. F2 SITE MAP (within-call load fuse, the lane's item)

load_n = wl_load_n (:225): 7B=ld32+ld16+byte, 5B=ld32+byte,
3B=ld16+byte. 3 chains/pos = ~8 loads + OR/shift glue. LE => w5/w3
are BIT PREFIXES of w7 (mask down, P10-MF-L9 F1; inputs identical
=> takes-ident by construction).
- DIRECT :11901-11941: chains :11903 (3B) / :11931 (5B) / :11937
  (7B). Guards pos+3/5/7 NEST => under pos+7&&h1, ONE ld64 feeds
  h3+h2+h1; strips (5-not-7, 3-not-5) partial-fuse ld32/ld16. Fuse
  LOADS only; store verdicts (kd/f3/ns/tc) untouched.
- SPAN :12007-12168: chains :12009 (3B, h3 leg) / :12107 (5B, h2
  leg) + :12033 (5B, joint arm only) / :12159 (7B, h1 leg inside
  !skip). Guards per-leg (i+3/i+5/i+7); h1 inside !skip. Design:
  hoist ONE w64 under the TIGHTEST guard already evaluated, derive
  w5/w3; legs keep guards for verdicts, reuse w. Branch-neutral
  iff no new guard evaluates on any path — asm-first per site.
- FLOOD :12175+: h3/h2/h1 legs, unconditional except pos0-guard;
  same fuse pattern, sibling maps (not read here).
Precedent: C2 fused g6/g6b/slot/i4 (+7..23%); F1 slot-fusion SEP
SLOWER -1.7..-4.5% on old base = site-sensitive => asm-first (P8)
+ Air A/B PER SITE, never batch-assumed. Ceilings: direct 4-6% L9
self; span share of parse bounded by loadn volume (13.4M/6.8M).

## S2. HEQ-CSE VERDICT (P12 F3: likely DEAD, asm decides)

Span h3-leg heq(cur,i,3u) IDENTICAL args at 4 sites: joint :12029
(post-D5c i5m-hoisted), kdskip :12076, f3skip :12082, tcskip :12088.
D5c bed (LANE-P12-STORES): kd/f3/ns/tc 0 fires on ALL bench legs;
joint passes 5452/200508 tx/mx. So CSE saves ~0 heqs on bench
(joint is the only live site and D5c already gates it). VERDICT:
likely DEAD — 1 asm check (do 4 expand sites survive?) kills or
greens; NO bed without asm evidence. Sibling arms (r1-r4 heq legs
:12057-12068, h2-leg 5u heqs :12141-12147): dead-rule arms, PGO
covers — cite, do not touch.

## S3. F1 REFRAME (cross-loop identical store, D5a-proof shape)

P12 F1 (span-big :12156 re-stored by win2 same slot+value) still
OPEN (never bedded; D5a verdict was intra-site, different bed).
D5a constraint: per-i predicate (~2 compares) LOSES vs L1 store.
D5a-proof shape: LOOP FISSION, not predicate. Overlap range
[i in max(span_lo,ins)..min(end,m), +i+5<=size + span-!skip +
win2-window] is computable PER CATCHUP CALL (all terms loop-
invariant except !skip — audit: !skip varies per i; fission needs
skip-pattern or !skip-inside-overlap proof). If range precomputes:
split span loop into pre/overlap/post; overlap range drops ONLY
big[s] write (keep small-store, qlink, f3skip, verdicts —
side effects pinned); takes-IDENT by final-table-equality. ZERO
per-i branches. Bed: co-fire rate first (span-big re-stored same
slot+value / total); fission design second. Ceiling: span iters 1.84M/865K tx/mx x big-store share TBD by bed.

## S4. STORE/QUERY ROUND 3 (leftovers, mostly follow-up)

- D5d: W9 walks 0/319600 port runs FULL+hold+fresh. qlink traffic
  (3.3M writes/enc tx-e09) DEAD on all gated corpora. Removal needs
  fresh-corpus proof (walk exists because some corpus fires it) —
  follow-up lane, NOT spanfuse (attribution + risk).
- Query side CLOSED (P12 F4 stands): t1 75.7/72.6% text wins, slot
  hot PCs C2-fused, s2 peq hoisted, W9 moot. 0% there.
- L5 (mixed +27% gap): g6_store 3-hash no-heq 4.0/query + windows
  (:10634-10659 region) = same F2 fuse pattern, follow-up AFTER L9
  (keep spanfuse L9-scoped for clean A/B). i4_tier redo 0.5/query,
  P1a (ncut 2-4) + P1b (samepos 0/149516) KILLED with data.
- L1 (text +77%): s2link 5-6/query, dedup 0% CLOSED; S2 deep-tail
  42 calls >32 steps mixed-only (D5f, tiny, needs fresh proof).

## ORDER

1. S1 direct-fuse (1 diff, asm-first, Air alone) -> span-fuse same.
2. S3 co-fire census (1 bed; fission iff ~all re-stored).
3. S2 asm check (1 bed; expect DEAD, cite asm).
4. S4 qlink-removal design parked to follow-up (no bed this wave).
Expectation: S1 1-3% L9-enc; S3 0-5% e09 (bed decides); S2 ~0%.
All takes-gated: FULL 0 NEW + holdout 0 NEW before any timing
claim (byte gate doubles as fuse-correctness proof: any NEW =
mask bug, not a bed).
