# R24 land recompute log (every landed number re-derived first-hand)

lane r24-land, base lanes/lane-4 @add6cd20d. tools: tree cmp.py +
droprep1.py (base) + hunter recompute24.py (verbatim re-run) + battery.py.
work area NVME waves/r24-land/{recompute,tiers,logs}/ (committed: this log +
DIV-lines + land cmps + md5s + battery summaries + unit logs).

## tL5d ship arm (lanes/r24-tL5d, ab-pgoonly/ab-pgoonly bbase vs bnew n=35)

- cmp-pgoonly std: land == hunter BYTE-IDENTICAL (diff clean).
  8 SEP / 16 OV, 0 slower (grep 'slower' count 0), 0 suspect flags.
  flagship tL5d +8.2% SEP: 827.81 (801.28-833.33) -> 896.06 (842.89-924.56),
  margin 842.89-833.33 = 9.56. co-SEPs all opt-faster: tL1e +10.2 / tL5e
  +4.9 / tL9e +4.0 / tL9d +7.9 / mL1e +5.2 / mL5e +5.8 / mL9e +4.3.
- drop-1 (droprep1 both arms + cmp): IDENTICAL. 10 SEP / 14 OV + tL0e -1.2%
  SEPARATED(opt slower) (488.28 -> 482.63) = flagged limitation (R23 tL9d
  precedent: PGO-inherited, enc 3fec8aa3 identical both arms, std primary
  clean). drop-1 tL5d +8.8 SEP.
- pp (land, R24 apple anchor 1519.77 from matrix recompute): rel
  68.25/827.81 = +8.2pts / gap-share 68.25/1519.77 = +4.5pp.

## tL5d isolation + HOLD arms

- pgoiso std + drop-1: IDENTICAL x2. 0/24 + 0/24, 0 slower (B1P2 neutral
  under PGO, NO collide, bankable).
- code std + drop-1: IDENTICAL x2. 0/24 + 0/24, 0 slower. tL5d +2.4 OV
  (827.81 -> 847.46).
- stack std + drop-1: IDENTICAL x2. 4/20 + 10/14, 0 slower std. tL5d +6.3 OV
  std (825.08 [801.28-833.33] -> 877.19 [814.33-896.06], overlap 814<833)
  = HOLD (magnitude >= 5 but bands overlap; R23-mL9 precedent).

## tL5d laypad (layout-perturb gate, CFLAGS -falign 64, replay proven)

- laystd std + drop-1: IDENTICAL x2. 0/24 + 0/24, 0 slower (layout prizeless).
- laypgo std + drop-1: IDENTICAL x2. 12/12 + 14/10. flagship +8.6% SEP
  (825.08 -> 896.06, stronger than ship arm => robust, not layout luck).
  4 SEP-slower = zeros-enc floor quanta (-33.9/-48.8 x3, disclosed
  timer-quantum artifact, laypad-only; ship arm has 0 slower).
- addr shift 0x1150->0x16c0 in addr logs (first-hand read).
- tL5d total: 12/12 cmps IDENTICAL (6 std + 6 drop-1).

## mL9 (lanes/r24-mL9, warmed k=7, n=14)

- B1 V1 std + drop-1: IDENTICAL x2. 8/16 + 9/15. mL9e +3.1% SEP std
  (114.00 -> 117.54) / +3.2 drop-1 => RED (< 4.5). mL0e -1.4 OV std.
  tL0e -0.8 SEP drop-1 (flagged class). falsifier clean (+3.1/+3.2).
- B1b V0 std + drop-1: IDENTICAL x2. 10/14 + 10/14. mL9e +4.9% SEP std
  (113.53 -> 119.05) / +5.0 drop-1. mL0e -2.5% SEPARATED(opt slower)
  PRIMARY (404.53 -> 394.32) = VETO (values exact). diet term
  (117.54-119.05)/119.05 = -1.27% => -1.3 KILLED.
- pp: V0 rel +4.9pts / gap-share 5.52/295.51 = +1.9pp. V1 rel +3.1 /
  gap-share 3.54/295.51 = +1.2pp (NOTE: hunter LANE +0.8pp slips; moot,
  HOLD stands either way).
- mL9 total: 4/4 IDENTICAL.

## matrix (lanes/r24-matrix, n=70)

- recompute24.py verbatim re-run: VALUES-IDENTICAL (only cwd prefix in WARN
  lines differs). row-audit 20/20x168. 23 SEP / 1 OV (zL0d floor n=63/70).
- code leg tL9d: port 818.33 (769.23-836.12), apple 1543.21 => rel
  (818.33-728.86)/728.86 = +12.3% / gap-share 89.47/1543.21 = +5.8pp,
  SEP-faster, gap -52.8 -> -47.0.
- mL9e: port 111.51 (106.19-113.75), apple 295.51 => rel -0.9% /
  gap-share -0.3pp, median inside R23 band, overlap => RECONFIRM.
- PGO cmp re-run: IDENTICAL. 7 SEP / 17 OV, 0 slower (15th straight):
  tL1e +10.4 / tL5e +4.9 / tL9e +4.0 / tL5d +8.4 NEW (base hi 833.33 <
  opt lo 841.75, margin 8.42) / tL9d +8.4 / mL5e +5.2 / mL9e +4.2 NEW
  (sliver margin 114.35-114.16 = 0.19).
- PGO independent recompute (land shim): corroborates (same medians/bands;
  gap-conv -7.8 vs uplift +8.4 consistent: 827.81/897.67-1 = -7.78%).
- SHIP-CONFIRM: PGO bnew tL9d 894.46 (850.34-929.37) vs gate 902.53
  (850.34-924.56): median INSIDE (-8.07, rel -0.9%, gap-share -0.5pp),
  opt lo 850.34 == gate opt lo EXACTLY => CONFIRMED.
- DIV: 30 datalines (3/run x 10, run order) md5 5d68b09c BYTE-IDENTICAL R23.
- anchors (R24, land): tL5d 1519.77 / tL9d 1543.21 / mL9e 295.51 / mL5e 348.19.

## bytes (land-rerun on merged tree; PGO binary = shipped artifact)

- pins: enc 3fec8aa3274f901b1372be85936a77a2 / dec
  0dae2df417bd56d06dc30f94fa0ebd31 (tree == tip, zero src delta).
- PGO retrain x2 (T0 make-pgo, NVME PGODIRs): 166831923aec5c6c4eebef9d0d092c5a
  EXACT both == hunter local x2 == memo tip-T0 prefix (5 same-box runs).
  warn 1-known (profile-stale 1fn). Air e616e5bd box-differs (disclosed).
- PGO-IDENT land (std CLI vs PGO CLI, recipe from r24ab-pgoonly.sh): 24/24.
- units x2 (port_cli built FIRST): default 1076/6/6/0 rc0 + TRUE-scalar
  1076/6/6/0 rc0 (forced rebuild, 51 -DLZMESH_SCALAR cc-lines, non-VOID).
- smoke x2 vs Apple oracle: 1232/0 default + 1232/0 scalar.
- tiers (std-self + PGO-binary, NVME tiers/): HOLD/FRESH/FULL/d77 all 0 NEW
  (summaries land-*-summary.json; logs NVME waves/r24-land/logs/).
- -S (default -O2 objects, NVME scheck/): enc __text 234360 / insn 58590 /
  bl 1022 (== R23); dec __text 21928 / insn 5482 / bl 40 (== ship record).

## notes (all moot)

1. mL9 LANE V1 gap-share +0.8pp slips (land +1.2pp). HOLD stands.
2. laypgo 4 zeros-floor SEP-slower (disclosed quantum artifact, laypad-only).
3. tL5d prescreen raws lost (OUT-reuse footgun, owned; decision runs intact).
4. tL5d hb8-14 hand-labeled timestamps ~1h off (dispatcher triples authoritative).
