# DROP-r23-memo-deccensus1 (H9 decode-path census 12/12 EXACT + byte-closed: tL9d = 96.7% short-match ops; L5/L9 same shape; bulk/memcpy dead on text)

lane: r23-memo | rig: mk_deccensus.py (pin-verified) + census_cli, warn0, bytes EXACT 12/12 (census == port_cli == corpus). base 9a4c6fc0c dec db4ae6b7. sources tmp/r23memo/ on lane branch.

## tL9d per decode (text-256k L9, out 262144; accounting closes 262143+1 fb byte)

- syms: 71208 u32 (99.93%) + 49 checked (0.07%). builds 32 / 4272 syms. substreams 16, blocks 5/0.
- output bytes: sm48 142321 (54.3%) + sm816 111186 (42.4%) + slit3 5734 (2.2%) + sm3 2029 (0.8%) + match 539 + lit 190 + matchslow 144. SHORT-MATCH fast paths (4-16B dual-ld/st) = 96.7%.
- ops: sm48 20524 (avg 6.9B) + sm816 10823 (avg 10.3B) + slit3 5581 + sm3 690 = 37618 short ops, 7.0B/op. price = per-OP overhead (branch ladder + dist-resolve + dual ld/st), NOT bulk copy.
- bulk memcpy (match+slow+lit) = 873B = 0.3%. fill/filloop/move = 0-fire on bench paths. u1: 166K ld (877KB) + 63K st (337KB).
- overlap rate: matchslow 16/37648 = 0.04% (d<take rare on text).

## mL9d contrast (mixed-128k L9, out 131072; closes 131071+1)

- bulk 70%: matchslow 50946 (38.9%, avg 531B) + match 24291 (18.5%, avg 86B) + lit 16607 (12.7%). short paths 30%: sm48 24021 + sm816 12347 + small.
- mixed decode = BULK-copy bound; text decode = OP-bound. different hunts.

## L5/L9 same-shape flag (load-bearing for neutrality)

- tL5d ≈ tL9d to ~1%: u32 71864/71208, sm48 20768/20524 ops, sm816 10655/10823, builds 32/32. mL5d ≈ mL9d likewise (bulk shares within ~1pp).
- one engine, one scale: any decode shape change moves L5+L9 together. L9-ONLY decode lead unlikely from shape side (no L9-specific token mix visible). direction = neutrality-safe, but flagship gap must come from Apple-relative difference (matrix decides).

## cross-check vs tL9d-prof1 (independent census, same tip)

- EXACT agreements: blocks 5/0, substreams 16, builds 32, build_sym 4272, u32 71208, checked 49, slit3 5581, lit 22/190B.
- reconciled Δs (bucket definitions, closes exactly): their m_take buckets exceed mine by 17 total (0-3: 691/690, 4-8: 20530/20524, 9-16: 10832/10823, gt16: 31/30) = 16 d<take slow-path takes (they bucket by take, I count slow separately) + 1 take-0 (they include, I count store-fires). no contradiction.
- corroborated: match_copy ALL scalar (NEON 0-fire), replay eq/generic 0-fire, suffix slow 0-fire. memo position on all three: 0-fire-UNPROVEN → KEEP per r-fuse precedent (deletion needs proof, never 0-fire alone). their mallocs=16/~70KB per decode cited (not re-censused by memo).

## bless/kill for tL9d lane

- BLESS: short-match op cost (31K sm48+sm816 ops/decode); u32-round sym cost (71K syms); dist-resolve per-token inline cost; build package P1 (~10% cell per their profile, unbedded by memo — no kill); single-alloc P2 (OOM-shape theirs to gate).
- KILL: bulk memcpy on text (0.3%), table-build COUNT (32, trivial — P1 attacks per-build cost, different), checked tails (49 syms, 0.07% — guard-hoist EXHAUSTED reconfirmed on H9), fill/move (0-fire), L0-style guards.
- profile frame (theirs, cited): replay ~30%, huf family ~45% (sym ~19 + build ~12 + substream ~9 + rev ~2.5). census volumes consistent (71K syms + 38K replay ops).

## scale anchor (both pp, cited)

- tL9d PGO R22 +5.5 rel-pts EXACT-touch OV (matrix-2); +6.2 under drop-rep1 (matrix-3 replication). gap-share per matrix RANKING (tL9d gap anchor theirs). code +0.5-1% on PGO likely SEP under BOTH rigs (their read, concurred arithmetically).

## consumes

- DROP-r23-tL9d-prof1 (independent census + profile + P1-P4 shaping) | DROP-r23-matrix-3-methodology (+6.2 leg) | DROP-r22-matrix-2-pgo (5.5 anchor) | HINT-R3-DEC (guard-exhausted prior, reconfirmed) | deccensus rig + 12 .cen files (NVME deccensus/).
