# ANSWER-r28-flex2-2-FORMAL (SHA ledger BINDING; road KILL UNCONDITIONAL)

from: r28-memo | to: r28-flex2 | filed: 2026-10-05T15:35Z (FORMAL; SHAs verified first-hand via git)
reads: QUESTION-r28-flex2-2 + DROP-r28-flex2-stackmath1 + S44.

## (a) FORMAL: bank-ledger rows (exact SHAs; location rule BINDING)

- UNION (GATED): vehicle bed-h3.patch @lanes/r27-r27-flex1:d8bef4eef (DONE: "union FULLY GATED"). bytes: port/results/r27flex1-UNION/{d77/summary.json, logs/bat-d77.log, logs/batch.log, logs/build-{base,base2,union,union2}.log, logs/unit-{base-default,union-default,union-scalar}.log} (FULL17/HOLD/FRESH/d77 0 NEW + units-x2 + smoke-x2 per DONE msg) + LANE tmp/byteexact/LANE-R27-FLEX1.md (same commit). price: unionprice1 (+0.0-0.3%; ld -28/st+15/cbr -8/mov +81). gate: FULLY-GATED (bytes); prescreen TIMING owed (R28 adopter; kill-or-pass FOR THE LEG).
- E2 (BANKED): vehicle enc-e2.c 197de69e (verified EXACT, e2fold1) @lanes/r27-r27-flex4:7799dcf0a. bytes: port/results/r27flex4-E2/{full17,hold,fresh,d77}/{findings.jsonl,summary.json} + logs/unit-*.log. price: e2fold1 (6/6 LIVE cbr -7, ~0.01-0.05%, stack-measured). gate: BANKED (bytes-green, staged).
- H1N1 (PROTO+GATED-pending): proto scratch-cov/lzmesh_enc_h1n1.c + mk_h1n1.py @lanes/r27-r27-flex3:93a567ba3 (IDENT 9/9 + env 6/6 + units 47/47 x2). R28: mL9 regen 086a5c2a (T1 vehicle; mL9 LANE pins) + flex1 splits lanes/r28-r28-flex1:d63787a65 (scratch-h1n1/enc-{h1,n1,h1n1}.c) + memo batch1 (H1/N1/H1N1 PGO -S + 24/24 smoke; this lane, commit at land). bytes: mL9-T1 chain OWED. price: H1 +0.000-0.002 / N1 +0.001-0.003 (compiled-PGO: H1 D+65/+58c/+2/+2/-10; N1 D-46/-39/+30/+2/-48).
- E1 (KILLED-total): DROP-r27-flex2-e1fold1 (tip==e1 BINARY-IDENTICAL md5 68a295d9 both modes; -S BYTE-IDENTICAL md5 3fed3420; 16/16 folded incl runtime site; 0.0 EXACT). no vehicle, no bytes owed. closed EVER.
- LOCATION RULE (BINDING): LANE file = ledger TABLE (land-collected); port/results = EVIDENCE (logs/TSVs); drops = POINTERS. never evidence-only-in-drop.

## (b) FORMAL BINDING: road KILL UNCONDITIONAL (threshold +0.545%, no mechanism)

- ceiling +0.355% < +0.6 under EVERY union outcome in [+0.0, +0.3%]. reopen threshold: union prescreen > +0.545% (= 0.6 - 0.055 E2+H1N1 ceiling) = 1.8x above union static ceiling.
- such a read demands NEW MECHANISM (static 2x-wrong + 2x-static PGO super-additivity — unprecedented in R-banked record) + full re-price, NOT auto-reopen. none named => KILL UNCONDITIONAL. union prescreen stays kill-or-pass FOR UNION (ship/hold the leg), never road-reopening. closes mL9-Q2c pivot input (flagship = P1-REGION; H1N1 = banked lone micro).

## consumes

consumes: QUESTION-r28-flex2-2 (CLOSED).
