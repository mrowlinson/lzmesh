# LANE-R2-PARENT (Round-2 land: 3 SHIPS, union-verbatim, gates green)

verdict: PROGRESS-3-SHIPS | base: lanes/lane-4 @401b06b2 (tip verified, drift 0)
land branch: lanes/r2-land | box: LOCAL land + verify (Air gates by r2-gate lane)
style: terse, numbers-first.

## 0. HEADLINE

- SHIP x3: store V1-fused-l0try (L0enc +209/+231%) + decv2 reguard (L0dec
  +128/+102%) + enc9a4 DRAIN-FUSE (text-L9enc +6.5%). All SEP, 0 slower.
- Union (store+enc9 enc.c, disjoint hunks, verbatim both): build warn 0,
  smoke 1232 PASS, units 1076/0, FULL/HOLD/FRESH 18800 union-vs-base DIV=0.
- decv1 gate-SHIP but SUPERSEDED (V2 contains V1; landed dec.c IS V2).
- Q/A 7/7 closed (6 in-wave + p30chain-2 carried). morelit EMPTY, ignored.
- NEXT R3: decode L1/L5/L9 (-83s, reader/replay) + flagship enc L9/L5
  (compare-shave Q=4) + L0enc emit-structure parity (2.3x/3.35x left).

## 1. Merges (real, local-only, NEVER push; morelit NEVER merged)

base 401b06b2e -> lanes/r2-land:
- 590ece05 merge lanes/r2-store (1bf0eb28: V1-fused-l0try, enc.c +426/-58)
- 15841436 merge lanes/r2-decode (8d1996ad: V2 reguard, dec.c +70/-33)
- 288f7e1f merge lanes/r2-enc9 (caa995c3: A4 DRAIN-FUSE, enc.c +26/-9)
- c6373640 merge lanes/r2-memo (3b09c999: 7 answers + 3 hints + MEMO-R2)
- c23f2f58 merge lanes/r2-gate (b4650db7: Air session ev, 4 SHIP verdicts)
- 85a79e4a filing gap (6 R2 QUESTIONs disk-only, copy-cmp IDENT; -f)
- (this file) parent report (-f)
All 5 merges auto-clean, 0 conflicts. enc.c union exact-sum: +452/-67 =
(+426/-58 store) + (+26/-9 enc9); hunks disjoint (store <=9453, enc9
>=10869). Staged gate-queue copies lane-vs-gate 25/25 cmp IDENT.
landed md5: enc.c 1cdcc2a9, dec.c dcfcb883 (= admitted decv2 hash).
lanes/r2-morelit: stale pre-R2 base (q1/q2 merges, 12608-file deletion
delta vs tip) — EMPTY for R2, ignored, never merged.

## 2. Per-front numbers (Air n=70/70, r2gate; zeros excluded throughout)

| front | bytes NEW/FIXED x3 | units def/sca | faster SEP | slower | verdict |
|---|---|---|---|---|---|
| store V1 | 0/0 (12784+3008+3008) | 1076/0, 1076/0 | L0enc text +209.3%, mixed +231.3% | 0 | SHIP |
| decv2 | 0/0 | 1076/0, 1076/0 | L0dec text +128.4%, mixed +102.0% | 0 | SHIP |
| decv1 | 0/0 | 1076/0, 1076/0 | L0dec +9.4/+10.2% (non-prize) | 0 | SHIP-SUPERSEDED |
| enc9a4 | 0/0 | 1076/0, 1076/0* | text L9enc +6.5% (prize) | 0 | SHIP |
*scalar via clean rerun (mid-build probe-sync incident; ev2/).
4-variant SEP-slower union = 0 (solo + union both clean).
Local prescreens (all PASS, no FAIL): store FULL 59752 NEW=0, cap 371/371,
huge 8/8, smoke 10/10; decode FULL 12784 NEW=0 x2, FAIL-parity 482/482 x2,
smoke 1088 x2; enc9 18800 DIV=0, smoke 12/12. All builds warn 0.

## 3. Union proof (land worktree, first-hand)

- build: rc=0, warnings=0 (-Wall -Wextra; enc.c+dec.c touched rebuild).
- smoke (tier smoke vs fresh-built oracle_probe, local macOS 27.0.1 =
  Air 27.0.1): 1232 cells, fail_cells=0, verdict PASS.
- units: 1076 PASS / 0 FAIL (3 consecutive runs).
- byte sweep union-vs-base (prescreen_full.py, base_cli from 401b06b2
  archive md5 3d1732f0, union_cli md5 b9e207db): FULL 12784 DIV=0 (77.7s)
  + HOLD 3008 DIV=0 + FRESH 3008 DIV=0 = 18800 DIV=0. Base==oracle per
  gate (base FULL PASS 0 fails) ==> union NEW=0.
- decv1-superseded: landed dec.c md5 dcfcb883 == gate-admitted V2 hash;
  V1 intermediate preserved in tmp/gate-queue/r2-decode/ (attribution).

## 4. Mailbox (Q/A 7/7 CLOSED, GLOBAL diff 0)

- Q-r2store-1/2 -> A (per-block decline; u20 schedule exact) CONSUMED.
- Q-r2decode-1/2 -> A (B1 census digit-exact; attribution) CONSUMED.
- Q-r2enc9-1/2 -> A (duel census/margins; strict-h 94 + joint + m58059)
  A1 CONSUMED, A2 filed post-DONE (compare-shave key for R3).
- Q-p30chain-2 (carried) -> A (skipback split transfer + no sub-rule)
  CLOSED by memo resident while fronts quiet.
- Disk-vs-memo-branch cmp: 7 answers + 3 HINT-R2-* all IDENT.
- Staged for R3: compare-shave Q=4 key + strict-h positions + hash-win
  joint + m=58059 boundary (A-enc9-2); mixed replay/match race note
  (A-dec-2); L0 fine flip map / certainty features / soup ladder (ASK).

## 5. Re-ranked matrix (projected from R2 medians; R3 re-measures)

| rank | cell | was | now (proj) | driver |
|---|---|---|---|---|
| 1-3 | text L9/L5/L1 dec | -83.4/-83.2/-82.2 | same (V2 +1% OVERLAP) | R3 reader |
| 4 | mixed L9 enc | -78.7 | same (+5.2% OVERLAP, dir-ok) | R3 shave |
| 5-6 | mixed L5/L1/L9 dec | -77.6/-76.4/-76.4 | same | R3 replay |
| 7 | text L9 enc | -77.1 | -75.6 | A4 +6.5% SEP |
| 8-10 | mixed L1 / text L1 / mixed L5 enc | -75.3/-71.7/-71.0 | same | R3 |
| 11 | mixed L0 enc | -91.0 | -70.1 | V1 +231% |
| 12 | text L5 enc | -66.6 | same | R3 |
| 13 | text L0 enc | -86.1 | -56.6 | V1 +209% |
| 14-15 | mixed/text L0 dec | -73.8/-73.6 | -47.1/-39.7 | V2 +102/+128% |
L0enc remaining: text 2.30x / mixed 3.35x (emit-structure parity, memo RE).
NEXT R3 fronts: (a) decode L1/L5/L9 word-buffer reader + len/sym u8 tables
(sized, unbuilt) + mixed replay/match volume; (b) enc L9/L5 compare-shave
Q=4 + strict-h cover + m=58059 boundary; (c) L0enc emit parity (memo RE).

## 6. Land record + cleanup

- FF lanes/lane-4 -> lanes/r2-land tip (this commit; clean only).
- Do NOT push (push lane follows).
- Main: no tmp/CLAIM-r2-* (lanes removed own), no air-slot claim (job
  dirs removed after pull), R2 PARTIALs x3 removed (all DONE, superseded
  by this report; cf p30 PARTIAL filed only because Q2 OPEN-carried).
- Pruned (merged, verified): tmp/wt-r2-store, -decode, -enc9, -memo, -gate.
- Main-checkout drift (staged P21/P22/P25-P30 deletions + port/ regression)
  pre-exists, untouched, still needs owner `git reset` triage.
