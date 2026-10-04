# STATUS-r24-land hb3 (C1-C4 committed; bytes near-done; d77 x2 running)

- commits: 8ba3b34bc matrix + db6ef52ee memo + 6a3e9a504 SHIP + a62501a3b dispatch.
- bytes land-rerun: units x4 1076/6/6/0 (std default+TRUE-scalar, PGO default+scalar) +
  smoke x4 1232/0 (std x2 + PGO x2, oracle) + tiers H/F/F x2 ALL PASS (3008/3008/12784 0 NEW std+PGO) +
  PGO retrain x2 EXACT + PGO-IDENT 24/24 + -S PASS.
- running: d77 std + d77 PGO only (~25min). then C5 record + C6 DONE + FF + export x2 + push + clone-verify + hygiene.
- footgun: make pgo-unit with absolute PGODIR fails on ./$t path (harness bug, binaries run direct rc0).
- Air: NONE held. inbox drained, answers/ re-checked (no late Q).
