# LANE-P11-PARENT (parent landing report, Tue Sep 29 2026)

## Wave verdict: PROGRESS, landed

P11 lands two independent encoder wins on the measured Apple-gap levels.
lane-4: 2ebb15d6 -> 94df9601 (FF, true merges, 0 conflicts) + this report.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP probe P11-A (126c1448, want+dispatch single-eval fusion): enc
  L1/L5/L9 +34..50% text/mixed SEP x6 cells both n, zeros-enc +51..100%.
- SHIP wins C1+C2 (c6ad8923 + 44e07923, clz closed-forms + dist_split
  unchecked twin + s2 hoist + fused u64 hash loads): enc L1/L5/L9
  +7..23% SEP x6 cells both n, 0 slower anywhere.
- SHIP sshwire (easy-ssh wiring, 0 port/ touches) + memo docs (2 HINT-P11).
- HOLD: memo bedded declines, W8 + span-fuse, merged-tree combined timing
  (follow-ups; per-lane SEP established, interaction unmeasured but both
  strictly-less-work + byte-identical — accepted).
- Combined enc uplift (multiplicative, same cells): L1/L5/L9 roughly
  +45..85% vs P10 tree. Apple gap narrows; re-measured by readme lane.

## Parent first-hand verification (all re-ran, Air venue)

- FULL (merged tree, Air, own oracle ship): base=91/new=91 ENC_DIFF,
  NEW=0 FIXED=0, full 11-field keys via cmp-batt.py on fresh data.
- HOLDOUT (Air): 3=3 NEW=0. FRESH 2000-2003 (Air): 9=9 NEW=0.
- Unit (Air, merged tree): default rc=0 1080 PASS, scalar rc=0 1080 PASS
  (xfail=2 x3 suites pre-existing; fail=0 everywhere).
- Builds: base+new, 0 warnings. Oracle smoke rc=0 11B.
- Timing: 8/8 cmp repros EXACT (probe 10 SEP x2, wins 6 SEP x2);
  verdict lines confirmed from committed TSVs.
- Union: port diff = enc.c 22 hunks (2 probe + 20 wins) + new test
  test_p11_sb_clz.c; tip commit evidence-only (0 src files).

## Infra notes

- P11 ran fully on the post-update Air (27.0.1/clang21, daemons frozen):
  re-profile, oracle gates, batteries, units, both timing slots.
- No mailbox traffic all wave (0 p11 QUESTIONs; nothing abandoned).
- Merge documented scalar-unit env artifact honestly (1071 stale-object
  run caught + redone to 1080/0); parent scalar independently green.

## Next: readme refresh (policy) -> push -> P12

- port/README ## Performance now stale (P10 medians); readme lane
  re-measures merged-tree medians on Air before push (Apple TSVs reused
  only if venue-identical + disclosed).
- P12 queued: W8 + span-fuse follow-ups, HINT-P11-STORES D5 + PARSE-NEON
  mining (memo committed), merged combined timing. Standing: Air-max,
  beat-Apple, never stop.
