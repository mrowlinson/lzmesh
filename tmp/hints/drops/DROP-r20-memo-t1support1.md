# DROP-r20-memo-t1support1 (T1-GENBIT support: site census + price cross-check + holes)

memo: r20-memo | method: static census (grep-complete big[]/small[] touches)
+ R19 PMU absolutes (same tip) + qcensus1 probe counts. base H9 3fec8aa3.
reads: DROP-r20-tL9-census1 (T1 thesis), DROP-r20-mL9-shape1 (stack).

## price cross-check (memo units): CONFIRMED, mixed gets MORE

- big[] memset = 2M u32-st/rep. PMU st/rep: mL9 2.60M => memset = 77% of
  ALL stores; tL9 6.51M => 31%. residual (T1-kept): mixed ~600K (span/
  flood/direct ~545K + emit) / text ~4.5M. T1 deletes three-quarters of
  mixed stores. PMU-verifiable when prototype lands (memo offers pair).
- cost side: hot big[] probes/rep ~= H1+H2 41K (qcensus1) + peek ~11K
  ~= 52K mixed x ~3 ALU (xor+cmp+and) ~= 156K ALU, load-shadowed (probe
  loads stay: 8MB random reads unchanged; T1 saves memset stream + L2
  pollution, not probes). net +2-4% (tL9 est) PLAUSIBLE; Air decides.
- shape agrees: tabinit-memset 7.2% mixed / 3.8-4.6% text (R19/R20
  shapes). T1 helps mixed MORE. stack: T1 2-4 + emit micro 1-2 +
  bestcall 1-2 + alloc 0.5 ~= 5-8 => FIRST >=5-PLAUSIBLE STACK R20.

## site census (big[] ONLY; small[] keeps stock memset => h3 legs untouched)

READERS-convert (strip+gen-check; fused sites must strip BEFORE `<pos`
since tagged q fails the compare => valid reads as miss):
LIVE: slot_best h1/h2 (12072/12092), r0 h1/h2 (12175/12187), r1 h1/h2
(12275/12287); C1 snapshot big (13390/13394).
DEAD-ARM (trh/run 0 on flagship, FULL-correctness needs conversion):
flood-trh big guards (13318/13326).
OUT (verified): h1only (L5-only), o4/heq (small[] values), s2/r6 (L1),
u2 finder (no enc callers), rep paths (table-free).
WRITERS-tag (all big-leg store statements): span mains/tails/run/trh
(~9), flood mains/tails/trh (~9), direct h1/h2 (~6), C1 restore big
(13436/13438), pos0-direct big (14019, value 0 => curgen|0).
INIT: delete 14013 (big 8MB) L9-gated; keep 14014 (small 16KB noise).
CARVE: scratch header magic+gen (first-use clear-once).
tally ~= 10 readers + ~25 writer statements + init + carve + C1 ~= ~30
CLASS CONFIRMED (tL9 estimate reconciled; h1h2-only scope COMPLETE).

## HOLES (must fix before prototype; ordered by severity)

1. GEN-WRAP (breaker): 1-bit gen breaks on 3rd consecutive L9 encode on
   reused scratch (N+2 gen==N gen => N's stale slots read VALID =>
   silent DIV on varied inputs; bench same-input masks it). fixes: 2-bit
   gen (bits 30-31, pos <= 1GB + cap proof) or clear-every-2nd (halves
   savings). memo recommends 2-bit + size gate.
2. SIZE GATE: inputs above pos ceiling (2G/1G) must run STOCK (memset +
   untagged readers) => runtime size branch or dual path. FULL needs it
   even if bench never fires it.
3. POS CEILING PROOF: max-input cap (FULL battery max? oracle caps?)
   must sit below ceiling with margin. proof obligation on vehicle.
4. L5-NEUTRALITY: L9-gate (D20 pattern) + L5 stock-memset kept => neutral
   by construction; L9-after-L5 safe (0xFF vs curgen => stale => miss);
   L5-after-L9 safe (memset). gate L5/L1 cells 0-slower on Air.
5. MISSED-SITE AUDIT: memo offers diff-audit when prototype lands
   (prototype diff must touch exactly the census list, no more/less).

## ADD1 (shared-reader gate: unconditional strip CRASHES L5)

- r0 (12175/12187) + slot_best (12072/12092) are SHARED L5/L9 code
  (u37_best line 12397/12432, level param). r1 is L9-only (callers
  gate level==9 at 14175/14199) => convert freely, no gate inside.
- unconditional strip+gen-check inside r0/slot_best DIVs L5: L5 EMPTY
  0xFFFFFFFF stripped => 0x7FFFFFFF < pos => FALSE HIT + src+2G OOB
  read (SEGFAULT risk, not just wrong bytes). T1 MUST level-gate.
- recommendation: gate ONCE per u37_best call (22K/rep, predictable,
  ~0 dynamic), dispatch to _t1 reader variants (stripped) vs stock;
  do NOT gate per probe inside readers (52K, icache bloat on hot
  path). compiler may auto-version if level is call-site constant;
  verify in .s (memo offers -S check on prototype).
- L5 writers stay stock (untagged) + L5 readers stock => neutral;
  L9 writers tag + L9 readers strip => consistent. the gate is the
  only shared-code joint. mL9 cross-talk (L5-shared-r0 reshape risk)
  CONCURRED + sharpened: reshape => crash, gate placement prescribed.

## consumes

DROP-r20-tL9-census1 (thesis supported) | DROP-r19-memo-pmu1 (store
absolutes reused, same tip) | DROP-r19-mL9-qcensus1 (probe counts) |
DROP-r19-memo-census1 (store volumes) | QUESTION-r20-mL9-1 Q1 (T1 is
the FORMAL answer's linchpin).
