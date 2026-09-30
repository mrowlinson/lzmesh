# LANE-P17-PACK (p17-pack; base 38c21888; SHIP S-ESC+S-SPLITSKIP+S-SBSTASH [TBD gates+slot])

STYLE: caveman. wall: black-box + own-source only. SECOND Air timing slot.

## 0. verdicts (numbers first) [GATES PENDING]

- SHIP (TBD): S-ESC + S-SPLITSKIP + S-SBSTASH (6d26deda).
- Ceilings (beds, Air): ESC ~2% + SPLITSKIP ~4% + SBSTASH ~1.5% ~= ~7% tx-e09.
- Ungated peek (NOT a claim): bench -n 5 txL9 base 11.71ms vs new 9.84ms (-15.9%, noisy).
- Gates: FULL TBD, hold TBD, fresh TBD, units TBD, smoke 12/12+smalls fail=0 (Air).
- KILL S-ACCFUSE (skip-state bug caught locally + net <=0.2% at 69% room).
- PARK B-G1 remainder (~0.5%, micro, no count lever).

## 1. fresh profile (Air, lane-4 base, ~12.4k samples tx-e09)

- tx-e09 self%: parse-self 31.2, catchup 25.6, slot_best 9.3, split 7.7,
  memset 5.3, i5dir 3.8, u27 3.5, probe 2.3 (MEMO halved), acc_put 2.2,
  g1 1.3/2.0tot, huf (emit 1.0/3.7 + measure 0.9/2.9 + multi 0.8/9.8).
- mx-e09: h3_multi tot 11.7 (measure 5.5 incl g1 4.9, emit 3.7, probe 2.0).
- Pack-side attackable ~= 5-6% + split 7.7 (pack-adjacent h3 framing).
- Raw: prof/tx-e09.sample + mx + logs (pulled at close).

## 2. beds (Air; rigs bed_p17_pack.py + bed2/2b/2c; bed==base IDENT each)

- B-SPLIT (bed1 PER-TICK OVERHEAD invalid; bed2 clean whole-call timers):
  split ~681us/7.85ms ~8.7% tx-e09 (sample 7.7 vindicated, close 7.4 = 4th
  witness). site1+site2 L9-only; SAME toks (tfnv=) + SAME framing (bfnv=)
  bench; cuts=0, arms 1380 iters (2%).
- B-SB sites (bed2/2c): tot=190436 tx-e09 = probe-direct 31839 +
  measure 31839 + split_nc 126758 (emit 31839 + probe 31839 + scalar/duel
  ~63080 e09-only). mraw/b1/b2 = 0/6. e01/e05 tot = EXACTLY 4x takes.
- B-ACC: 71k puts tx-e09; n<=10 100% non-bm (n32=16 bm); room(entry+n<32)
  69% -> stride-8 fusion net <=0.2%: KILL (also T2a-unit precedent).
- B-G1: 16 calls post-T1 (was 32), nsum=69889, qq=0, s3 16/16 pack1 0:
  PARK (O(n) passes + fixed micro ~0.5%, no count lever).
- B-TWIN (bed2b): YF-twin would-fire = 0/12 all split calls; site2 fires
  e09-only (tx+mx); cheap-gate (mlen<=3) 2-3%.
- Bed builds never ship; bytes bed==base 12/12 each rig.

## 3. implementation (commits d9634de0 + aea83a7d + 6d26deda; 1 file)

- S-ESC: uncut toks reuse esc[i]/cost[i] (tok_esc pure; sole litrun
  mutation = arms cut, tracked per-iter litcut). +12/-2.
- S-SPLITSKIP: split counts YF-twin-would-fire (yf) + arms cuts (spcuts);
  out-param yftwin = yf|spcuts; site-2 (L9 f1=2 re-split) skipped iff
  f1==1 && yftwin0==0 (reuse call0 framing). PROOF: YF twin is the sole
  f1=1-vs-2 difference on L9 (audited all 7 code uses of f1mid); induction:
  twin-quiet + cut-free => identical inputs (cuts mutate toks; p0_fire
  const) => identical states every iter => identical framing (stronger
  than stock off-compare). Fail-safe: yftwin0 init 1; fail paths keep 1.
  Pre-gate catch: cuts condition added before FULL (no battery wasted).
- S-SBSTASH: measure stashes sb per NEW take in ctx (malloc distc, NULL =
  emit falls back to split_nc); emit derives (low,suf) from stashed sb
  (split_nc body sans clz); slot<distc guards both sides; 5 call-site
  frees (3 wrapper + 2 multi loop-2); MEMO-class fail-safe. g1_emit twin
  untouched (0 calls bench).
- Repro: impl_p17_pack.py + impl2 + impl3 on base 38c21888 = REPRO-EXACT.
- Build: 0 warnings base+new+beds. No push. Base md5 04ebd1c4, new 0f158141.

## 4. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5) [PENDING]

- FULL TBD. hold TBD. fresh TBD. units TBD. smoke fail=0 (this run).
- Local repros over pulled ev/TSVs: TBD.

## 5. timing (Air slot2; cmp.py only) [PENDING finder slot-done]

- Pre: PARTIAL ACTIVE; bz idle; load; oracle re-gate.
- Smoke (RUNS=1 REPS=2) then SINGLE n=70 (RUNS=10 REPS=7), pin taskpolicy.
- Verdicts cmp.py only. Gate refusals: 3x retry then UNMEASURED + loadlog.

## 6. consumed / mailbox

- Consumed: HINT-P16-FLOOD/TAIL/TRIAGE/MEMO2 + LANE-P15/16-PACK +
  PARTIAL-p16-finder/pack + HINT-P17-L9TAX/LAZYIDX + PARTIAL-p17-close +
  QUESTION-p17-finder-1/2 (read-only).
- Filed: 0 QUESTIONs (every kill data-driven; nothing blocked).
- Territory: pack acc/huf/g1 + SPLIT (close-PARK handoff for split2).
  ROUTE finder: probe-side sb 2x + scalar/duel sb 2x (~3.2%, B-SB sites).
- Claim filed 11:33Z (SECOND slot), removed at close. No push.
  Air /tmp/p17pack* + /tmp/p17pack-*.tgz removed at close.

## 7. provenance

- Base 38c21888; branch lanes/p17-pack; code d9634de0 + aea83a7d + 6d26deda.
- Air: /tmp/p17pack/{port,port-new,port-bed*,oracle_probe,prof_harness,ev,
  ab-smoke,ab-n70,...} (removed at close).
- This dir: LANE + batt/smoke/unit/slot + jobs + cmp-batt.py + oracle gate +
  bed*.py + run_bed.sh + impl*.py + prof/ + ev/ + ab-*/ + logs (pulled).
