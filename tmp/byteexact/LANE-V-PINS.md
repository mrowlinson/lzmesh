# LANE-V-PINS (wave-V F1 convergence pins, 2026-09-26). EVO-FORWARD. Branch lanes/v-pins.

BASE: lanes/lane-4 @ 312890f5 (port/ == 40b0eb8f; M0 memo commits only). WT tmp/wt-v-pins.
SCOPE: s06-n65536 e09 (EVO-gap) + s11-n257 e09 (UNDER-store/duel) + s00-n4096 e05+e09 (twins) + s05-n65537 e05+e09 (pair).
DECONFLICTION (live siblings): s06 CLASS-mech = v-e09bulk (Q-v-e09bulk-1/2, KO-Y/T1/TC2/N3 own s06 double-shadow; this lane EVO-verify ONLY). s00 pads-mech = v-e05trio (V2small/firstocc-vals shipped; this lane JOINT-bed + verify). s05-e05 blk1-cut = v-e05trio (Q-v-e05trio-1). s05-e09-t0-mech + L9-framing = THIS lane (mechanism closed lane-side; EVO-forward shipped).

## SCORE
- full-4sel 32->32 NEW 0 (12784 cells, 1442s, default env). EVO 2 lane-SAME converging: s05-n65537 e09 + s15-n262144 e09 (blk0 [0,16377) BYTES-IDENT oracle both; div moves blk0->blk1+).
- holdout 8->8 NEW 0 EVO 0 (3008 cells, 323s, default env).
- committed tests: NONE (precedent u-pins/u2: battery-gated; synthetic pin infeasible: random inputs STORE (incompressible), mid-sea needs 34K+ take-poor input w/ exact take-set; committed gate = tmp/vpins-final*/ + knob-restore).
- build 0 warnings; unit fail=0 (roundtrip 131/0, s3padsim 2/2, comp-roundtrip 90/0 + suites, xfails pre-existing).
- knob: LZMESH_VPINS_L9MID=0 restores baseline byte-exact (s05-e09 p_sha a65006cdf7fd542f).

## FIX: L9 mid-sea-cut + rescue twin (port/src/lzmesh_enc.c, +20/-3, knob LZMESH_VPINS_L9MID default-ON)
- h3_split take-loop mid-sea arm + trailing end-rule case-(c): extended `f1mid && level==5` to L9 under own knob (entry L5-identical: SHORT last-take L<=3, rem>=9, multi-tail; cutpos=pos_new+(Bcur-Cb) mid-sea). Re-parse fixpoint stays L5-only (T2-3a walk-phase unbedded L9).
- f1_rescue: extended to L9 under same knob (take-poor sok blocks HUF-probed; strictly-beats-RAW keeps economics).
- Effect s05/s15-e09-fulln: h3 b0=[0,16377)=oracle blk0 (was [0,1200) take-end + tier2-decline + H6-litonly kill); t0 (1,1196,3,1027) rides; blk0 bytes IDENT. blk1+ EVO (takes missing parse-level = walk/finder-phase, sib-domain; L5 fixpoint births none either per A-u-e05trio-1).

## MECHANISM (closed lane-side; beds tmp/v-pins/*.py + inline probes; Q-v-pins-2/3 filed)
- PARSE always finds t0 (F1DBG ntok all n/L). Kill = FRAMING-only (h3_split + probe + tier2).
- STAIRCASE n*(L)=16379+L EXACT L=3..32 (tight bisects 3/4/5/8/10/16/24; blind iff L<=n-16379): P2 end rule absorb iff S0<=M+4 (M0=16391=B0+7); S0(L=3,n)=n+14 -> onset 16382; code-derived M0+L-12. Single-COMP both sides at 16382/16383 (NOT a split div). Value-independent (last-byte 8/8), Q-independent (Q200=Q1197 K).
- b0 comp=0: TIER-1/C6 strict fo<ds (L=3: fo1218>ds1200 RAW); tier2 outpos=n+10>n DECLINE -> H6 litonly fallback, take dropped. L=40: fo1219<ds1238 comp=1 rides.
- CAP-EXACT L>=38 take (tier2 fo+15<=1197+L; probed 35/36/37=L, 38=T; F1DBG-verified).
- HOLES {6,7,48} = plant side-effects (L=6 plant births ntok=4 nreal=3, S0 over edge), NOT parse/representation (port emits len6 x488 + len7 x4858 s06; len48 x11 s09-sp = oracle; bigd-len67 5705~=5704).
- FALSIFIED: backward-anchored walk (stride maps identical 16381/2/3), content-collision (8/8), table-resize (I5SLOT slot3895 writes identical), window (Q200 refutes), minlen-gate (parse finds all), stepping-at-1197 (direct3@1197 both n), len-token representation gap (parity census).
- QUERY-MAP len64: 36 landed @16382 / 34 @fulln (diff 1450+1850; shadow-vs-skip open). s15 onset 16382 confirmed 2nd-cell.
- LIMITS (by design, L5-identical entry): single-tail regime (n=16382..~34K) still take-end-killed (oracle-single vs port-multi needs TEST2-cut-tail-absorb: Q-v-pins-3 ASK2 to memo). blk1+ takes missing (finder-phase; no fix here).

## S11 DUEL (open, memo Q-v-pins-1; no port change)
- E*=231 EXACT (E-ladder lendiff-2: (54/52)(55/53)(56/54)->AGREE-72; (57/55)(58/56)->DIV o72/p-self).
- PATH-DEPENDENCE: SRC split-history same-lens (58/56)->AGREE-72 vs base (58/56)->DIV. picks != f(lens).
- KO72 all 3 backgrounds -> both fall to self-d1: TRUE DUEL (single-candidate DEAD), port pick history-dependent.
- INVERSION: port skips len58@102 for len56@1 yet takes len56@102 over len54@1 (anti-lazy). Token-decode + slot-history asked in Q1.

## S00 TWINS (HANDOFF to v-e05trio; verify-only here)
- Twin-identity PROVEN first-hand: O-ident + P-ident across selectors (O c30ba6ba/P 4066851a both) => same pads token (A-u-e09bulk-1 JOINT bed satisfied). Single COMP ds4096 bo32 fo3781 IDENT headers; 3 divs @1911/3306/3771 (xor40/80/a0); takes-IDENT nt4/4. Untouched by this lane (SAME in full battery).

## S06 EVO (verify-only; mech = v-e09bulk)
- t326 o(1610,0,4,66)/p(1610,1,3,66) nt9228/9228 SAME in full battery (no interaction from framing fix). Sibling TC2/N3 may move it; adjudicate at merge.

## EVO/INTERACTION ADJUDICATION (for parent merge)
- s05/s15-e09 EVO = lane-SAME (this lane's framing; blk0 IDENT proven). v-e09bulk N3 (zero-head gate) also eyes s05/s15 zeros (PARTIAL 05:32): takes-layer x framing-layer interaction possible (their takes shift my cutpos via S/Cb). RE-VERIFY merged.
- s00/s06/s11 = lane-SAME (byte-identical to base in full battery).
- L5/L1/L0 paths provably untouched (level==9 gating; full NEW 0 corroborates).

## MAILBOX
- Filed: Q-v-pins-1 (s11 duel) + Q-v-pins-2 (s05 staircase) + Q-v-pins-3 (followup: mechanism + confirm asks). Quota 3/2.
- Consumed: all 10 M0 wave-V answers + Q-v-e05trio-1/2 + Q-v-e09bulk-1/2 (scope/mech deconfliction).
- answers/ re-checked <=15min + after dead ends + pre-commit: no ANSWER-v-pins-* at commit (memo pending).
