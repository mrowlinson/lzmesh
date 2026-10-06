# LANE-HOT-IMPL2 (hot-impl2, ADOPT successor of hot-impl)
base: 56b0f48f2 | branch: lanes/hot-impl | worktree: wt-hot-impl
adopt: hot-impl died on bash CallerInvalid infra; S1 FULL GREEN 12784/0 uncommitted. adopted CLAIM 20:27Z (CLAIM-hot-impl RELEASED by pred).
kill-fast: byte-gate EVERY step (FULL NEW=0 or revert same turn). territory: whole-loop L9 ONLY.

## spec input (read)
- LANE-HOT-IMPL (pred, full) + STATUS-hot-impl FINAL + QUESTION-hot-impl-1.
- TODO-read: ANSWER-hot-impl-1-PRELIM + ANSWER-hot-impl-1-FORMAL (landed 15:33 local), HOT drops (backext-4/store-8/filter-2/costmodel-3/gate40-2/stageB-6/repprobes-7/skip-7/brun-9/backfill-5), HINT-HOT-LOOPSPEC (pending at adopt; check arrival).

## stage table
| stage | change | build | smoke | FULL | verdict |
| S0 | baseline (pred) | clean | smoke0 1232/0 | s0-full 12784/0 | GREEN base |
| S1 | L9 HOT-backext-4 full: del WPINS raw-back1-only + ZDUEL-j4lit1 + cap7-for-L9; j4back=full backmatch cap litrun (L1/L5 keep cap7) | clean 0 warn | s1-smoke 1232/0 (323s, pred) + s1-smoke2 1232/0 (175s, re-run) | s1-full 12784/0 (1974s, pred) | GREEN, NEW=0 KEEP |
| S2a | L9 T4-peek-store DELETE (+1 never stored, A1-FORMAL Q4; T4/TC/F3-gating + 2 statics + 2 snapshots dead) | clean 0 warn | s2a-smoke e09 1232/0 (127s) + s2a-smoke2 1232/0 (56s, hot3 re-run) | s2a-full 12784/78 FAIL (1594s) | RED -> REVERTED (kill-fast) |
| S2b | L9 gap backfill (last,Q) after reads + last-tracking, full-3tier+marks | clean 0 warn | s2b-smoke e09 1232/0 + triage78 0/78 + Q4-bed pin MATCH | s2b-full 12784/5 FAIL (600s, all e09 alphabet) | RED -> re-shaped (elision) |
| S2b+ | RUN rule (A-3: d1 take len>=3 hash/rep -> last=end; len-2 d1 NORMAL) + off1-guard (skip-if-newer/tier) | - | 5-vec: run 0/5, len2temp 0/5, off1 0/5 (all still red) | - | folded into S2bf (mechanism: elision, not runs/clobber) |
| S2bf | SHIPPED S2b: h1/h2-backfill off1 + last-tracking + run-rule, NO h3, NO marks (h3+marks deferred pending emit-elision Q-5/VETOFIX). Modes: 0=off(S1) 1=ship 2=TEMP-full3+marks 3=TEMP-h12+marks | clean 0 warn | s2bf-smoke e09 1232/0 + 5-vec 5/5 + triage78 0/78 | s2bf-full 12784/0 PASS (514s) | GREEN, NEW=0 KEEP (commit pending bash recovery) |
| S2c1 | T4-lag-queue DELETE (L9): queued-arm -> immediate (LAG=0 hardwired); remove t4q/append/3 drains; U3-imm gate-decides | - | - | - | after S2bf commit |
| S2c2 | FLOOD->FLOOD3 (h3-only variant) + SKIPBACK DELETE (h1/h2-only, safe) | - | - | - | after S2c1 green |
| S2c3 | SPAN->SPAN3 (h3-only, rules unchanged) + CATCHUP-h2-WINDOWS DELETE | - | - | - | after S2c2 green (= S-COMPLETE parse: h12 backfill-pure, h3 legacy-verdicts) |
| S2d | Bitmaps (i5v/i5m/i5ts/ysp/f3arr) delete (needs own bed per PRE-1d — Q when there). PEEK/O4/F3/TC KEEP (A-2/A-4 required). Post-elision: h3-backfill + i5v-marks-all (mode-2 green predicted) | - | - | - | after S2c3 + elision handoff |
| S2d | (queued) visited/take-m bitmap + block-clear delete (persist-across-blocks; needs own bed per PRE-duet-enc-1 — ask when there) | - | - | - | after S2c |

## S2 draft (from pred + A1-PRELIM exact sets; FORMAL folds run-interior)
(a) probe-visit INSERT immediate h1+h2+h3 lookup-before-store (replace I5 direct/flood gating for L9)
(b) next-probe backfill (last,Q) whole in pos order (replace T4 lag queue + skipback + YF/O4/F3/TC compensations)
(c) rep-take path storeless (delete take-m/span writes on rep arm)
(d) delete visited/take-m bitmaps + block-clear if any (persist-across-blocks per HOT-store-8 H8d)
keep: 40-gate, costmodel duels, rep order/heads (all HOT-conformant).
store sites (u37_parse): probe-visit i5_direct lazy-pre ~14165 / T4-peek-store ~14307 / +2leg ~14302; skip-path T4-drain+flood+direct+skipback 14373-14401; take-path T4-queued 14621-14684 vs non-queued 14685-14736.

## log
- 20:27Z adopt: claim written. S1 diff verified vs base (L9-only, WPINS+ZDUEL+cap7 deletion as specced). summaries: s1-smoke 1232/0, s1-full 12784/0.
- 20:3xZ rebuild clean 0 warn; s1-smoke2 re-run PASS 1232/0 (175s). S1 CONFIRMED GREEN, committed 4ab2aa5ee (code + S0/S1 evidence + lane files).
- A1-FORMAL read (SUPERSEDES PRELIM): Q1a gap-ALL; Q1b hash-m YES/rep-m NO/flip-+1 NO-at-duel (B READ-ONLY, store-8 line 34/42 refuted); Q1c non-run ALL / run span {} + last->end; Q1d last rules; Q2 stride 1+(litrun>>8) (port line ~14330 MATCHES); Q3 run={}; Q4 B/A/C all read-only. H10 side: hash-d1 take does NOT set rep0=1 (port recents_push DOES push d1 -> CARRY, no perf value, no slice).
- S2a applied: L9 T4-peek-store deleted (block + f3_pp + r6_t4peek/r6_tcpr + 2 statics). build clean 0 warn. s2a-smoke e09 1232/0 (127s). s2a-full RUNNING (~33min).
- S2b queued: M4 +2leg +1 direct delete (take-path span covers +1; span-rule conditionals may keep it -> gate decides). S2c: rep-m pm-queue delete (flood-only cover after; may need backfill first -> gate decides, order may flip).
- hot3 adopt (~15:30Z): CLAIM-duet-writer-hot. S2a WIP found: s2a-smoke GREEN but s2a-full RED 78 ENC_DIFF (all e09, seeds 0-16 wide, textlike+alphabet; smoke patterns run/random blind to it).
- hot3 bisect (own triage78.py on saved vectors, TEMP arm-gated restore, reverted after): full-restore 0/78 (delete = sole cause); LAG=0 74/78 (lag NOT mechanism); cur-win-only 21/78; chal-win-only 76/78. => cur-win-+1 load-bearing ~57/78, chal-win-+1 in rest.
- A-writer-hot-1 (viewer): s00-n128 first-div P=105 cur-win; oracle d15 sources 90 = duel-89's +1 (take-interior, pending-backfill); ablation: peek path SOLE writer. VERDICT cur-win peek-stores +1 (off1); +1win MSTART; +2win omit. S1 firing rule IS oracle behavior. LOOPSPEC-S7 tension filed (scope "no duel-time +1 stores" to +1-win).
- hot3 analysis: A-1 + H5a/H5e PROVE +1 present before next probe's read on cur-win path. Bytes-equivalent timings: duel-end store (S1) vs take-commit span vs probe-entry backfill-before-reads. FORMAL's reads-first+backfill-after is bytes-refuted (predicts exactly the 78). S2b plan: probe-entry backfill (last,Q) BEFORE reads + KEEP peek path (A-1), then lag/skipback deletes; peek-path re-delete = S2c-contingent on viewer Q-4.
- S2a REVERTED (kill-fast, enc.c -> S1 identical): post-revert narrow GREEN triage78 0/78 + s1r-smoke e09 1232/0 (27.9s). FULL re-gate queued for Air (VIP-002 local-FULL ban; BATCH-READY-hot stages it).
- A-2: LOOPSPEC POSTED (quiz HINT-HOT-LOOPSPEC.md, 242 lines, read); S2-pairing CORRECTED (backfill-after-reads fixes ZERO of 57 cur-win sites; duel-time +1 REQUIRED: cur-win off1 / +1win MSTART / +2win omit / far-rep skip; backfill never re-stores duel-+1s). FORMAL Q4 scoped to +1-win.
- VIP-003: VENUE=LOCAL (Air cancelled); FULL anytime locally; S2b+ locally with FULL at stage ends. VERIFY-6a870c51c GREEN (revert commit, wall clean). Oracle-gate-local 24/24 PASS (gate).
- S2b CODED (reads-first backfill-after-reads + last-tracking + peek/+2leg advance + take-commit; env LZMESH_HOT_BF): build clean 0 warn; narrow GREEN triage78 0/78 + s2b-smoke e09 1232/0 (37s). s2b-full LAUNCHED (binary: no-run-rule).
- A-3: RUN <=> take dist==1 (len>=3 proven; len-2 NORMAL until bedded); rule last=end + store nothing. A-4: duel-time store REQUIRED (Q4-interior 16/16 refutes backfill-before-reads); S2c-peek-delete DEAD; allowed = shift +1 duel-end->take-commit (singleton, same modes). BED-q4-interior-s1.bin PINNED: S2b reads-first MATCHES oracle (sha 66efb4b6 both).
- S2b+ CODED (source only, NO rebuild until s2b-full lands): run rule cdist==1&&clen>2 -> last=end (hash+rep; overrides). PRE-duet-enc-1 noted (bitmap bed on Q when S2d comes).
- s2b-full FAIL 12784/5 (all e09 alphabet; BF0 5/5 match => S2b-caused). Bisect (5-vec): marks-off 4/5 (s05 ycon-path red); run-rule 0/5; len2temp 0/5; off1-guard 0/5; LAG=0 0/5. s13 spy: hp=2058@Q=2064 h3-occ=731(stale, bytes-verified) over-stored fresh -> take@2856 len3 d798 (cur-win, no challengers); 2058/1199/731 all maxrun 1 (non-run).
- MECHANISM (hot3): all 5 first-divs are len3-far h3-takes, ALL cost-losing (token-cost 13..16 > lit-cost 12). Theory: oracle parse-takes but EMIT-elides to lits; port lacks elision (token-emits, +2..+14B). S1-green = luck (stale-slots miss where oracle elides). s13/s15 = h3-backfill-insert-driven; s05/s09/s14 = h3-LEGACY(span/ycon)+i5v-mark-driven. Port tier-split (skipback h1/h2-no-h3, span h3-verdicts) = discovered elision-compensation. Q-5 filed (elision confirm + predicate + territory for VETOFIX handoff).
- S2bf RE-SHAPED (shipped S2b): h1/h2-backfill off1 + last-tracking + run-rule; NO h3-backfill, NO i5v marks (h3+marks deferred pending elision). Modes 0/1/2/3. Narrow: 5-vec 5/5 + triage78 0/78 + s2bf-smoke e09 1232/0. s2bf-full LAUNCHED. S2c scope: h1/h2-lag/span/flood/skipback delete + h12v tier-split (h3 HANDS-OFF until elision; split removed post-elision when i5v-marks-all).
- s2bf-full PASS 12784/0 (514s). S2bf GREEN (commit pending bash recovery — CallerInvalid outage). READ: all 3 svisg gates are h3-LEG ONLY (12132/12211/12312); h1/h2 legs ungated => h12-backfill visible without marks; TIER-SPLIT MOOT. S2c SIMPLIFIED: pure h12-deletes (lag/span/flood/skipback h1/h2 arms), zero visibility work; h3 legacy untouched (gated, green).
- SUCCESSOR-2 triage (hot4): WIP verified, not trusted: rebuild clean 0 warn (binary fresh), triage78 0/78 re-run, s2bf-smoke2 e09 1232/0 PASS re-run (26s, fresh dir). Q-5 still open (no A-5 yet); no new Q filed (not stalled — verify+commit+S2c plan executing). s2bf-full 12784/0 + s2b-full 12784/5 evidence = hot3 runs, committed as-is with attribution.
