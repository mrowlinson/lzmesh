# DISTMAX — OF-05 maximum-distance enforcement probe

Host: macOS 27.0 26A428 arm64, 34GB. Selector L5=0xE05 L9=0xE09 (decode: 0xE05).
Tools (own, this dir): distmax_probe.c, lanes.py, forge.py, craft.py, sweep_*.sh, mut_small.sh.
Wall: Part A S3.11/S4.3 treated as UNPROVEN; every forge sample pre-verified
(predict natural d == planted D2, replay consistent, positive cmp-exact) before conclusions.

## 0. Framing walk (own, S2.8-shaped) — verified first [MEASURED]
- 0B->`ff`; "A"->`00 01 00 00 00 41 ff`; "AB"->`00 02 00 00 00 41 42 ff`. Exact.
- walk rc=0, sum==input, END at last byte, on ALL 40+ streams incl 268MB/1GB/2GB crafts.
- dec_scratch=65536 enc_scratch=1388428. C1-C12 all 1 on every dumped comp block.
- S3.2 cursor_end==bitstream_off on every no-Huffman block (12+ samples).

## 1. Q1 encoder window (dup L=4096 vs independent baseline, gain=base-dup) [MEASURED]
L5: D=2^20 gain 3972 HIT; 2^22 3649 HIT; 8M 0 MISS; 12M 2775 HIT (same seed!);
  2^24-1: 12345 MISS / 777 HIT2689 / 4242 MISS / 99991 MISS;
  2^24: 12345 HIT2715 / 777 MISS / 4242 HIT318 / 99991 MISS;
  2^24+1: 12345 MISS / 777 HIT2477 / 4242 MISS / 99991 MISS; 19M/24M/2^25 MISS.
  -> non-monotonic in D and seed: lottery, NOT a ceiling.
L9: 2^24-1 HIT2714; 2^24+1 HIT2716 (same inputs L5 missed); 2^25 HIT1372 3/3 seeds;
  36M HIT; 40M HIT (round-trip cmp-exact); 44M MISS x3; 48M MISS; 2^26 MISS; 2^28 gain 0 MISS.
  -> plants to >=40M (max demonstrated encoder D=41943040, decodes exact).
  -> L9-horizon H in (40M,44M], encoder-side only (decoder proven far above, see Q2).
2^31-1 via encoder: infeasible, total D+L > MAX_SIZE=2147483647.
VERDICT Q1: no format ceiling visible to encoder; L5 misses=search lottery (proven: L9
finds same inputs); L9 finds to >=40M. Sharp cutoff: NONE on encoder side below 40M.

## 2. Q2 decoder enforcement — C13 exact, no absolute cap [MEASURED]
Boundary pairs (forge same-k, pre-verified chain; accept ret==total, reject ret==0):
- 4K Apple-L5 block: d=4101=dst ACCEPT (diff@dst), d=4102 REJECT. (+4089/2048 accept.)
- 33M Apple-L9 block, natural 2^25: d=33554433=dst ACCEPT, d=33554434 REJECT.
- 67M craft G23: 2^26-1/2^26/dst=2^26+1 ACCEPT, dst+1 REJECT.
- 268M craft G25: 2^28-1/2^28/2^28+1/dst ACCEPT (diff@dst), dst+1 REJECT.
- 1G craft G27: 2^30-1/2^30/2^30+1/dst ACCEPT, dst+1 REJECT.
- 2G craft G28 (k=28): natural MAX_SIZE-6=2147483641 ACCEPT+exact;
  d=2147483642=MAX_SIZE-5 ACCEPT; d=2147483643 REJECT.
Round-cap exclusions: 2^24 (L9 nat), 2^25 (nat+forged 2^25+1), 2^26, 2^28, 2^30 all ACCEPT
when C13-legal. d=0 unrepresentable (formula min 1) [INFERRED+validated formula].
VERDICT Q2 (OF-05): enforced maximum is RELATIVE, d <= bytes_written_so_far (C13),
exact boundary both sides at 6 scales 4K->2G. NO absolute cap below MAX_SIZE-5
(2147483642, max demonstrated accepted d). Theoretical max ~MAX_SIZE-2 (untested).

## 3. Q3 suffix_bits range vs enforcement [MEASURED+INFERRED]
k: min..max d: 0:1..8; 8:2041..4088; 9:4089..8184; 20:8388601..16777208;
21:16777209..33554424; 22:33554425..67108856; 23:67108857..134217720;
24:134217721..268435448; 25:268435449..536870904; 26:536870905..1073741816;
27:1073741817..2147483640; 28:2147483641..4294967288;
29:4294967289..8589934584; 30:8589934585..17179869176; 31:17179869177..34359738360.
- k=31 point: symbol->0xFF, implied d=17582522368 (2^34+), dst=67M -> REJECT 0. [MEASURED]
- k<=28 each accepted >=1 C13-legal value (k=28: 2147483641/42 @2G). [MEASURED]
- k>=29 min d (2^32-7=4294967289) > MAX_SIZE >= any dst -> always C13-reject. [INFERRED+arith]
- k-field-cap vs C13 for k>=29: indistinguishable via return code (both 0); no evidence
  of any k validation (all C13-legal k<=28 accept). Simplest model: no k check. [INFERRED]
- GAP: representable max 2^35-8=34359738360 vs acceptable max ~2^31 -> ~16x. [INFERRED]
VERDICT Q3: full 0..31 field parses (no cap found); enforcement is C13+MAX_SIZE only.

## Unresolved
- U1: L9 horizon shape H in (40M,44M]: lottery-steep-drop vs maxDistance-filter cliff.
  Needs D=42M x seeds. Encoder-side; does not affect OF-05 decoder verdict.
- U2: accepted d in (MAX_SIZE-5, MAX_SIZE-2]: needs ML<=5 k=28 craft at total=MAX_SIZE.
  2 above demonstrated max. Trivial extension, not run.
- U3: k>=29 reject path (field-check vs C13): black-box-indistinguishable (ret 0 both).
- U4: second Apple build (R3.41): all above single-build (macOS 27.0 26A428).

## Repro (this dir)
xcrun clang -g -O2 -o distmax_probe distmax_probe.c -lcompression
./distmax_probe gendup d.bin 33554432 4096 0 12345 && ./distmax_probe encsel d.bin d.lz 0xE09
python3 craft.py 10 268435449 16 22 c.lz c.bin   # 268M dst geometry, 51B stream
python3 lanes.py c.lz                             # must predict d==D2 + CONSISTENT
./distmax_probe decode c.lz c.out 268435475 && cmp c.bin c.out   # positive control
python3 forge.py c.lz 0 0 268435459 f.lz && ./distmax_probe decode f.lz f.out 268435475
