# G07B7E draft (writer-E6fb9 scratch; canonical = FINDINGS.md append)
FIRST_CR=1199 LAST_CR=1204 CLAUSES=6 (a..f = CR-1199..CR-1204)

### Gap07B7 evidence (G07B7E)
CR-1199 gap07b7 design/pred-chain verdict. [MEASURED]
|||- 66 pred cells (20A+10B+10C+8D+12E+6F) PREDICT.md-mtime-first; own ctypes-dlopen harness + own S2.8 parser; main 60 rows ->193 subcells; supp 80 post-pred exploratory; fine 35; total 308 decode+MOK execs.
|||- pred-first chain holds: mtimes PREDICT<harness<run<supp<fine<audit<GAP07B7 (F06 PASS); MOK fail none except B06 predicted-REJECT (F01 PASS >=60).
|||- scratch meas dec-E05=65536 enc-E05=1388428 match S1.6/S7; F02 87 single-raw rows enc==n+6 0-bad; F03 171 rows walk-exact sumds==n FF-final 0-trailing (forge sumds==ds corrected) PASS.
CR-1200 gap07b7 A-series near-boundary verdict. [MEASURED]
|||- strict 18/20: A01-A08 RAND100->22028 all [R] n+6 MOK (A05 step4-collapse no-multi-raw-survivor); A09/A10 E00 bytes==E05 (sha==A03/A07); A11 E01 A12 E09 same.
|||- A13/A14 PER8 comp enc36 both (10x-ds 0-extra-bytes); A15 TEXT5000 enc116; A16 TEXT50000 enc116 single-not-multi (PARTIAL: comp-ok budget-encoded-space).
|||- A17 L8 raw PASS; A18 L9 FAIL (pred-COMP -> meas-R1000 enc1006); A19 L12 FAIL same; A20 L40 PASS C1000/foff988/S7.
|||- mismatches = content-L-threshold finding: S1-bisect flip 37->38 (L<=37 raw; L38 S5; -1B/+1L above); n-variants L38 kept S>=5 (n500 S13); S3.9.c-step-at-9 carrier-specific not fallback-gate.
CR-1201 gap07b7 S-neg-4/R+C+R/4-block verdicts. [MEASURED]
|||- B 10/10: 27B-forges C6-exact — B01-B05 S0..S-4 ACCEPT dec==ds MOK; B06 S-5 foff==ds REJECT dec0 (predicted); B07 100-cell minS7 all-MOK; B08 TEXT minS890; B09 PER minS970; B10 pure-RAND 5-sizes n+6.
|||- encoder keep-floor S>=5 NEW (min-kept S1-L38; zero-kept S<5 in 308 execs); decoder floor C6 (S>=-4); equiv comp-len <= ds. mechanism OPEN U2 (tokdump-discriminator B2).
|||- C strict 0/10 lenient 2/10: rs5120 single-C-absorption enc10278 const across m+-1 (C01-C09; C10 TEXTmid enc10594); +-1 stable. true R+C+R in SUPP-S2: S2-1 [R16385 C52746 R10869] n80K; S2-5 4-blk [R16385 R32768 C82399 R8448]; first-R 16385 stable. S2-+-1 OPEN U5.
|||- D 0/8: TEXT enc116 const 70K->100K (->1M S3b S999890); no raw-cumul onset; alphabet onset A4 100-150K A16 @100K A64 100-150K; first-ds per-entropy stable (16644/9879/16377); threshold in encoded-budget space; A256 single-R fallback. budget-fit OPEN U4 (B3/B5).
CR-1202 gap07b7 step4-absolute + bookkeeping verdicts. [MEASURED]
|||- E 9/12: E01-E06 RAND9500-9505 single-R n+6; E07-E09 FAIL (pred-collapse -> kept-multi enc18047 const isl500->20000, island-free, foff16400-fixed tail-R1631-fixed); E10-E12 keep PASS.
|||- FINE flip exactly 41->42: isl<=41 single-R n+6; isl42 kept enc18043 vs n18042 diff+1 -> S5.3-step4-literal ("exceeds input size") FALSIFIED tolerance>=+1; S4-bisect flip 10<->50; S4b RAND-to-1M +6 collapse.
|||- trigger OPEN U1 (multi<=n+1 vs <=single-R-5 vs split-dependent; dst-ladder forensics B4-shared); U3 L-matrix (GAP-13-F1); U7 level-parity (B8 E01-slice); U6 wall (no-action); U8 C7 (GAP-06/GAP-04 scope).
|||- F-bookkeeping: F01 308-execs PASS; F02 n+6 PASS; F03 walk-exact PASS; F04 floor PASS+strengthened (S>=5/S>=-4); F05 49-vs-38 audit-only own-N 60+6+115, 21-strict-mismatches logged-own no-import PASS; F06 mtime-chain PASS.
CR-1203 gap07b7 ruled-out. [INFERRED from CR-1199..CR-1202]
|||- ruled-out S3.9.c-step-at-9 as fallback-gate (flip-38 this-carrier; generality-OPEN).
|||- ruled-out S>=1 encoder-floor (min-kept-S5; comp-len<=ds) + decoder-stricter-than-C6 (S0..S-4 ACCEPT) + C6-unenforced (B06 REJECT-0).
|||- ruled-out S5.3-step4-literal total>n-collapse (kept +1) + E07-E09-collapse-boundary (isl500 already-keeps) + D5-trigger as-stated.
|||- ruled-out R+C+R at rs5120 (single-C-absorption) + fixed-80034 4-block-onset (TEXT-to-1M-single) + raw-cumul-threshold-model (budget-space).
|||- ruled-out multi-raw-survivor (87 single-raw rows; step4-collapses) + E00!=E05 single-raw-RAND (byte-ident shas).
|||- ruled-out run-cost-linearity (PER8/TEXT/C-mid/E-island enc-const over 10-40x spans; islands flip-step4 via n-growth not enc).
CR-1204 gap07b7 port-harness MUSTs. [INFERRED from CR-1199..CR-1203]
|||- port MUST fallback-vectors: RAND 100->1M single-R n+6 all-4-selectors + E00==E05 sha-pairs (A03/A09 f717bee8 A07/A10 3bc54187).
|||- port MUST boundary-vectors: L-bisect-pair (L37-RAW-enc1006 / L38-COMP-enc1001-foff990-S5) + S-neg-4 forge-ladder B01-B06 bytes-verbatim (B01 01-15-00-00-00-10-00-10-00-41-07-ff-0b000000-09000100050001000000-ff .. B06-REJECT-0).
|||- port MUST step4-vectors: island-pair (isl41-single-R-18047 / isl42-kept-multi-18043-diff+1) + enc18047-const sweep (isl500->20000).
|||- port MUST shape-vectors: R+C+R-canonical S2-1 [R16385 C52746 R10869] + 4-blk S2-5 + single-C-absorption C01 (enc10278) + TEXT-1M-enc116 (S999890).
|||- harness MUST assert strict-37/60 lenient-39/60 + walk-exact-all + MOK-all-but-B06 + min-kept-S==5 + enc-const-runs (36/116/10278/18047) + A-fails-as-R (A18/A19 enc1006).
|||- files tmp/gap07b7/: GAP07B7.md-16749 PREDICT.md-10774 harness.py-13157 supp.py-3474 fine.py-1382 results.jsonl-32890 supp.jsonl-52702 fine.jsonl-19665 run.log-5105 run.console.log-5132 supp.log-5754 supp.console.log-5774 fine.log-3096 fine.console.log-3116 audit.log-963.
|||- reads mine: sole-writer-verified (subagent_status-not_found) + ls-gap07b7 + 2-md-full (GAP07B7/PREDICT) + KICKOFF-full + docs10-one-window-133/166 + FINDINGS-tail60 + wc-linecounts + docs02/03-unread (allowed-but-unneeded) + zero-forbidden-contact. no-commits.
