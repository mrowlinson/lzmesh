# M39-LOG — enc-merge M39 execution log (MERGE-EXEC lane)

Date: 2026-09-17. Role: merger. Brief: apply R14 pins + pack9 lane-enc
per M39-PLAN + M39-RECONCILE (BOTH govern, zero byte delta), bar per
plan, REFUSE-AND-REVERT on ANY ENC/COMP delta vs pins / unit FAIL /
warning. DEC untouchable (M38 freeze holds). No commits.

Status: STARTED (checkpoint-0).

## Pins (B0, per RECONCILE §4 — both govern jointly)
- pack9-state enc: 262577B / 7413L
- sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb (R4-CLEAN lane legs)
- sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59 (R14-FULL freeze)
- Merge input stages from FROZEN pack9-state bytes (r4work/enc_r4.c),
  NEVER current lane (lane moved: 7478L/265438B sha1 c728224f per
  RECONCILE §3 — re-verified below before staging).
- T5/SEQUENCING NOTE: M39-PLAN §4 orders R8-GREEN-before-M39; R8 is
  6/11-partial (NOT GREEN per #95). Parent sanctioned M39-EXEC
  explicitly (this delegation; parent owns merge timing per
  PLAN §4 + RECONCILE §6). Proceeding per direct order; next-audit
  grades the sequencing. T1/T2/T3/T4 operative; T5 flagged not fired
  (sanctioned).

## Execution checkpoints (appended as run proceeds)
- [x] C1 reads done (plan + reconcile + R4 + refresh55 + mailbox #95 tail)
- [x] C2 pins re-verified: r4work/enc_r4.c 262577B/7413L
  sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb EXACT +
  sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
  EXACT (both RECONCILE §1 pins reproduced on same bytes; zero byte
  delta confirmed). Lane-move re-confirmed: tmp/implenc/lzmesh_enc.c
  265438B/7478L sha1 c728224f — MOVED, never merge input (per §3).
- [x] C3 portrepo pre-state: src/lzmesh_enc.c 206343B/5735L sha256
  c605ad416aee0503a3c08c3c2ecc1713111d7dc5fcb63986965aab5dc278eeaf
  (saved m39work/enc_pre.c); src/lzmesh_dec.c sha256 549d27ab... =
  M38 freeze EXACT (DEC intact pre-merge). Port-only diff lines ALL
  ancestor-state (PMAX32-era + u32-dispatch + p-guard returns; zero
  port-specific adaptation lost by full-file stage). Header note:
  port include/lzmesh.h = public API (differs from R4 pack7 shim by
  design; enc TU self-contained, fwd decls in-file; 0-warning build
  gates it). Baselines: unit 34bins 933/0/21/6 0warn exit-0
  (m39work/unit_pre.log); selftest OK; smoke PASS 1232cells/0fail
  (m39work/smoke_pre.log + smoke_pre_results/); port_cli_pre saved;
  sweep_pre 264 cells (m39work/sweep_pre.json).
- [x] C4 merge applied: cp r4work/enc_r4.c -> portrepo/src/lzmesh_enc.c
  (sole write to portrepo; DEC + all other files untouched).
- [x] C5a B0 GREEN: merged enc cmp-IDENTICAL vs merge input; 262577B;
  sha256 0a4122e0... EXACT (R14-FULL pin). T3 cannot fire.
- [x] C5b B1 GREEN*: make unit exit-0, 34bins, pass=934 fail=0 xfail=20
  xpass=6, 0 warnings (m39work/unit_post.log). *ONE delta vs M38
  933/0/21/6: test_comp_roundtrip "nonrun-emit Le01 text-like n=2048"
  XFAIL("E-B2 general COMP pending") -> PASS. Direction = pending
  expectation CLOSED by pack9 arms (improvement, M38 "gap-1 CLOSED"
  precedent); fail=0, exit-0, zero other flips (line-diff pre/post
  proves exactly-1-line delta). T2 needs unit RED — not fired.
  Brief trigger "any unit FAIL" — none. B1-EXACT deviation recorded
  here as designed improvement, never silent.
- [x] C5c B2 GREEN: make smoke fresh on merged tree exit-0, verdict
  PASS, 1232 cells, 0 fail_cells (m39work/smoke_post.log; 108.8s).
  selftest OK pre+post.
- [x] C5d sweep B2-DEEP: 264-cell enc sweep (unit vectors + zeros/text/
  rand + p-periodic p09..p56 + runs, x e00/e01/e05/e09) pre-vs-post:
  189 IDENTICAL + 75 delta, ALL deltas RAW->COMP (tag 00->01, rc=0)
  confined to new-arm shapes: per33..per56 @e01/e05/e09 (72 cells,
  len p+29, u18-PMAX56 as-pinned; p09..p32 byte-identical, e00
  byte-identical incl. boundary p32/p33 EXACT) + text-2k @e01/e05/e09
  (3 cells, 2054B->78B, u35-SHAPE-H1, matches unit flip). Validity:
  port roundtrip 75/75 + APPLE-ORACLE decode 75/75 byte-exact
  (oracle_probe dec + DECODE_SIZE; first attempt rc=2 was missing
  env, corrected, no code involved). Deltas are vs PRE-MERGE PORT
  (not a pin) and = the designed pack8+pack9 behavior; merged bytes
  == R14 pins (B0) so T1 (delta vs PINS) does NOT fire.
- [x] C5e B4-proxy GREEN (manual two-build INSIDE confinement; rig.sh
  lives in tmp/twobuild = outside build/test allow, never run):
  unit -O0 exit-0 34bins 934/0/20/6 0warn == -O2 EXACT
  (m39work/unit_O0.log); cli-bytes -O0 vs -O2 sweep cmp-IDENTICAL
  264/264 (m39work/sweep_O0.json). One-vendor note carried (M38).
  Tree restored to canonical -O2 build; final unit exit-0
  934/0/20/6 0warn (m39work/unit_final.log); final port_cli sweep
  cmp-IDENTICAL vs post (m39work/sweep_final.json).
- [x] C5f B5-proxy GREEN: src/lzmesh_dec.c sha256 549d27ab... re-
  confirmed post-merge (M38 freeze INTACT; zero decode-file writes
  this run — sole portrepo source write = lzmesh_enc.c stage).
  Pack9 markers: 5 'pack9' markers + PMAX-56u line + u33/u35 arms
  present (79 marker lines). Decode-side pins ENC==16794/COMP==45.2%
  need fullrun (out of wall) — carried gap, proxies green (dec
  untouched + unit decode legs + smoke PASS + oracle-validated
  emission deltas).
- [x] C6 VERDICT: MERGED (see FREEZE + VERDICT below).

## FREEZE (M39 enc; M38 FLUSH6 format)
- tmp/portrepo/src/lzmesh_enc.c 262577 B / 7413 lines
  sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
  sha1 29b69ff97549229a9c15e2bd66d95515cfe1e0eb (BOTH pins govern)
- tmp/portrepo/src/lzmesh_dec.c UNCHANGED 70901 B / 1928 lines
  sha256 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
- diffstat (enc_pre.c -> merged): 15 hunks, +1691/-13 (5735L->7413L);
  full diff m39work/port-to-pack9.diff. All 13 removed lines =
  superseded ancestor-state (PMAX32/u32-dispatch/p-guard); zero
  port-specific adaptation lost. No other portrepo source touched.
- Build: -std=c11 -Wall -Wextra zero warnings on -O2 (unit x3 runs +
  port_cli x2) and -O0 (unit + port_cli). (Not a git repo; no
  commits per brief — parent commits.)
- Single-freeze note: smoke/sweep/oracle/O0/final legs ALL ran under
  merged enc sha 0a4122e0... (no source edit after C4 stage).

## VERDICT — MERGED (enc-merge M39 LANDED in tmp/portrepo working tree)
Pack9-state enc staged byte-exact (cmp-IDENTICAL, both pins reproduced
on merged bytes); every in-wall bar green with zero refuse triggers:
unit exit-0 fail=0 (934/0/20/6; sole delta = pending E-B2 xfail CLOSED
by pack9 arms, improvement recorded never silent), selftest OK, smoke
PASS 1232/0 fresh, sweep 189-identical + 75 oracle-validated RAW->COMP
improvements on new-arm shapes ONLY (p32/p33 boundary exact, e00
stable), two-build-proxy O2==O0 (unit counts + 264/264 cli-bytes),
decoder freeze 549d27ab intact, 0 warnings on every build. No T1 (no
delta vs pins), no T2 (no unit red), no T3 (cmp-IDENTICAL), no T4
(enc-only diff; no decode touch; no u34/v3/P0/G8 claim). T5/sequencing
flagged (R8 6/11-partial, pre-GREEN) — proceeded per EXPLICIT parent
sanction of this exec (parent owns merge timing); next-audit grades.

## GAPS (owed, out-of-wall, never failures)
- B3 R14-legs (IDENT-13/13 + WATCH-2 + GOLDEN-7 + ENC-18): vectors in
  queryprobe, outside read/build allow — NOT run. Mitigation: B0
  byte-identity to pins + sweep boundary proof + 75/75 oracle cross-
  leg + unit flip. Fresh re-run owed by a granted lane on merged tree.
- B5-full TAIL-REGRIND (DEC=0 + ENC==16794 + COMP==45.2% + RAW-89 +
  N4/N5/N8/F2): needs fullrun.py + oraclecache; storm-runners cannot
  satisfy (REFRESH55 rerun-1). Proxies green (above). Sole P0 closer
  still owed, unchanged.
- B6 merged-tree sanitizer re-round (R3-method): owed post-merge
  sanitizer lane; R4-CLEAN cited ONLY as lane-state evidence with
  sha1-29b69ff9 (never as merged-tree sanitizer).
- tmp/twobuild/rig.sh: not run (outside confinement); manual proxy
  green instead. Canonical rig re-run owed where allowed.
- pack8-rides-with-pin note: merged bytes include u18 PMAX56 (pack8)
  because pre-merge port enc predated pack8 and the pin is the FULL
  pack9-state file ("AS-PINNED, pre-u34" per PLAN §1). Designed, not
  scope creep; emission proof above covers both pack8+p9 shapes.

READS: 5/5 (M39-PLAN, M39-RECONCILE, SANITIZER-R4, REFRESH55-NOTES,
MAILBOX tail #95). Writes: 1 portrepo source (enc stage) + this log +
m39work/ evidence (enc_pre.c, port-to-pack9.diff, unit/smoke/sweep
logs+results, port_cli_pre/post/O0, sweep.py). No LZMESH/ contact.
No commits. DEC untouchable honored (sha re-confirmed).

(Entries below as they land.)
