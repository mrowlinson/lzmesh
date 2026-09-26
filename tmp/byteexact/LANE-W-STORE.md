# LANE-W-STORE (F1 store-family hunt, wave-W; branch lanes/w-store)

BASE: lanes/lane-4 @ ea59f563. full-22/hold-8 (merged-verify-v).
SHIP: L1 NOWIN (no gap-backward windows) + L1RESCUE (F1-HUF-rescue L1 twin).
  both default ON; =0 restores stock. 1 file port/src/lzmesh_enc.c +34/-1.
VERDICT: full 22->21 NEW 0 (heal s09-n16384 e01) + 5 EVO; holdout 8=8 NEW 0 + 2 EVO.
  unit fail=0. build 0 warnings. gates green.

## 1. e01 mechanism (2 stacked gaps; s09 flips)

- GAP-A takes: port over-takes NEW-6 (lcp exactly 6, MX floor) from gap-window
  stores oracle lacks. 6 divs: s03 Q8073<-4398, s04 Q15869<-11401,
  s07 Q8052<-1925, s09 Q3886<-1431, s12 Q14072<-8825, s13 Q9985<-7215.
  S = sole same-slot prior 6/6 (no shadower; D3-shadow direction DEAD here).
  S coverage 6/6 LITGAP; S visit-status 6/6 WIN1-3 (unvisited windowed).
- census: 314/314 oracle gap-src reads VIS (visited), 0 WIN/DARK/MSTART reads
  (tmp/w-store/w11_vis.py). => oracle L1 stores visited-direct + span only.
  H1 AE L1-window beds (W=5, len-10 takes, 5 takes across runs) conflict;
  corpus census outweighs (AE mismeasured or len-gated; open for memos).
- fix: h1_catchup returns before window loop at L1 (NOWIN).
- GAP-B keep: port u37 declines multi-block (h3_multi: comp=0 sok=1 rhsz=0 both
  blocks) -> u36 lit-HUF fallback. oracle HUF-keeps blk0 (s09: 16310B -> 8037B).
  f1_rescue gated L5/L9 only (F1 + V-PINS twin); L1 never rescued.
- fix: L1 twin in f1_rescue ok-gate (L1RESCUE). h3_huf_block level-agnostic.
- s09: takes IDENT (72/72) + rescue -> bytes IDENT. 5 EVO (s03/s04/s07/s12/s13):
  takes IDENT (modulo decoder seam rows, see sec3), bytes move (rescue emit)
  but dealing/pads gap remains (A-v-e01bulk-2 domain; pads lane owns).
- holdout EVO x2 (s17/s18 e01, same shape). s01sp (keymatch-priority) + s04-1000
  (terminator) untouched by design.

## 2. e09: parked (needs stored-chain + pick discriminant; Q1 pending)

- W5 first-divs == K10 K-shadow rows (frame-adjusted): port last-writer
  diff-key Y miss-continues, oracle reads older keymatch S.
- trial: L9 h3 bounded newest-keymatch input scan (CAP 2048). FIRES right at
  K-rows (s09: (1327,6,3,527)->(1326,5,4,527) ~= oracle) but OVER-FIRES
  elsewhere (div 154->48 s09, 107->48 s03, 326->8 s06). visited-gating (i5v)
  changes nothing: over-fire srcs visited-but-unstored (or rule != newest).
- verdict: input-scan direction DEAD (falsified with beds). true fix needs
  per-slot store chains + oldest-vs-longest pick (Q1 asked; no answer yet).
  trial fully reverted (no residue in diff).

## 3. lens findings (for memo lanes)

- decode_takes2(P) garbage on port lit-HUF fallback streams (1 take run~n);
  T4TAKE trace = ground truth for port takes. port parses 3x (want/est/emit).
- decode_takes2(O) last-take rows at oracle blk seams bytes-REFUTED 5/5
  (s04 take93, s07/s12/s13/s04-1000 div takes: truelcp=0). "rep-miss" divs =
  decoder artifacts, not parse divs. blk1+ takes unknowable via this lens
  (DECERR). s04-1000: takes IDENT 2/2 (take2 @1000 = past-end artifact).
- MXCONT (D3-continue) trial: moves s04/s01sp, heals 0. removed. s01sp needs
  older-over-younger (not newest-past-diff); Q1 covers.
- synth W9 lesson: oracle STOREs small synth (TIER gate); OT=[] always under
  ~600B. synth beds at L1 need big carriers or gate-aware design.

## 4. consumed

- A-v-e01bulk-3 (keymatch-priority s01sp; slot1328 recipe reused for W6/W7).
- A-v-e09bulk-1/2 (K-shape census; TC-overfire reading confirmed lane-side:
  TC0 == stock divs on s09/s06 K-rows).
- A-v-e01bulk-2 (pads f(streams); s03-class dealing gap routed to pads lane).
- Q1 (keymatch oldest-vs-longest + D3-coexist) + Q2 (gap-window rule) filed,
  no answers at commit time. Q2 partly answered lane-side (314-VIS census);
  AE-coexistence still open for memos.

## 5. beds + exhibits

- tmp/w-store/w{1,2,3,4,5,6,7,8,10,11,12}_*.py, w9_synth.py (STORE-gated, neg).
- tmp/w-store/full1 (22->21 NEW 0) + hold1 (8=8 NEW 0) + full2 (final binary).
- findings.jsonl committed alongside (wave-V gap closed for this lane).

## 6. knobs

- LZMESH_WSTORE_NOWIN (dflt 1; 0 = H1 windows). LZMESH_WSTORE_L1RESCUE
  (dflt 1; 0 = decline). no other env. default-env gates green.
