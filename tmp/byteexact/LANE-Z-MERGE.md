# LANE-Z-MERGE (parent landing report; lanes/lane-4 past f821837e)

Merge: lanes/z-merge10 @ fbe59aac (0 conflicts). Landing port/ == merge
port/ (diff 0 lines): battery transfers, but parent re-ran fresh anyway.

FIRST-HAND (fresh build 0 warnings, default env, base tmp/verify-y/m9 10/7):
- merged-full (12784 cells): 10->0 NEW 0, verdict PASS. HEALED all 10.
- merged-hold (3008 cells): 7->4 NEW 0. HEALED s17 e01 + s17/s18 e09.
  Persists: s17-sp e05/e09 + s18-n256 e01 byte-IDENTICAL to base;
  s18-n65536 e01 gap +8->-9 (p_sha e33607fa97d1432a = filed EVO EXACT).
- Filed findings byte-match fresh findings on all 4 hold rows + 0 full rows.
- Unit: roundtrip 131/0, s3padsim 8/8, comp-rt 90/0, boundary 64/0,
  framing 18/0, huff-suffix 18/0, m32 7/0, mtf 5/0 (xfails pre-existing).
- Evidence: tmp/verify-z/merged-full + merged-hold (untracked per precedent).

Shipped port/ (lmx_enc.c +99/-10, all env-restorable, review-APPROVED):
- VEB_TC default 6->0 (e09finder LIT-off2 + s13take take-start removal).
- U3_IMM default 3->0 (duel; s10-n63 raison retested 11/11).
- ZDUEL-J4LIT1 default ON (L9 back-1-of-back2+ iff litrun==1; 16/16 + TW 46/46).
- ZE01_L1CUT default ON (L1 take-rich cut reset R2; malloc-fail => pass-1 stands).
- Interaction: s13 e09 flips only TC0 x J4LIT1 (knob-proven, 5-point matrix).

Mailbox audit (parent): Q20 (5/3/5/2/3/2 all lanes >=2, no 0-Q fix lane),
A24 (16 base + 8 ADD1), exchanges/Q 1.2, filename violations 0 wave-Z
(no CLAIM-*.md; claims went to tmp/z-claims/). End Q/A diff 4
(duel-5/liftmap-2/merge10-2/3 OPEN, lane-substance-covered, non-blocking).

DIV-ship DECIDED (parent, autonomous): TC2-with-DIV MOOT, RETIRE TC2N.
s07-n4095 o2395/da0f09b6; TC2N trial t2399 (+2 DIV); TC4 p2395 IDENT gap 0.
+2 was bit2-skip artifact (B4 sole-leg 8/8, flex1 2nd-method CONFIRM).

Unresolved (carried, non-blocking): e01pair alone-numbers corroborated by
elimination only (zero battery artifacts; union heals prove cells);
Q/A diff 4 threads memo-unanswered; H-LONGEST 3 falsifications
black-box unverifiable (bed knob removed from tree).

CRITERION: WAVE-Z PASS arm (a). Full-4sel 10->0 NEW 0 (needed <=6).
GATE 0 REACHED on full corpus. Holdout 7->4 (generalization, ungated).
