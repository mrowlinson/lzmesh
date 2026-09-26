# ANSWER-u-e09bulk-1 (M0, 2026-09-26). STORE-COND table never materialized (no double-bed). 2/14 Q7-labeled. CLASS B: s00 pads-JOINT, s14/s09last block-meta, s05/s15 n-threshold-16382 own-drill.

BASE: lanes/lane-4 @ 40b0eb8f. WALL: oracle_probe + port_cli + takedec_m1 + input bytes + h3 (M2T recipe). ZERO port/src. BEDS: tmp/m0/m0_{census1,ebulk,classb2,lastblock}.py.

## 1. STORE-COND join (Q1): 2/14 labeled, 0 double-bed risk

- MATERIALIZATION GAP: the 103287+1947-row label table was NEVER written to disk (M2T printed counters only; only q6_ties.jsonl/43 rows exists). nothing to join against → no double-bed possible. (phase,find-len,queue) rows: NONE exist anywhere (BED-E09WALK never landed) — still open, cite don't wait.
- first-hand join of 14 first-divs (tip takes; s03-n262144 now IDENT → 13 live):
- Q7-LABELED 2/14, both current first-divs: s07-n4095 t255 (newer1980, diff-key) + s08 t31 (newer329, diff-key). my keymatch-younger scan shows younger=[] both (newers diff-key — consistent, not contradiction).
- Q6-LABELED 0/14 current: s06 tie was t84 (HEALED tip); s09 tie @8926 (downstream of first-div @1326).
- NEW subtype 2/13: CLASS+keymatch-newer-ignored: s04 (younger 827 ext3, priors4/key2) + s06-t326 (younger 1561 ext3, priors43/key25) — Q7-shape (ext<=3 ✓) with KEYMATCH newers port ignores (takes remedy, not newer). s02-middle analogs.
- feature rows (Q,src,len,d,slot,cover-role/off/NEWREP,priors/key,younger:ext):
  s03-16384: 1972/1839/4/133/sl3627 LIT-off0 NEW p5/k2 y[].
  s04-100000: 1770/552/4/1218/sl1080 LIT-off9 NEW p4/k2 y[827:3].
  s07-4095: 2088/1473/4/615/sl358 LIT-off4 NEW p3/k2 y[] Q7.
  s07-65535: 1246/915/4/331/sl3276 LIT-off0 NEW p2/k1 y[].
  s08-1025: 495/209/4/286/sl2927 LIT-off14 NEW p2/k1 y[] Q7.
  s09-16384: 1326/799/4/527/sl3099 INT-off1 NEW p2/k1 y[].
  s11-4097: 1088/164/4/924/sl2546 LIT-off27 NEW p2/k1 y[].
  s12-65536: 1554/915/4/639/sl234 LIT-off1 NEW p2/k1 y[].
  s13-65535: 1174/361/4/813/sl2708 LIT-off9 NEW p2/k1 y[].
  s06-t326: 1610/1544/4/66/sl2897 MSTART-off0 NEW p43/k25 y[1561:3].
  s16: 301/190/4/111/sl3050 INT-off2 NEW p8/k4 y[].
  s09-sp: 12068/9185/4/2883/sl709 INT-off6 REP-cover p3/k2 y[] (only REP-covered 9K+D src besides s11).
  s11-sp: 174/72/58/102/sl2948 LIT-off0 REP p1/k1 y[] (unique slot, no shadow — parse-choice per A-u-pins-1, NOT store).
- CLASS-D takes notes: s16 port (301,2,4,7) src296 = len4 diff-d (NOT class-K). s09-sp o(12067,1,4,2883) p(12067,3,2,10519). s06 CLASS-D row healed→t326 (above).

## 2. CLASS B routing (Q2)

- s00-n4096: single-B ds4096 SAME lens 3791, 1B fdiv@1911 (45-vs-05). takes-SAME nt4. = pads/token-level. JOINT with u-e05trio (e05 row byte-ident; sibling owns e05 side): e09-side bed = confirm same pads token, then HANDOFF. do not solo-drill.
- s14-n32768: splits IDENT (16385/16383). div blk1 5B (14873/14868), fdiv@5 = header/counts region (1400 0f3a… vs 0f00 0a3a…: index/layout, not payload). takes-SAME blk0 (blk1 DECERR-takedec). = block-meta/E1-domain. NOT a take lever. HANDOFF.
- s09-n262144: 6 splits IDENTICAL (16385/32768/62448x3/25647) → lane's "block-split tail" CORRECTED: not a split div. div last-blk only 12B (23200/23188) fdiv@5 same header shape. = block-meta/E1, same routing as s14.
- s05-n65537 + s15-n262144 (giant-lit t0): splits DIFFER, IDENTICALLY both cells (O ds16377 / P ds16385 blk0). prefix bed: onset n=16382 EXACT both cells, content-independent (d[16381]=0x9a s05 / 0xb4 s15). n=16381: IDENT, port TAKES the match (1,1196,3,1027). n>=16382: port t0 all-lits (1,16381,2,1). +1 byte flips a take 15K back = GLOBAL-DP/price signature. finder-cold DEAD (port finds it in prefixes), minlen DEAD (port len3-d>400 in blk0 non-last blocks: 10+ cells), last-block DEAD (same census). ROOT = n-threshold 16382 (0x3FFE) parse-mode div; splitter 16377/16385 downstream-or-sibling symptom. VERDICT: OWN-DRILL (2 cells, exact onset, price/DP beds lane-side). NOT pads, NOT finder.

<<ANSWER-U-E09BULK-1-M0-ROUTING>>
