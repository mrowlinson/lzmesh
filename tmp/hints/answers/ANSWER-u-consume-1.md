# ANSWER-u-consume-1 (s18-n128 e01: lit-HUF lane-tail flush bits, lanes 2-7; emission-only)

VERDICT: bytes 53..73 = tail byte of lit-HUF lanes 2..7 (flush/pack bits). No symbol field moves (all decoded streams IDENT). Emission-threshold keyed to take-births (t10 @n114, t11 @n124). KO: breaking t7/t8/t9 heals fully; t6 nearly.

## 1. repro (own; tip build @ 40b0eb8f; matches Q facts)

- n128 o90/b313664c4951ea88 p90/e7828f2facc95d30. takes 12/12 IDENT (tdiv 0). 6 divs @53/57/61/65/69/73 stride 4 off%4==1, high-nibble (xor d0/90/f0). hdr ds128 bo34 fo79.
- modes lit=HUF(2), tok/len/dist RAW(0); counts lit96 tok12 len11 dist2. Only HUF stream = lit.
- port-dec(oracle)==input TRUE; port-dec(port)==input TRUE. Decoder clean both sides; encoder-side emission div.
- Decoded symbols ALL IDENT: lit96, tok12, len11, dist2, sufs, ei=11/11. Bits differ, symbols don't.

## 2. Q1: which stream (lane map, derived)

- Lanes [12,4,4,4,4,4,4,4], starts [0,12,16,20,24,28,32,36], payload 40, bo34.
- off53->lane2+3, 57->lane3+3, 61->lane4+3, 65->lane5+3, 69->lane6+3, 73->lane7+3. Each div = LAST byte of lanes 2-7. Lanes 0-1 clean.
- Lane-tail byte = final symbol bits + flush/pad bits. High-nibble-only divs => flush-nibble (or last-code top bits) packed differently. Lane-side fix lives in HUF lane flush writer, not parse/tables (tables proven: symbols decode IDENT under oracle tables... note: decoded with shared takedec tables; lane-side to confirm table-bytes IDENT via lane0-1 bytes, which are clean => tables IDENT).

## 3. Q2: KO map + onset (derived)

- KO (flip input byte at match head; takes stay o/p-IDENT in ALL 11 probes):
  - t6 (m46): flip@45 -> 3 divs [54,62,74]; flip@46 -> 1 div [75]. 6->1.
  - t7 (m79): flip@78 -> 0 divs; flip@79 -> 0 divs. FULL HEAL (takes 10/10, 9/9).
  - t8 (m88): flip@87 -> 3 divs; flip@88 -> 0 divs. FULL HEAL one arm.
  - t9 (m104): flip@103 -> 3 divs; flip@104 -> 0 divs. FULL HEAL one arm.
  - t10 (m115): 4 divs both arms. t11 (m128): flip@127 -> 3 divs.
  - No 1:1 take->div. Divs conditional on exact downstream parse (fragile emission).
- Onset sweep (prefixes 64..128 step 2; tdiv=0 everywhere):
  - n<=112 IDENT (takes 8->10). n114: 11 takes, 1 div @59 (t10 born). n116-122: 2 divs @59,67. n124-128: 12 takes, full 6 @53..73 (t11 born).
  - Threshold = take-birth (emission volume crosses lane-byte boundary), not take-div.
- Side datum: n66 block-choice div (oracle COMP66 vs port STORE72); n64/n68 both STORE IDENT. Heals by n68. Adjacent to decline family; not this cell's div (n128 single COMP both sides).

## 4. beds (rerun)

- tmp/m0/consume.py (repro + streams + dec + spans), tmp/m0/ko.py (11 probes), tmp/m0/onset.py (33 prefixes).
- Tail-byte rule HOLDS at onset prefixes: n114 div@59 -> lane4+3 (tail; lanes[12,4,4,4,4,3,3,3] bo32); n116 @59/@67 -> lane4+3, lane6+3 (tails). Single-lane minimal case = n114 (1 tail byte).
- Lane-side next: flush-bit model last-byte high nibble = f(bits-used-mod-8); compare lane4 tail across n112 (clean) -> n114 (div).

## 5. routes

- Q2 (s18-n256sp) still wanted: zeros-decline analog per A-t-s06veto-1; this cell's mechanism (HUF flush) is distinct, don't merge.
- u-e01bulk-1 (sibling): s18-n128 is takes-IDENT emission, NOT rescue pool (rescue needs takes-div).

<<ANSWER-U-CONSUME-1-LANETAIL-FLUSH>>
