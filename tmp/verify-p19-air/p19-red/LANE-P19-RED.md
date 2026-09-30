# LANE-P19-RED (p19-red; base 332615fa; REDBRANCH stack; NO SHIP, closes banked)

STYLE: caveman. Wall: black-box + own-source only. Territory: REDBRANCH
stack (B-DIRECTFULL + SPANLEG + SPANCOST + audit). Target: 1 cell (text
enc L9 Apple +5.0% SEP). All-Air (oracle 24/24 IDENT 1e627ce5).

## 0. verdicts (numbers first)

- B-DIRECTFULL: CLOSED. Fresh whole-direct no-op DIFFs text+Mixed e09
  @char2 (text 79169->79901B, RT-OK) + 3 smalls-e09. All 6 leg beds RED:
  dirnoh3 (text+Mixed e09 + 2 smalls), dirnoh2/dirnoh1/spanlegh3/spanlegh2/
  spanlegh1 (text+Mixed e09). Every i5 store leg load-bearing. No
  store-elision ships. Take-bar moot (takes provably differ).
- SPANCOST (counter-only, bed==base IDENT 12/12+smalls): span stores run
  ~100% (text h3/h2/h1 229509/229508/229508 of 229509 it; mixed
  108121/108127/108125 of ~108129). Rare paths ~0 (text: end1 32083 w/
  mean rl 1.0 => Q1 never skips; joint 101; m3 27. Mixed: 8 h3 skips).
  => CLOSE loop surgery (no residual >0.2%; SPANHOIST took the micros).
- STACK AUDIT (need -4.77% @+5.0%): direct 0 (closed) + spanleg 0
  (closed) + span-micro 0 (shipped P18) + parse-side elision EXHAUSTED.
  Red contributes 0 ship. Wave falls to pack-side (pack T0+ESC in
  flight) + memo re-route (QUESTION-p19-red-1 filed, unanswered).
- Fresh profile post-SPANHOIST (sample(1), n=10490, quiet box):
  parse-self 34.4 / catchup(span) 25.1 / slot_best 9.1 / memset 5.0 /
  i5_direct 4.1 / h3_split 3.5 / u27_layout 3.5 / acc_put 2.7 /
  h3_probe 2.4 / extend 2.4 (P18 pre: 32.2/27.5/11.3/5.6/4.0).
- LESSON (load-bearing, proven): macOS GNU make 3.81 has 1s mtime
  granularity. Sub-second cp+patch+make prints `port_cli is up to date`
  and tests a BASE COPY. First 7/7 smokes + directfull FULL (91=91
  NEW=0) were tautologies (VOID). Proof: same-second touch invisible,
  +2s rebuilds (stale-proof.txt). Rig now rm's objects + asserts
  enc-rebuilt (all 8 committed builds show the compile line). Pack
  warned (their T0/combo smokes+units need freshness re-verdict).
- Base battery replicates P18 EXACT: FULL 91 hold 3 fresh 9 (Air).
- SLOT1-YIELD (no red ship): pack slot2 proceeds effective-first.

## 1. beds (Air; all builds fresh, enc-rebuilt=1, rc=0 w0)

| bed | shape | smoke (12+smalls) | verdict |
| directfull | whole-i5_direct no-op | DIFF e09 text+Mixed+3sm | CLOSED |
| dirnoh3 | omit direct h3 small store | DIFF e09 text+Mixed+2sm | CLOSED |
| dirnoh2 | omit direct h2 big store | DIFF e09 text+Mixed | CLOSED |
| dirnoh1 | omit direct h1 big store | DIFF e09 text+Mixed | CLOSED |
| spanlegh3 | omit span h3 small store | DIFF e09 text+Mixed | CLOSED |
| spanlegh2 | omit span h2 big store | DIFF e09 text+Mixed | CLOSED |
| spanlegh1 | omit span h1 big store | DIFF e09 text+Mixed | CLOSED |
| spancost | 12 counters, stores kept | IDENT fail=0 | census->CLOSE |

FULL chains: base only (91/3/9). Stub FULLs correctly SKIPPED (smoke
DIFF short-circuits bytes bar; FULL adds nothing for closes).

## 2. implementation (NONE SHIPPED)

- S-DIRECTDEL cut (-101/+21, 8 sites) on false-green, then REVERTED
  (caefaaea; tree == base 332615fa). Deletion verified correct-build
  (Air w0) but target load-bearing. No port/ delta on this branch.

## 3. gates (N/A — no ship; base + bed gates only)

- Oracle 24/24 IDENT (oracle-air.new == P18 pin, sha 1e627ce5).
- Base: build rc=0 w0; FULL 91 + hold 3 + fresh 9 (ev-base/).
- Beds: 8/8 builds rc=0 w0 enc-rebuilt=1; smokes as S1 table.
- Units: not run (no ship candidate; base units covered by pack lane).

## 4. consumed / mailbox

- Consumed: HINT-P18-REDBRANCH (S1/S2 bars + stack math) +
  ANSWER-p18-finder-2 (per-site CLOSE, whole-delete headline, NO whale)
  + HINT-P18-SPANREAD/FLOODTAKE + HINT-P17-L9TAX/LAZYIDX +
  PARTIAL-p18-finder (recipes) + LANE-P18-MERGE (runbook scripts).
- Filed: QUESTION-p19-red-1 (all elisions RED; re-route ask). Polled
  answers/ 4x (21:4x/22:0x/22:5x/23:3xZ): ZERO p19 answers (watcher
  sidecars pending or memo idle). No answer consumed (none exist).
- Evidence: tmp/verify-p19-air/p19-red/ (rig + ev-base + 9 build logs +
  8 smoke logs + prof/ + spancost.txt + bed-vs-base.txt +
  stale-proof.txt). Air scratch scrubbed (/tmp/p19red + strays).

## 5. handoff (parent)

- REDBRANCH parse-side CLOSED. Do not re-bed direct/span elision.
- Live P20 routes: pack T0+ESC verdict (their slot) + memo answer to
  Q1 (parse-self 34.4 split? L9TAX-S3 cache-share? chain 4.2% PARKed?
  split2 2-3 PARKed?) + stale-guard in EVERY lane rig (rm objects +
  assert recompile; binary-md5 diffs prove nothing).
- Rail: pack owns (their batteries + effective-first slot). Red done.
