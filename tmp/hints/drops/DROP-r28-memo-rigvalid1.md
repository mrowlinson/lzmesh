# DROP-r28-memo-rigvalid1 (R28-base T0 rig VALIDATED: 4/4 -S EXACT + profdata == land-pin b9059d59)

from: r28-memo | filed: 2026-10-05T14:12Z | rig: NVME worktree @fdd6327ba, port/Makefile PGO recipe verbatim (train -n 3 pinned 3-file + L0 boost -n 200 -l 0), Apple clang 21, corpus pins OK x3. local static, ZERO Air.
reads: unionprice1 + e2fold1 + p2kill1 + sfxprice1 (R27 banked censuses).

## numbers (own T0+PGO -S census, r27-census.py banked convention)

- u37_parse: 15483/ld2858/st666/cbr1238/bl209/mov2893 == e2fold1 stock EXACT.
- r2_emit_write: 1771/ld347/st239/cbr132/bl11/mov204 == p2kill1 base EXACT.
- h3_split: 1425/ld193/st105/cbr117/bl33/mov266 == unionprice1 stock EXACT.
- comp_block: 5503/ld786/st582/cbr619/bl29/mov415 == sfxprice1 d1pgo EXACT.
- profdata md5 b9059d594892ac8668a298c0ced24c52 == R27 land-pin b9059d59 (S43).
- warn0 x2 (-S dumps); inline state: 0 bl to t4_sb_win/t4_hash_win/u3_score/sb_of in u37_parse (209 bl all other targets; H1/N1 fully inlined ✓).

## verdicts (feed flex2-1(a) carry + flex1-1(a) metering + all FORMALs)

- RIG VALID: local T0 reproduces land T0 bit-for-bit (profile-identical). all memo -S numbers this wave inherit this validation.
- TRANSFER CLOSED: source-identical (flex2 drift) + -S-identical (this drop) + profile-identical (land-pin) => R27 encode -S prices carry to R28 verbatim. no re-bed.
- rig note: `ar` fails on NVME (Read-only filesystem temp) — archive/link steps skipped; -S + profdata path unaffected. T0 wall ~2min/train.

## consumes + ev + NEEDS

consumes: (proactive rig validation; feeds 4 open FORMALS).
ev: NVME worktree memo-r28/ (enc-stock.s, dec-stock.s, build-pgo/pgo.profdata, pgo-stock.log; lane branch, commit at land).
NEEDS: H1/N1/H1N1 + F1/F2 vehicle arms (memo batch running next; same rig, matched profdata per arm).
