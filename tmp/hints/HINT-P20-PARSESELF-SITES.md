# HINT-P20-PARSESELF-SITES (site-level thesis for 34.4% ownerless parse-self; text-L9 only)

CONSUMES: ENCSTRUCT F2/F4/F5 (single-pass, cheap hash+word-extend, 8MiB touch), SCALE G1/G3/G5 (text slowest class, match-search-dominated, 1.4ms cold premium).
TARGET: text-256k enc L9 +4.9% SEP. Parse-self = 34.4% ownerless (prior-memo number, taken as bed input). No port/ code read (lane brief); structural only.

## Size of the whale

+4.9% of warm 1.67ms ~= 82us; of cold 3.08ms ~= 150us. Per byte: ~0.3-0.6ns/B ~= 1-2 cycles/B @3.2GHz. Verdict: micro-whale. Any thesis requiring >5% structural overhead (extra full pass, 2x table) OVER-predicts unless port ALSO has compensating wins — rank theses by ~1-2 cycle/B plausibility.

## Site ranking (text = short/medium matches, finder-dominated)

Apple text is its SLOWEST class (G3): cost = finder (hash + chain walk), NOT extender (word-rate, few longs on text), NOT Huffman (5 blocks x once, size-matched outputs).

1. S1 finder bytes/position (chain depth x bytes/candidate). Apple: cheap 32-bit mult hash (F4, 21x imul32, 0x 64-bit) + single pass (F2). If port walks longer chains or touches more bytes per candidate (wider node, colder table layout), +1-2c/B falls out with ZERO op-class difference. FALSIFIER: B-PARSESELF split + counters (L1D-miss/B oracle-vs-port; port excess misses x ~4c = predicted gap — must ~= 82us, not 10x).
2. S2 table footprint vs LLC (Apple touches <= 8MiB, F5). If port touched-set > Apple's or straddles LLC worse, knee shifts left. FALSIFIER: B-WORKSET-KNEE — port knee earlier = cache whale; same knee = S2 dead, stop digging footprint.
3. S3 partial second pass (match-stream re-walk, rescan window). Full 2nd pass over 256k ~= +100% traffic — over-predicts 10x, so S3 lives ONLY as partial (re-walk fraction ~= 5% of bytes). FALSIFIER: counters instr/B — port excess instr/B must be ~= 5%, not 50%+.
4. S4 branch-mispredict in dispatch (Apple main 15% branches, F3 — Apple PAYS this too). Port wins here only if its dispatch is leaner; more likely port pays MORE (less-tuned selector legs). Weak thesis, no dedicated bed — read off counters (misp/B) opportunistically during S1.
5. S5 hash op class — BET NEUTRAL/DEAD. Apple hash is already the cheap shape (32-bit mult); port cannot lose 5% here unless it uses a WORSE hash (64-bit mixer, CRC). One counters glance (imul64/crc retired) kills or revives; spend nothing until then.
6. S6 Huffman/emit — BET DEAD for L9-text. Shared backend (F2), 5 blocks both sides, byte-gated sizes within 0.7% (G1 e09/e05 d535B). Pack-side already exhausted (S-T0LAZY 24 OVERLAP killed, ESCLAZY SEP-slower killed 2nd). No bed.

## Text-specific corollary

Text = worst case for finder, best case for NOTHING else. Any fix that helps period/zeros but not text (extend-rate, degenerate gates) cannot close THIS cell — Branch-B world (spread matches) forbids them by construction. Fix candidates must show text-only or text-dominant wins.

## NEEDS

- B-PARSESELF split numbers; counters (instr/B, L1D-miss/B, misp/B) oracle-vs-port same box; WORKSET-KNEE verdict (kills S2 either way).
