# LANE-T-CONSUME (wave-T F2 consume, 2026-09-25). r0-win peek-store skip iff dist>19. SHIP.

branch lanes/t-consume @ tmp/wt-t-consume. base 2563d62b (full 50, holdout 13). style: caveman.

## 0. score

- full-4sel 12784 (seeds 0-16): 50 -> 41, FIXED exactly 9 (s00-n262144-sp, s00-n65536-al, s02-n65537-sp, s04-n65535-sp, s06-n262144-sp, s10-n100000-al, s11-n65537-al, s12-n262144-sp, s16-n65535-sp, all e09), NEW 0. All ENC_DIFF, 448.9s.
- holdout seeds 17-20 (3008): 13 -> 10, FIXED 3 (s18-n262144-sp, s19-n100000-sp, s20-n65537-sp e09, unseen-seed sparse analogs), NEW 0, EVO 0. 99.0s.
- EVO 2, both non-regressing lane-SAME: s01-n65535-al e09 CONV (same-len 19803, fdiv 2203->4844, nd 989->506) + s06-n65536-al e09 lateral (tokc 2688->2687, nd 19695->18540, framing same-pos; @372 port-older shape out of rule scope).
- knob-off (LZMESH_TC_PEEKREP=0): 9/9 DIFF repro, p_sha == base-50 bytes.
- F1-4 (t-e09res) / pads / e01 / s08 / s07-Q7 guards: unmoved (predicate-disjoint).

## 1. consume record (answers -> action)

- A-lane-4-6-ADD1 (M2T MRU-dist SHIP): CONSUMED-AS-FALSIFIED for s10-2426 (founding datum). Pox bed (lane-side, black-box): KP kill-19801 -> IDENT (d64 both); KO kill-19743 -> oracle l8 d113 (NOT d6: d6 never visible); KM -> IDENT. Single-slot newer-wins + oracle-holds-older => 19801 never entered oracle table. STORE-side div, no tie locus exists. MRU = correlation, not mechanism, for this row. Remaining 7 direct rows left to memo Q1.
- A-lane-4-7 (Q7 CLASS): corroborated (port-holds-newer shape) + HEALED 1 Q7 pair (s02-sp MIDDLE-entry: whole cell IDENT via r0-win-peek cascade) + s10 (Q6-tie-that-is-CLASS-shape). s08/s07 Q7 pairs persist (other CONDs, no interaction).
- A-F1-1 (s06 parse-div @165455): HEALED whole cell (s06-n262144-sp e09 IDENT). Decline-rule cell fixed via store change (d82 never visible under rule).
- A-F1-2(b) d1 rule: MOOT on tip (s09-blk5 port tokc=1: zero takes, nothing to decline; premise "port takes BOTH" does not hold on tip).
- A-round-f2-1/2/3 (e01 window): NOT applied (H-COMBO v2 read-path reverted at tip; f2-3 says keep reverted until BED-MEMB; no locus).
- A-t-e05res-1/2, A-t-e09res-1/2, A-t-s06veto-1/2, A-F1-1/2, A-lane-4-6: READ; none other apply (owned: F1-cap/U9-h2/V2-walk/pads/veto mechanisms).
- Q1 (Q6 DUEL-vs-SHADOW per-row census) + Q2 (s10-19801 transplant) filed; no memo reply at commit. s10 resolved lane-side (SHADOW). s06-@372 lane bed: KO -> ds IDENT + takes IDENT 365..390 (d17-fall, m reshaped, duel-leaning but confounded); KP full-input -> framing div persists (B1 prefix-IDENT does not transfer). Memo Q1 still wanted for rows 2-8.

## 2. fix (port/src/lzmesh_enc.c, +20/-3, 1 condition + 1 knob)

- Port-side root cause (I5SLOT trace, wall-clean): port's s10-d6-src 19801 = T4 n1-peek MSTART direct-store on r0-win at P=19800 (T4PEEK cur=7@293 r0=6@307 h=10@58; T4TAKE chw=1 cisrep=1). Oracle skipped it (never-stored proof above). T4 LANE beds: Q5 REP-m queued 4/4, gap0 MISS 10/10 prevREP (REP-m not immediate) vs Q5 NEW-m immediate 183/183.
- Rule: skip the F3 peek-store on r0-win (chal_win && cis_rep) iff cdist>19 (M3-window top). h-win (NEW) keeps store. REP-m still rides T4 queue (pmok) in both arms. L9-only by gate (e05/e01 byte-identical by construction).
- Narrowing (first-hand): blanket r0-win skip gave FIXED 9 NEW 1 (s05-n129-al e09: skipped peek@13 len2/d5 cascaded via cur@15 read -> span3SKIPD(19) + floods; m27 d8->d11). Bisect: len-gate-only keeps s05 but loses s02-sp; td-gate-only keeps BOTH (s02's healing skip is len2-FAR; s05's needed store is len2-NEAR d5). Len does NOT discriminate; distance does. Ship = td>19 only.
- Follow-up for memo: 19|20 edge ladder (synth r0-win peeks at td 17..22, predict store<=19/skip>=20) + rows 2-8 DUEL-vs-SHADOW (Q1).

## 3. beds (own, first-hand; wall-legal: enc-only + takedec + input bytes + port traces)

- tip probe (tmp/tconsume_probe.py): 6 cells, base shas reproduced; s10 = EXACTLY 1 take-div (2982/5940/3240 takes); s09-blk5 tip tokc=1 (take-poverty); s05 tip zero-takes all blocks.
- s10 pox (tmp/tconsume_pox.py): BASE/KO/KP/KM take-reads (above).
- s06-@372 pox stock (tmp/tconsume_372.py): KO/KP (above).
- s05-n129 NEW drill (tmp/tconsume_new.py + I5SLOT on/off diff): cascade root = peek@13 skip -> cur@15 -> span3SKIPD(19).
- pins (tmp/tconsume_pins.py + inline): 9/9 IDENT + s05 IDENT + F1-4/pads/e01 guards unmoved; knob-off 9/9 revert.
- s06-64k EVO drill (tmp/tconsume_evo.py): framing same-pos lateral both arms.

## 4. gates

- build 0 warn; unit roundtrip 131/0 + s3padsim 2/2.
- full 50->41 NEW 0 (tmp/tc-full); holdout 13->10 NEW 0 EVO 0 (tmp/tc-hold). default env.
- knob-off 9/9 DIFF repro, p_sha == base-50 bytes (REVERT-OK 9/9).
- evidence in worktree tmp/ (tconsume_*.py, tc-full/, tc-hold/, traces, s10.bin/s05n129.bin inputs).

## 5. repro

git worktree list # tmp/wt-t-consume lanes/t-consume
make -C tmp/wt-t-consume/port -j4 # 0 warnings
python3 tmp/wt-t-consume/tmp/tconsume_pins.py # pins (default env)
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-t-consume/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full # 41 = 50-9 NEW 0
holdout: same --seeds 4 --seed-offset 17 # 10 = 13-3 NEW 0 EVO 0
knob-off: LZMESH_TC_PEEKREP=0 # 9/9 revert to base bytes
