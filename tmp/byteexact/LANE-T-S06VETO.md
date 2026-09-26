# LANE-T-S06VETO (wave-T F1: b421b032 s06 MX-shadow veto re-verify onto 2563d62b). verdict: 1 flip lane-SAME NEW 0 SHIP (full 50->49, hold 13=13).

branch lanes/t-s06veto @ 2563d62b + cherry-pick b421b032 (verbatim, clean, 2 files 85+/10-).
cells: s06-n60-period e01 (FIXED, predicted). NOT s06 e09 pair, NOT s00 twins (Q-filed, memo-owned).

## 0. score

- FULL-4sel 12784 cells: 50->49 NEW 0. sole FIXED = s06-n60-period/0xe01/ENC (base o46/p45 o_sha 06630a5dd97c4ded p_sha 19807b6c1af10e60). vector absent from run vectors/ = all 5 checks pass.
- HOLDOUT (seeds 17-20): 13=13 NEW 0.
- EVO: lane-SAME (identical flip as b421b032's 77->76 s06-e01; veto L1-only, zero interaction with F3/V2/U9 tip state). s16-e09 mid-run scare = artifact of counting findings.jsonl before battery exit (final 49 incl both s16 DIVs, pins re-verified direct: oracle 3292 det-2/2, both ports 3291 identical).
- build 0 warnings (grep -ci warn = 0 on forced recompile). unit: 0 FAIL (XFAILs only; b421b032-era s3padsim s12-e05 pre-existing fail now PASS 2/2 on tip).

## 1. mechanism (carried, no edits)

- u18_want L1 veto: MX newest-holder@p 6B-non-verifying (S2-D3-stop mirror) => return 0. fwd decl + lzmesh_u1_mx_shadowed + call site.
- u37 reclaim: u37_owned bypass for exact-p18 2+period MX-shadowed@p (L1-only, build+want). vetoed periodics fall to u37 GEN = oracle M@16/T@17.
- unit test_m21_shapep_suf: p31/e01 take-point delta CLOSED (72/72 byte-ident; litc param).
- H-COMBO read-path gate NOT carried (b421b032 reverted it; ANSWER-round-f2-3: keep reverted until BED-MEMB lands).

## 2. mailbox (quota: 2 Qs filed)

- Q-t-s06veto-1 (s06 e09 pair: alphabet-64K +2-long, sparse-256K -3-short; oracle e09 behavior + boundary + beds). UNANSWERED at commit.
- Q-t-s06veto-2 (s00-n4096-alphabet e05 3792/3792 3-byte DIV firstdiv@1911 o45/p05; stream locus + boundary + pokes). UNANSWERED at commit.
- consumed: A-round-f2-1/2/3 (read; f2-3's keep-reverted verdict justifies veto-only carry, no H-COMBO). no same-wave answer to own Qs at commit (answers/ rechecked <=15min + pre-commit).
- PARTIAL-t-s06veto touched; no CLAIM (single-shot verify lane).

## 3. beds/probes (lane-side, worktree tmp)

- determinism: oracle s16-n9999-e09 3292B sha 17fd8ddb80b051a6 2/2; base port == veto port 3291B sha 0ddadbad84e45341 (s16 still DIV, out of scope).
- s00-e05 firstdiv: tmp/wt-t-s06veto/tmp/t-s06veto/t-s06veto-{o,p}.bin (3792B, div@1911, 3 div bytes).
- run dirs: tmp/wt-t-s06veto/tmp/t-s06veto-full (49 findings, summary 12784 cells) + t-s06veto-hold (13=13).
