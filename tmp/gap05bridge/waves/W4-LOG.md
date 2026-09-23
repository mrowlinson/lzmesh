# W4 LOG — TRACE-B (30 traces + 4 OPINION). Flushed post-run.
E=msh_decode_buffer __text+42016. EE=msh_encode_buffer __text+45952. H=HuffmanBufferDecodeWithLengths.

## S4a (11)
- P1: E+27652 = HuffmanBufferDecodeIO+496 (Kraft/table path). CLOSED (W3-OPEN shut).
- P2: H dis 572 instrs: rbit x1 (+648 w13,w26), clz x8 (+872..+1128), orr x16, bl x2 (mm + cold-8040). FetchStream 60 instrs: 0 rbit/clz/orr, bl x3 (mm, 9f90=memset, IO). CLOSED.
- P3a R02-enc: 4 lane-end bytes x1 hit each, same PC (_platform_memmove+184, lane-concat bulk). Bytes [61,05,52,bb]. CLOSED.
- P3b L0-enc: same shape (1 hit/byte, same PC). Bytes [0d,01,02,17] zero-pads. CLOSED. => pads fixed pre-concat (scratch stale); flush just copies.
- P4 fetch order: R02 864(lit121,HUF)->896(tok423,HUF)->928(len7,RAW)->960(dist411,HUF); T08 3 blocks x4 (counts/modes match parse exactly, incl b3-len-HUF x4=2). S3.6 CONFIRMED. x2=buf ptrs => u8 order dsyms,len,lit,tok consecutive; u32dist @base+0 (R02: 0x680 gap math). S4.2.e order CONFIRMED. (First P4 run VOID: StepOut corruption, order claim withdrawn, x3 values stood.) CLOSED.
- P5b w10max: K01 w10 0..10 (maxlen10 dynamic); M00 2 codes (max1). CLOSED. (P5-args-track-maxlen VOID: FetchStream args lack maxlen; maxlen in-stream.)
- P6 msh-clz count R02: 208 = 26x8 (411 dists -> 26 suf-batches x8 lanes). S3.5.b CONFIRMED. CLOSED.
- P6b huff-clz count R02: 264 = 33x8; 33 = packed(2+3+2) + sym(4+11+11) batches. S3.5.a batch-40 CONFIRMED (packed + syms). CLOSED.

## S4b (3)
- B1: pre-run br-set -a 0x19630e77c (hot PC): SILENT exit0. Reproduced. CLOSED (artifact, not decoder behavior).
- B2: post-launch file-off br same PC: FIRES (W3: x2=2). CLOSED by ref.
- B3: memmove census K01 (two-phase): 10 hits, callers H+552 (lens 4,8,10,20,40 doubling x2 tables) + IO+168 (0x10). Doubling = table replication; restart = meta+main. CLOSED. (First B3 VOID: startup memmoves, cap spent pre-main.)
- host-L0 := memmove TEXT region (defined; CR-guess flagged). No silence in-decode.

## S4c rbit (5)
- Decoder rbit (H+648) x22: R02x10 + K01x6 + T08x6. w26 = MSB-aligned canonical base, w10 = length (0,1,2..), w13 = reversed. Prefix shared (0,8000,c000,e000..), content-divergent (K01 s4-5: e400/e800). CLOSED.
- K01 w10 reaches 0xa; M00 2 codes. (above)
- Encoder rbit 22-site census E05: 6 hot (+756x1,+832x2,+1288x5,+1920x19,+1988x19,+2600x14; cap60) + 16 cold. E00: ALL 22 COLD (0 hits). => enc-rbit tied to matches (L0 lit-only needs none; L0-Huffman table built rbit-less or static). CLOSED census; 22-mapping OPINION-OPEN (E01/E09 + match sweeps future).
- huff-clz K01: 2 hits (in 0x81fd807d/out32, 0x8b93../out8). Symbol refills live in H (S3c refinement). CLOSED.

## S4d orr (2)
- D1: 8 sentinel-orrs (+1100..+1436, dst x5,x6,x7,x19,x21,x22,x23,x24) on D07: 8 hits x1 each, all post topbit=1 (win|0x8000..). CLOSED.
- D2: +1060 orr w10,#0x8 on R02: ONE hit (0x190->0x198). Single-fire init flag. CLOSED (role sub-OPEN).
- Note: x10-ladder +1500..+2204 (15 sites, imm 1,2,3,4,?,6,7,8,?,?,?,c,?,e,f) unsampled (OPINION: lane/count dispatch).

## S4e mem-compare (2)
- E1: decoder imports = memmove only (no memcpy): +608 RAW (x2=ds), +2972 literals (x2=Lr incl 0-len), H-table replication, Fetch-REPEAT via memset (9f90=_platform_memset; D6 args dst,d6,1). Encoder: memmove (concat+4) + bzero (8090=__bzero, +428/+460). 8040-stub cold (R02 only; probably unreachable). CLOSED except 8040-target (OPEN cold).
- E2 overlap: RAW K=2 PASS (memmove-safe); COMP K=2 ret0 (src clobber->reject); COMP K=100 PASS (control). CLOSED. GAP-06 handoff (in-place/overlap UB).

## S4f V-words := table-base u32[0,1,2] (defined; CR-guess) (3-in-1 run, 15 hits)
- Writers: H+660 (table) + memmove bulk. word0: 1->5020001->5020003->61050003->61050001; word1: 0->1->7030001->7032004->6f052004->6f052001->6f050001->61050001; word2: 0->5020001->5026c03->68056c03. Convergent replication. CLOSED.

## WHY OPINIONs (4)
- WHY-16: no single root. Instances: NEON-16 copy sites (+2692 loop, +2880 w/ cmp-17 gate); suffix batch-16 (P6 26x8); MshCopyFirst16 (name); S5.4.d /16; 16B table-hole @2144 (align); u16 entries. OPINION: 16 = vector width (copies) + 2x8-lanes (suffix batch); others coincidental alignment. Evidence above.
- WHY-3-checks: candidates: (a) 3 epilogue entries 3552/3556/3560 (CONFIRMED distinct: Kraft/C13/count0->3552; C17->3556; C6/C7->3560; cleanup depths); (b) header/footer/replay phases. OPINION: (a) favored (measured), (b) compatible. CR-meaning unpinned.
- guard: OPINION: guards unreachable by construction. Evidence: S3e 4/4 clean (src+scratch PROT_NONE, incl C7-edge 1B-tail + big + reject + trailing); C7 strict (W3 split); S4.2.e totals exact (W2); lookahead-within-remaining. Guards = port-harness UB detectors only (decg pattern).
- trigger (PADDING): OPINION: trigger = any pre-final write to scratch lane-byte: (i) test4-speculative Huffman (counts-restored, bytes-kept) PROVEN possible (Q00/T03 dirty + rollback design); (ii) multi-HUFFMAN sequencing residue (R02/T05 dirty w/o test4) MECHANISM-OPEN. Single-memmove concat (P3) => stale fixed pre-concat. Port: emulate (i) + iterate (ii) vs R02/T05/Q04 vectors. Future: scratch-lane encode watchpoints (needs enc lane layout).
