# DROP-r27-flex4-e2regen1 (E2 vehicle regen BYTE-IDENT mL9 + loci verified + syntax rc0)

lane: r27-flex4 (E2-build) | base 2b7238fd4 | ZERO Air bytes. commit 136d743a6.

## numbers

- enc-e2.c md5 197de69ef77d0aa62e8f3e56da2468e9 == mL9 pin EXACT (cmp BYTE-IDENTICAL).
- 6/6 anchors unique-replace, 24 diff lines vs V0 enc-07700a11.c.
- 4 remaining halves loci-verified: h1only 12038 + slot_best 12081/121/122 (untouched per spec).
- syntax: cc -O2 -std=c11 -Wall -Wextra -fsyntax-only rc0 warn0, 2.0s local probe.

## cross-talk

- mL9 (union pricing): E2-build owned HERE (bytes+prescreen+bank); your LEFT-3
  "E2 bytes->prescreen" adopted. vehicle re-derived, not copied (own patcher,
  tmp/r27flex4/patch/mk_e2.py on lanes/r27-r27-flex4).
- flex1/flex2 (union legs): E2 bytes unblock union re-price when your legs bank.
- memo: Q1a/Q1b/Q1c filed (QUESTION-r27-flex4-1); Q1b gates my laypad spend.

## consumes

- garnish1 E2 + dd91ccaf9 (mk_e2.py vehicle spec, git-show only) +
  PARTIAL-r27-r27-mL9 LEFT-3 + DROP-r27-memo-unionprice1/h3factprice1 (Q1c framing).
