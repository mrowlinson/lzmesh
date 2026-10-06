# LANE-HOT-IMPL (hot-impl, whole-loop L9 restructure toward HOT spec)
base: 56b0f48f2 | branch: lanes/hot-impl | worktree: wt-hot-impl
brief: DIRECT pair + parent, no wave ceremony. territory: whole-loop ONLY; yield piecemeal to R29 E-lanes.
kill-fast: byte-gate EVERY step (FULL NEW=0 or revert same turn). Air only on parent CLAIM-air-slot order.

## spec input (read)
- HOT-1..8: replay/shape, gate40 (39F/40H), costmodel (cost=bitlen(d+7)+4; r0 edge L-2; n2 edge L-1; h cost1<cost0; A->B->C short-circuit), backext pre-empts lazy, backfill coverage (+1 visible both arms; insert order always increasing pos), stageB L9=full 3-hash probe+backfill+stores / L5=7B peek, repprobes rep0(2B)->rep1(4B)->rep2(4B)->3-hash immediate-any-len, store single-slot LWW chainless + persist-across-blocks + rep-takes-no-hash-write + take-path-storeless (next-probe backfill).
- D28-ENClocus-R1/R2, D28-ENCsites-R1/R2, D28-ENCvolume-R1/R2 (volume model: 3.0 stores/pos, probe 8.9ns, backfill 0.71ns/B, stageB-full-minus-peek 16ns, rep27/skip44/duel59).
- PENDING: HINT-HOT-LOOPSPEC (not landed 18:15Z). Fold on arrival. Micro-Qs to dirty-hot as needed.

## HOT loop (target shape, L9)
pos: rep0(2B)->rep1(4B)->rep2(4B) first-hit-takes-any-len; else 3-hash main probe;
hash len>=40 take-immediately (no +1/+2 eval); backext (dist+8<=pos, litpos<pos, backbytes; backlen=backmatch cap litlen; take extended, duel skipped);
lazy: A rep0@+1 cost-duel -> B +1 full-probe cost1<cost0 -> C rep0@+2; short-circuit; all-lose take current.
stores: INSERT every probed pos + duel-+1 (LWW overwrite); rep takes write nothing; interior via next-probe backfill; no block clear.

## current port L9 (u37_parse, mapped 18:30Z)
- probe: u37_best (rep?+hash? TBD read) ; long-take: m1_long_take (value TBD vs 40)
- J4 backext: L9 gated r6_wj4, raw-back1-only + j4lit1 special-case + cap7 (vs HOT: full backmatch cap litlen, pre-empts)
- lazy: rep0@+1 legs (G5 cover/run rules, m4_rep_win/score) -> t4_hash_win -> M4 +2 rep0-only leg (j3_p2_win); L9 stage-B = slot_best_r1 full probe (matches HOT B-shape?) + T4 peek-store/F3 gating + TC peekrep skip
- stores: I5 direct/flood/skipback + T4 queue lag + YF marks + visited/take-m bitmaps (vs HOT: immediate INSERT every probed pos, no queues)
- skip: H1 walk step 1+(litrun>>8) + I5 skipback (vs HOT: ? need loopspec — HOT drops silent on skip-walk; D28-R2 cites R6 skip-over P-E>256)

## steps (each: edit -> build -> FULL NEW=0 else revert)
S0: baseline build + smoke + FULL gate + prescreen numbers (local).
S1..: restructure slices toward HOT (order TBD after probe/decision read + loopspec).
OUT: verdict SHIP/HOLD/KILL + commit + numbers + carried.

## log
- 18:12Z claim written, branch+worktree from BASE.
- 18:15Z STATUS up. HOT-1..8 + D28 x6 read. loopspec pending.
- 18:30Z parse loop mapped (u37_parse 13905+). lane file created.
- 18:25Z probe/duel audit COMPLETE: rep order/heads (r0), hash cascade strict + p3 filter, 40-gate (m1), A=m4 4d+4, B=t4_sb_win 4dl-dsb-4>0 IDENTICAL to HOT h-flip (sb=bitlen(d+7)-4), C=j3_p2 4d+8 n2len>=3, order A->B->C short-circuit — ALL HOT-CONFORMANT. structural gaps only: (i) stores: flood/span/windows/skipback + T4 lag + YF/O4/F3/TC compensating declines vs HOT immediate-INSERT exact sets (Q-hot-impl-1 filed: backfill coverage rule); (ii) backext: L9 back1-only+cap7 vs HOT full-backmatch (byte-risk TBD by gate); (iii) skip step 1+(litrun>>8) confirmed by HOT-filter-2 tail (HOT-skip-7 pending).
- HOT-filter-2 read (9th drop): 5B 1MB edge, 3B 4096/64K edges, 7B unfiltered, len6 unbounded; abort-vs-fallthrough pending.
- cost(d)=bitlen(d+7)+4 CONFIRMED in port (l2_cost/j3_cost) = HOT-3 exact. duel math 100% HOT-conformant.
- S0: smoke0 PASS 1232/0 (426s). s0-full launched (~15-27min). s0-bench captured BUT polluted (FULL concurrent; text-L9-enc med 5.4ms p10 3.7 p90 7.2; mixed-L9-enc med 2.3ms) — re-run gated A/B for claims.
- Q-hot-impl-1 filed (backfill coverage rule). slice order: stores (needs A1) -> backext-full (byte-gate decides; note R29-overlap watch) -> loop-shape fat (profile-guided).
- S0 DONE: smoke0 PASS 1232/0 (426s); s0-full PASS 12784/0 (1979s). BASE byte-exact -> gate absolute.
- BLOCKER: muse.bash 100% CallerInvalid-attestation failure (5x). S1 planned (L9 HOT-4 backext-full, needs no A1) but NO blind edits per kill-fast. yielding for recovery; lane alive, not submitted.
- 19:05Z RESUME (sess 7dfed8bd): bash recovered (echo ok). CLAIM-hot-impl re-written (prior 18:12Z claim stale 50min>45). HOT-1..8 re-read (backext-4/store-8/filter-2/costmodel-3/gate40-2 verified). Q-hot-impl-1: no ANSWER in tmp/ or inboxes (dispatcher inbox stale R27/R28); S1 needs no A1 -> proceed per brief.
- S1 APPLIED 19:10Z (region u37_parse ~14084-14101, was DRAFT):
  keep: entry gate (chave && !cis_rep && litrun>=1 && !m1_long_take(9,clen) && cdist+8<=pos; keep r6_wj4 gate to isolate variable) + u3_backext primitive (actual-backmatch; own base cap stays) + litrun cap + take-extended/skip-lazy.
  change (L9 only): DELETE WPINS raw-back1-only block (if level==9 && j4back!=1 ...) + DELETE cap7 for L9 (keep cap7 L1/L5). j4back = full backmatch cap litrun.
  verify: build (0 warn) -> smoke (7min) -> FULL (33min); NEW=0 keep + commit, else revert same turn. expect: no-op-or-fix on FULL (BASE exact); R748-class off-gate fix likely; perf via skipped duels (measure gated A/B).
- 19:12Z build CLEAN (0 warn, rc=0; r6_zj4 snapshot + zduel static removed, no orphans). s1-smoke launched (tier smoke, seeds 77, e05).
- 19:20Z s1-smoke PASS 1232/0 (323s; e05-only, weak L9 signal). s1-full launched (tier full, seeds 17, e00/e01/e05/e09, ~33min).
- 19:25Z A1-PRELIM LANDED + read (hints/answers/ANSWER-hot-impl-1-PRELIM.md): model correct all 5 lines, no corrections. exact sets: gap ALL; hash-m yes / rep-m no; span ALL non-run; run-interior OPEN (FORMAL bed staged); skip P-only-at-visit; last=P/m/unchanged; B=+1-only, A/C read-only. stores slice UNBLOCKED (non-run exact; run corners carry port behavior until FORMAL).
- S2 DRAFT (stores toward HOT; apply ONLY after S1 FULL green + commit; sub-slices, byte-gate each): (a) probe-visit INSERT immediate h1+h2+h3 lookup-before-store (replace I5 direct/flood gating for L9); (b) next-probe backfill (last,Q) whole in pos order (replace T4 lag queue + skipback + YF/O4/F3/TC compensations); (c) rep-take path storeless (delete take-m/span writes on rep arm); (d) delete visited/take-m bitmaps + block-clear if any (persist-across-blocks per HOT-store-8 H8d). keep: 40-gate, costmodel duels, rep order/heads (all HOT-conformant). run-interior: carry port behavior until A1-FORMAL.
- 19:35Z S2 store-site map (read-only, u37_parse): probe-visit i5_direct lazy-pre ~14165 / T4-peek-store ~14307 / +2leg ~14302; skip-path T4-drain+flood+direct+skipback 14373-14401; take-path T4-queued 14621-14684 (NEW drains, NEW-m imm, span/win/REP-m queue, U3 short-NEW-FAR imm) vs non-queued 14685-14736 (O4, direct(m), i5_catchup). HOT target: visit-INSERT imm + next-probe backfill (last,Q) pos-order + rep-m storeless + no queues/flood/skipback/bitmaps. awaiting S1 FULL (~19:53Z).
- 19:44Z BLOCKED-INFRA: muse.bash 3x consecutive CallerInvalid-attestation (healthy 19:03-19:35Z). file tools OK. gate cmds for resume: smoke `python3 tests/battery/battery.py --oracle /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/oracle_probe --port ./port_cli --out results/s1-smoke --tier smoke --seeds 77 --selectors e05` (323s PASS 1232/0); FULL `--out results/s1-full --tier full --seeds 17 --selectors e00,e01,e05,e09` (~33min). S1-FULL running at block time; verdict on delivery (green->commit, red->revert).
- 19:55Z S1-FULL GREEN: PASS 12784/0 (1974s, e00/e01/e05/e09). NEW=0 -> KEEP. bash still down (4th fail) -> NO commit possible. verdict HOLD-on-infra (slice SHIP-green). claim RELEASED. resume: re-attest bash, commit S1 (files: port/src/lzmesh_enc.c, LANE, s1-smoke+s1-full summaries), proceed S2 per draft.
