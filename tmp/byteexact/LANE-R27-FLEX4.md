# LANE-R27-FLEX4 (FINAL: E2 BANKED — bytes-GREEN all gates, 1 batch, 0 timing)

branch: lanes/r27-r27-flex4 | base: 2b7238fd4 (R26 land) | worktree: $NVME/wt-r27-r27-flex4.
verdict: BANK (E2 micro leg bytes-gated + priced; stack road killed wave-wide).

## 0. HEADLINE

- E2-build delivered: strict-half delete (6 `ln<N` halves r0/r1 x h1/h2/h3,
  24 lines, vehicle 197de69e BYTE-IDENTICAL mL9 regen).
- bytes-GREEN (Air batch pid 8314, 10:32-11:14Z, exit 0): FULL17 12784/0 +
  HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 + smoke1 1232/0 + smoke4 4928/0 +
  IDENT/PGO-IDENT 12/12 + units 1083/1076/0/0 BOTH modes x3 trees +
  oracle 24/24 (1e627ce5). NEW=0 everywhere, buckets {} empty.
- price: 6/6 halves LIVE (PGO cbr -7, never-taken), fetch/decode-only
  ~0.01-0.05% (memo FORMAL). road killed (stack +0.07-0.37 < +0.6): E2
  banks as micro leg, no prescreen (Q2 BYTES-SUFFICIENT).
- Air spend: 1 batch submit + 2 read-only probes + 2 rsync/verify; 0 timing.

## 1. AIR (1 burn, serial #2)

- WINDOW-GO wave-1 -> refusal (tL5d #1 running) -> SERIAL-QUEUE #2 ->
  vectors fix -> cliskip fix -> CALL #2 -> submit 10:32:40Z pid 8314
  (--mem 4G --cpus 2, claim-poll slot-absent) -> exit 0 11:14Z (~42min).
- preempt watch armed entire run (45s granularity); slot never claimed.
- pull 12MB + remote clean (results/ removed; vectors/ LEFT 26 files for flex5).

## 2. BYTES (GREEN, committed bee2c9db3)

- tiers: full17 12784/0 PASS / hold 3008/0 / fresh 3008/0 / smoke1 1232/0 /
  smoke4 4928/0 / d77 57904/0. findings.jsonl all empty (0 divs).
- units: base/V0-ctl/E2-var x default/scalar = 1083/1076 rc0, 0 real FAIL
  (failgrep=60 = XFAIL/XPASS/"PASS failsafe-n" symmetric), SKIP=0 all 6.
- -S (Air): filt 16=16, ccmp 292=292, cset 298=298 (== local read EXACT).
- oracle: vecs=24 sha=1e627ce5 == matrix/tL5d pinned.

## 3. CODE (lane branch; zero port/src drift)

- tmp/r27flex4/patch/mk_e2.py + port/bench/air/r27flex4/{enc-e2.c,batch-e2.sh}
  + tmp/r27flex4/web-ccmp.md + tmp/byteexact/LANE-R27-FLEX4.md
  + port/results/r27flex4-E2/ (41 text-evidence files; binaries excluded).
- commits: 136d743a6 vehicle + 210496cd8 batch + 88b300fc9 LANE-draft/web +
  365bb54ad S-fix + 30401d080 vectors-guard + 2a1e9e283 cliskip-guard +
  bee2c9db3 evidence (+ this LANE-final).

## 4. COMMS

- filed: CLAIM x2 (removed at DONE) + hb, QUESTION-1/2, DROPs x6
  (e2regen1/e2s1/e2formal1/e2bank1/e2vectors1/e2cliskip1/e2banked1=7),
  12 bus sends (memo x2, dispatch x7, flex8 x2, flex2 x1).
- consumed: BUS-UP + Q1 PRELIM+FORMAL + Q2 FORMAL + flex3-2 ROAD-KILL +
  garnish1-E2 + mL9 vehicle/PARTIAL + unionprice1/h3factprice1 + e2fold1 +
  tL5d pre/laypad/bytes/shipverdict + sfxprice1 + e1fold1 (E1-KILL) +
  flex8 cleanwipe1/cliskip1/tl5dunits1 + flex1 union1/union2.
- Q/A: 2 filed / 2 answered (PRELIM+FORMAL, PRELIM-skipped-FORMAL) / diff 0.
- acks: all triples sub-1s (bar PASS). alias-drain note: CALL+CHAINs arrived
  on r27-flex4 alias despite DRAIN-ACK single-send; drained, no delay.

## 5. SEEDS (R28)

- E2 BANKED leg: vehicle + bytes + price (~0.01-0.05%) + stack-caveats
  (same-fn E1/E2 interleave; ld+249 churn => stack-measured, never solo).
- union re-price input (mL9): union + E2 (+E1=0.0 KILLED) bytes all GREEN.
- batch-e2.sh = reusable byte-gate template (vectors+cliskip guards vendored).

## 6. VERDICT: BANK lane (bytes banked, 0 burns timing)

- bar: Q2 BYTES-SUFFICIENT met (bytes-GREEN + static price). no claim beyond bank.
- land: merge patcher + vehicle + batch + LANE + web-note + results/41.
  Qs + DROPs x7 via mailbox land.
- used/ignored: Q1-FORMAL used (live-verdict + churn rule). Q2 used (no-prescreen
  spend). flex3-2 used (bank framing). e1fold1 used (stack=union+E2). flex8 x3
  used (2 pre-burn fixes + VOID saga confirms guards). tL5d drops used
  (slot ETA + shipverdict criterion context). web-ccmp used (fold mech).
