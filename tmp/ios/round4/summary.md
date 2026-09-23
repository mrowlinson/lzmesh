# IOS-R4 summary

DUT==M38: IDENT 179/179, DIF 0. DUT = M38 `sim_m38` via simctl spawn on
7AF381E4 (iPhone 17 Pro, iOS 26.5); spare unused. Host = M38 `host_m38`.
161 decode (e05) + 18 encode (6 raw × e01/e05/e09). stderr silent, rc∈{0,10}.

- WATCH-29: 29/29 ACCEPT on DUT (H4-concordance; M35 refuses 29/29).
- M35-vs-M38 drift (host): exactly the 29 WATCH legs. Enc unchanged.
- OL 18/18 refuse both; CC accepts u=2,3,4,u=18 @31B; R19 accepts
  u=18,19,20 @45B; ENC goldens exact + sel-identical; roundtrips exact.
- FINDING 1: M35 c19 fail-open does NOT fire on CLI path (OL refuse).
- FINDING 2: u=18 pair cap-sensitive (refuse@70000, accept@walk); unique
  in 143-pin census; CLI-path pins, rig comparisons must exempt.
- Gaps: sim-only (no physical device); u32-fire unconfirmed; M36 rig
  out-of-wall; one void batch (r19 typo) fixed + re-run, TSVs clean.

Full per-leg table: IOS-R4.md §2. Got/err: legs/. Scores: work/*.tsv.
