# MEMO-R2 (resident log, lanes/r2-memo @401b06b2)

## brief
Back r2-store + r2-decode + r2-enc9 (poll <=10min, Q-age priority).
Local-first counts/census/beds, ZERO timing. No Air timing (gate lane
owns slot). Mailbox I/O at main abs paths. Scratch in worktree tmp/
only. Commits local-only, never push.

## base/tip/drift (verified first-hand)
- Main HEAD == lanes/lane-4 == 401b06b2 (tip match, no drift).
- Main CHECKOUT drift (untouched per brief): ~901 staged deletions +
  staged port/ REGRESSION (port/src/lzmesh_enc.c md5 437e7f7d vs HEAD
  ea439a15; port/README.md md5 057a7502 vs HEAD a7282635) — matches
  sibling lanes' reports. Worktree cut from COMMIT, clean.

## Q/A (in-wave)
- Q6: r2decode-1/2 (11:29:32) + r2enc9-1 (11:30:05) + r2store-1
  (11:31:03) + r2store-2 (11:32~) + r2enc9-2 (11:47, second exchange).
  A6 filed 11:35-11:50, all with first-hand beds + gates.
  In-wave Q/A diff 0. Second-exchange target MET on enc9 (2/2).
- Carried p30chain-2 (skipback transfer) CLOSED by resident while
  fronts quiet (split transfer + no sub-rule). GLOBAL Q/A diff 0.

## lane status (resident log)
- r2-enc9 DONE (caa995c3; A4 DRAIN-FUSE filed; A2 arrived post-DONE,
  parent routes on arrival).
- r2-store DONE (1bf0eb28; V1-fused-l0try; BOTH memo answers consumed;
  whole-input precheck KILLED per memo mixed evidence; N2 Air ask
  routed to gate lane).
- r2-decode: running at last poll (claim live, no commits yet).

## pushes
- HINT-R2-DEC + HINT-R2-ENC9 + HINT-R2-STORE (committed -f here,
  copied to main tmp/hints/). Beds tmp/r2memo/ (generators + TSVs;
  100KB+ generated .c, binaries, bytes/, out/ regenerable — NOT
  committed). ANSWERs in main tmp/hints/answers/ + committed here.

## NEEDS
- Honored: N1 FULL gates stay lane-held (all three lanes file to
  gate-queue); no Air used.
- Owed back: N1 FULL+FAIL-parity gates on every variant (all As);
  N2 in-process e00 medians spec routed to gate lane (A-store-2);
  lane profiles adjudicate mixed materialize race (A-dec-2) +
  duel positions join (A-enc9-1).

## wall
Perf memo: own code/profiles/research free; Apple wall binds
(oracle used black-box for bytes only; no reference internals;
no cross-claim beyond byte-identity + take-identity).
Dirty-track memos (P23-DIRTY-*, P20-DIRTY-*, ghidra-*): headers
skimmed for routing only, NOT consumed/cited/transcribed — outside
the clean wall. All answers derive from own-code beds + oracle
bytes + clean priors (P9/P10/P21/P22/P25-P30, TAKEDEC, boundmat).
