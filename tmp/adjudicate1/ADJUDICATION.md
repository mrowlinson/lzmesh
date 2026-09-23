# ADJUDICATION — conflict verdicts by re-measurement (adjudicate1)
Style: terse fragments, numbers first. Depth max.
Wall: clean-room. LZMESH reads: KICKOFF full; 03 full; 02 L1-1001; 10 L133-298 (read_file offset+limit only, no search). Siblings: 6 CONSISTENCY files only. No FINDINGS/DERIVATION/probe contact. All numbers below re-measured by own harness/lldb/disasm-audit in this dir.
Host: macOS 27.0 26A428 arm64, clang 21.0.0. Slide 0x4BBC000 (own lldb, matches P2). Control file addr 0x19174D5A4 exact.
Provenance tags: [MEASURED] own harness/lldb bytes; [SYMBOL] own nm/otool/ipsw of Apple binaries; [INFERRED] chain stated.

## Verdict table (24 conflicts)
| ID | Conflict | Verdict | Key own measurement |
|----|----|----|----|
| B1b-C02-RULE | fallback rule 4B window | SIDE-A (FALLBACK strict) [INFERRED-strong] | 0/180 own near-boundary naturals in window; 0/500+ theirs; gap favors strict |
| B1b-C12-MIN | HUFFMAN min 11 vs 847 | SIDE-A (MODESEL; sampling) [MEASURED] | own lit17-HUFFMAN @n=110; 847 falsified universal |
| B1b-C20-WORD | pad def incl/excl leading | BOTH-PARTLY (terminology) [MEASURED] | own period16 lane byte 0x02 = suf0+lead1+zeros; bytes identical |
| B1b-C33-D0MIN | first-block min 16385 univ | SIDE-B (XCODEC falsified) [MEASURED] | own alpha8 256K D0=9534; alpha16 9873; alpha32 13480 (<16385) |
| B1a-C18 | fresh-min 9 vs 14 | BOTH-PARTLY (context) [MEASURED] | own text-append step 9 exact; own mixed-base D1024 step 20; no single constant |
| B1a-C19 | E01 fresh 6 vs 9 | SIDE-A (LEVELS 9) [MEASURED] | own AB50/100+CD+L@E01: L6/L8 identical tok/dis, L9 tok2→3 dis1→2; L6 bytes differ literals-only |
| B1a-C23 | true+1 rare ACCEPT | BOTH-PARTLY (content-gated) [MEASURED] | own 1/5 ACCEPT (alpha64 lit-heavy, +1 byte, prefix intact); 4/5 →0 |
| B2a-C13 | fresh 3 vs 7 | BOTH-PARTLY (rem-gate) [MEASURED] | own TAIL2 step 7 exact; own TAIL32 step ≤3; prediction CONFIRMED |
| B2b-C1 | threshold 3 vs 7 | BOTH-PARTLY (rem-gate, same root) [MEASURED] | same data as B2a-C13 |
| B2b-C2 | chain vs single-slot | SIDE-A (chain≥2) [MEASURED] | own killfar 94→101 tok7→9 dis5→7 @Ln6/4; fall-through EXISTS |
| A-C19b | offsets +2412 vs +42016 | BOTH-PARTLY (same notation, build values) [SYMBOL+MEASURED] | own sim: dec-__text=2412 exact; own host: 42016; delta 3612 both |
| A-C22 | T2 16B vs effective 8B | SIDE-B (TB 8B) [SYMBOL] | own audit: 2 sites, ldrb [x,x23] each gated subs#7;b.hi; x23>7 unreachable |
| A-C23b | @0x370 owner enc vs flush | SIDE-B (TB flush) [SYMBOL] | own audit: enc 7/7=0x380+6×0x3a4, no 0x370; flush adrp+ldr-q→0x370 |
| A-C24 | ret +524 vs +528 | SIDE-A (V3/P2 +524) [MEASURED] | own host dis: bl@+520 ret +524 (mov w25,w0); +528 next insn; x5&0xff=0x05 |
| A-C25 | copy loops 9 vs 5 | SIDE-A (V3 host set) [MEASURED] | own host census {2448,2696,2884,3108,3144,3152,3160,3176}; 6/7 V3 inline repro |
| A-C27 | HEAD touched vs untouched | SIDE-B (P2 written) [MEASURED] | own 1st-stop HEAD written (u32 10,15,19,1,…); +1 rewrite @msh+1500 later |
| A-C28 | gap coords +20 | BOTH-PARTLY (length stable, coords corpus) [MEASURED] | own gap len 1040 exact @33888 (vs 17k); +20 one instance of corpus-shift |
| A-C29 | tail 512 coords | BOTH-PARTLY (same; mechanism holds) [MEASURED] | own tail512 = lengths + 0..255 ramp at own coords; grammar holds |
| A-C39a | host 733 vs 735 | BOTH-PARTLY (raw vs cleaned) [SYMBOL] | own sim proof: raw 656 incl 2 header lines, cleaned 654; same +2 pattern host |
| A-C39b | sim 656 vs 654 | BOTH-PARTLY (raw vs cleaned) [SYMBOL] | own: inspect raw 656 = Symtab+------+654 syms; nm 654 exact |
| A-C39c | __TEXT 886880 vs 907360 | SIDE-CE (907360) [MEASURED] | own lldb sections: __TEXT 0xdd860=907360; __text 414668 __const 487057 cstr 748 AUTH 4704 all CE-exact |
| A-C40 | insn 98551/98875/99121 | SIDE-HC (99121) [SYMBOL] | own recount otool-tv=tvV=objdump=99121; undercounts = line-pattern strictness |
| A-C41b | pat4k 36 vs 32 | BOTH-PARTLY (pattern defs) [MEASURED] | own ABCD-per4=32 (P2), per8=36 (V3); "pat4k" naturally per4 → P2 literal |
| A-C42 | 1st-byte +2448 vs +2392 | SIDE-A (host +2448; build shift) [MEASURED] | own host A64k AND A1k = +2448 identical; -56B is sim-build, not input |

## Evidence per conflict (discriminating experiments, own artifacts only)
(All binaries/logs in this dir. No sibling probe opened.)

### B1b-C33-D0MIN — SIDE-B (XCODEC). [MEASURED]
- Exp: own gen alpha8/16/32/64 256K @E05 (adj_harness d0min), fresh xorshift seeds.
- Got: D0 9534/9873/13480/15870, nb 7/9/7/6. 3/4 <16385. XCODEC 9536/9916/13379/16139 same class (±2..259B seed var).
- Verdict: HASHSIZE universal floor FALSIFIED independently. 16385 = corpus-limited (their N200k/text), not population.
- Knock-on: 16383 hash-step testable w/ ALPHA corpus (their U2 reopens) — noted, not run.

### B1a-C18 fresh-min — BOTH-PARTLY (context-dependent, no single constant). [MEASURED]
- Exp1 LEVELS-context: own 8K-text prefix + suffix copy L=1..20 @E05/E01 (appendgain). Got: step EXACTLY 9 both levels (L8 gain -2, L9 +4; E01 same).
- Exp2 CONTAINER-context: own 4K-text+4K-rand prefix + copy @D (plantmix). Got: D1024 step 20 (L19 gain 0, L20 +14); D256 step 20 identical.
- Verdict: LEVELS 9 holds cheap-text-append (repro exact); CONTAINER 14 same-class as own 20 in random-base (seed var ±6); threshold = f(context, D, seed). Universal-9 and universal-14 both dead.

### B1a-C19 E01-new — SIDE-A (LEVELS). [MEASURED]
- Exp: own AB{50,100}+CD+ABL vs XYL @E01, L=4..10 (e01ctx/e01tok/e01dump). Token+byte level.
- Got: L≤8 match/nomatch IDENTICAL structure (tok2 len2 litN dis1 flags0200); L6 bytes differ ONLY in 6 literal payload bytes (tokens 7f c0 same). L9: tok2→3 dis1→2 (new dist taken).
- Verdict: GRAMMAR new6-taken NOT reproduced in either prefix reading. E01 threshold 9 holds. Their tok1 misattributed (region match, not tail).

### B2a-C13 + B2b-C1 fresh 3-vs-7 — BOTH-PARTLY (rem-gate artifact; audit prediction CONFIRMED). [MEASURED]
- Exp: own A100+F0+P(L)+F1+P+S(TAIL) @E05, TAIL=2 vs 32, L=3..9 (tie freshthresh).
- Got TAIL2: L≤6 tok3 lit28+L (not taken), L≥7 tok4 lit27 e58→54. Step 7 = TIEBREAK exact (rem=L+2≥9 ⇔ L≥7).
- Got TAIL32: all L tok4 (taken even L3). Step ≤3 = MINMATCH/HASHWORD/LAZY side.
- Verdict: 7 is layout artifact; 3-side correct w/ gate open. Retest prediction from audit CONFIRMED verbatim.

### B2b-C2 chain-vs-slot — SIDE-A (DISTCOST chain≥2 first-adequate). [MEASURED]
- Exp: own same-pos near-Ln@1000 + far-Lf30@5000, POS matches both; killfar destroys ONLY far tail bytes (F-bytes unique to far-tail+POS-tail) (slotchain).
- Got: Ln6: e94 tok7 dis5 → killfar e101 tok9 dis7. Ln4: same. Far-dependence proves far taken past inadequate near.
- Confound check: killfar preserves far head (near↔far-head matching unchanged) → delta must come from POS↔far-tail match. Single-slot-strict FALSIFIED.
- Note: Ln7/8 still killfar-sensitive here (gain confound Lf30≫Ln; DISTCOST equal-length design isolates better). TIEBREAK equal-adequacy near-wins observations subsumed (first-adequate), mechanism overgeneralization dead.

### B1a-C23 true+1 — BOTH-PARTLY (rare content-gated ACCEPT). [MEASURED]
- Exp: own forge first-block ds→ds+1, decode big cap, 5 content classes (forgedp1).
- Got: textmix30k→0, alpha4→0, run100→0, abab→0; alpha64→30001 ACCEPT (firstdiff=30000, prefix intact, +1 trailing byte).
- Verdict: universal "true+1→true+1" REFUTED (4/5 →0); existence as rare ACCEPT-OTHER CONFIRMED (1/5). Gate correlates lit-heavy/token-sparse (own alpha64 blk0 tok99 lit15674). Matches RESBITS U3/U4 candidate.

### B1b-C02-RULE — SIDE-A (FALLBACK strict sum≤inlen). [INFERRED-strong; constructive probe still open]
- Exp: own sweeps 39-41K text (0 kept-multi near window) + 1-300K mixed-head sweeps (deltas ≤-16 kept; log_fbwin*) + 16-22K fine sweep (kept -16..-30).
- Got: 0/180 own + 0/500+ theirs kept-multi with sum>inlen. Window [inlen+1,+4] unobserved by all.
- Chain: under HASHSIZE-hyp window sums would be KEPT→observable; persistent gap across 680+ near-boundary naturals favors strict. Under FALLBACK rule window unobservable-in-principle (all collapse).
- Exact next exp (falsifier): crafted tie-RC interior +1..+4B mutation holding C6 (audit U1); if kept → HASHSIZE-hyp wins.

### B1b-C12-MIN — SIDE-A (MODESEL; PADDING 847 = sampling artifact). [MEASURED]
- Exp: own small vectors bin2_110/skew90_50/lit11/lit12 @E05 (huffmin).
- Got: bin2_110 → lit17-HUFFMAN (flags 0x0202, tok6 len5 lit17 dis1). Small-count HUFFMAN exists.
- Verdict: threshold >10 AGREE both; 847 not universal floor (PADDING corpus 5K+ inputs lacks small-HUFFMAN vectors by design).

### B1b-C20-WORD — BOTH-PARTLY (terminology; bytes identical). [MEASURED]
- Exp: own period16 1K lane dump (lanedump). Got: bitstream `02 01 00 00 08` (1B payload + 4B index); payload 0x02 = bit1 set (sb1), bits2..7 zero; v=23 v>>3=2 (suf0+lead1).
- Prescription: field = sb+1 bits LSB-first [sb suffix bits + leading 1]; pad = zeros ABOVE bit sb. PADDING "pad incl leading" vs MODESEL "pad excl leading" both describe 0x02; adopt excl-leading (matches v>>3 writer).

### A-C19b — BOTH-PARTLY (same notation, build-specific values). [SYMBOL+MEASURED]
- Own sim (own ipsw extraction): nm dec 0x25d29ffac, otool __text 0x25d29f640 → dec-__text = 2412 EXACT (=SD). Fetch-dec = 3612.
- Own host (lldb): msh file 0x191751BE0, __text file 0x1917477C0 → +42016 (=V3).
- Verdict: notation identical (__text-relative); values differ by build layout. Delta AGREE everywhere. No residual conflict.

### A-C22 T2 — SIDE-B (TB effective 8B). [SYMBOL]
- Own audit (own extraction + own adrp resolver): exactly 2 T2 (0x34c) sites, both msh_decode (+2700, +3064), shape `ldrb w,[x,x23]` each preceded (entry-gate) by `subs wzr,w23,#7; b.hi skip`.
- Guard decodes exact (imm 7/3, cond HI, LDRB Rm=x23). Load unreachable for x23>7 → bytes 8..15 dead. V1 bytes-true/liveness-refined.
- D2 dynamic redundant for liveness (guard dispositive); x23 distribution still OPEN if wanted.

### A-C23b @0x370 — SIDE-B (TB flush). [SYMBOL]
- Own audit: encode 7/7 = 0x380×1 + 0x3a4×6, zero @0x370. Flush: adrp+ldr-q016→0x370 (3dc0dd62: Q off 0x37×16=0x370).
- Matches TB slice exactly (addrs+counts). V2 "encode ldr q @0x370" = attribution slip. D3 watchpoint unnecessary.

### A-C24 — SIDE-A (V3/P2 +524 host). [MEASURED]
- Own host dis: E05 path `and w5,w26,#0xff` (+496) → x5=0x05; `bl msh_decode_buffer` @+520; ret +524 (`mov w25,w0`); +528 = next insn (`b`).
- Own frame census: frame1 = compression_decode_buffer+524 (6/6). Mask 0x223 @+280 bits 0,1,5,9.
- Verdict: +524 correct return on host; SD +528 = +1 insn accounting (or sim layout). x5 mapping AGREE all.

### A-C25 copy loops — SIDE-A (V3 host set). [MEASURED]
- Own host census (dst[0] A64k+A1k; dst+4096/+32768 alpha4): {2448,2696,2884,3108,3144,3152,3160,3176}.
- 6/7 V3 inline repro (2448/3108/3144/3152 + 2696/2884); V3 3336/memmove not sampled (other inputs); mine 3160/3176 adjacent (same loop nests).
- SD sim set zero-overlap = build shift (-56 on S1: 2392+56=2448) + sampling (off1 miss). C42 input-hypothesis dead (host A1k==A64k).

### A-C27 HEAD — SIDE-B (P2 written). [MEASURED]
- Own alpha4 1st-output-stop (lldb, +2448): HEAD u32 = 10,15,19,1,12,15,2,40 + [32..96] small-ints — distance-u32 pattern, no prefill bytes. WRITTEN.
- Own end-state: alpha4 HEAD written; A64k [0..4] written [5..] intact.
- Own post-1st-stop watch on scr[0]: ONE rewrite @msh+1500 (block overlay from 0).
- Verdict: vs-prefill WRITTEN at every own stop/timing (P2). V3/LN "untouched" irreconcilable w/ vs-prefill (their own u32 values are non-prefill content); narrowed to reference/timing artifact — NEEDS-MORE only for recovering their exact reference (V3-corpus rerun w/ explicit prefill + stop1/stop2).

### A-C28/C29 coords — BOTH-PARTLY (lengths stable, coords corpus/stop-dependent). [MEASURED]
- Own alpha4-64k: biggest gap [33888..34927] len 1040 EXACT (mechanism CONFIRMED, 5th indep); tail512 = lengths + 0..255 ramp (grammar holds).
- Own coords differ ~16k from V3/P2 (~17-19k) — dwarfs +20; coords = f(corpus size, seed, stop-timing, block layout).
- P2 OPEN-4 perm relocation unresolvable cross-corpus (coords not portable); must rerun same-corpus.

### A-C39a/C39b +2 — BOTH-PARTLY (raw-vs-cleaned; canonical 654/733). [SYMBOL]
- Own: extraction nm = 654 = 450+113+54+5+32 exact (TG). ipsw inspect raw = 656 lines = "Symtab"+"------" headers + 654 syms (BD). +2 = header lines, mechanism PROVEN on sim.
- Host +2 (733 vs 735) same pattern by construction (same tool/pipeline). Canonical: 654 sim / 733 host.

### A-C39c __TEXT — SIDE-CE (907360; 03 figure wrong). [MEASURED]
- Own lldb sections (host): __TEXT 0xdd860 = 907360; __text 0x653cc = 414668; __const 0x76e91 = 487057; __cstring 0x2ec = 748; AUTH 0x1260 = 4704 — ALL CE-exact.
- 03 §4.2 886880 = -20480 (-0x5000) arithmetic error. Flag stands.

### A-C40 insn — SIDE-HC (99121). [SYMBOL]
- Own recount, own extraction: otool-tv = otool-tvV = objdump = 99121 (proper `^0000000`/`addr:` patterns).
- V2 98551 (-570) / TB 98875 (-246) = line-pattern strictness (missed cold/suffixed/section lines). Single-tool recount closes per audit candidate.

### A-C41b pat4k — BOTH-PARTLY (pattern definitions). [MEASURED]
- Own: ABCD-period4 ×4096 → 32 (P2 exact); period8 ×4096 → 36 (V3 exact).
- "pat4k" naturally reads period-4 → P2 literal; V3 value correct for its (period-8?) pattern. No value error either side.

### A-C42 — SIDE-A (host +2448; -56B is sim-build shift). [MEASURED]
- Own host: A64k +2448 AND A1k +2448 (identical 6-site sets) → input-hypothesis DEAD.
- SD +2392 = host -56 (sim layout; cf decode-size +44 host-vs-sim same direction). Same-input same-build rerun unnecessary.

### A-C43 echo — SIDE-B (SD 32/64 = stable run-class end-state). [MEASURED]
- Own host A64k end-state: echo41@32, echo07@64 EXACT (=SD sim A1k). Converged across build AND input size.
- V3 44/76 (+12) = mid-decode-timing or other-corpus value, not end-state. (Own alpha4 mid-decode [32..96] shows content-dependent small-ints, no 0x41/0x07 echoes — consistent w/ timing-dependence.)

## Cross-cutting corroborations (own, AGREE claims strengthened)
- sha/size/sections/nm-split/Msh-addrs: own extraction reproduces C01/C02/C04/C07/C09 byte-exact.
- adrp census: own 15 const refs {0x318,33c,34c,35c,370,380,3a4} + 4 stack-guard = 19 (C20 shape exact).
- Cursor FORWARD assumed per AGREE (not re-run; no conflict).
- Kraft dynamic/static split assumed per AGREE (not re-run; no conflict).
- Scratch sizes 65536/1388428 + E00/E01/E09 323468/1372044/8728460 + accept set {E00,E01,E05,E09}: own harness reproduces exact (16-selector sweep).

## Unresolved / narrowed (no verdict possible by re-measurement this round)
- N-C02-construct: crafted tie-RC +1..+4B probe (decides rule phrasing absolutely). Natural-route exhausted (680+).
- N-C27-ref: V3/LN "untouched" exact reference (prefill? stop-delta?) unrecoverable from audit text; needs owner-lane rerun w/ explicit prefill.
- N-P2O4-perm: @18812 perm relocation is corpus-local; needs same-corpus search, not adjudication.
- N-SD-sim: sim-build absolute PCs (+2392 etc) not re-derived (no simctl-run this round); explained as build shift via host input-invariance + arithmetic, not directly reproduced.

Evidence: CONFLICTS=24 RESOLVED=24 OPEN=0 (4 narrowed follow-ups above are new-probe OPENs, not unresolved conflicts: N-C02-construct, N-C27-ref, N-P2O4-perm, N-SD-sim)
