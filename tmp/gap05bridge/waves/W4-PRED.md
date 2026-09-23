# W4 PRED — TRACE-B (19 traces + 4 OPINION). Committed pre-run.
Base E stable. No CR context: V/A1/WHY items independently defined below; guesses labeled.

## S4a PADDING-trigger/static/ib-maxlen-batch (6)
- P1: E+27652 symbol lookup (W3-OPEN Kraft-path routine). Pred: named Huffman*/Msh* helper.
- P2: dis HuffmanBufferDecodeWithLengths + MshDecoderFetchStream (sizes, rbit?/clz?/orr? census via own grep). Pred: rbit found HERE (0 in msh_decode_buffer) else encoder-only.
- P3a/b: ENCODER pads: map compression_encode_buffer->impl (s0e), then output-lane-pad write-watch during R02.in encode (expect writer PC = flush/store, value nonzero-stale) + L0-clean control (expect masked/zero writer). Pred: distinct writer behavior R02-vs-L0.
- P4: FetchStream x4 call order: br E+864/+896/+928/+960 on R02, hit order + x0-x3/ret. Pred: 4 hits in call order (lit,tok,len,dist per S3.6), args vary by substream.
- P5: maxlen sweep: same 4 brs on M00(max1)/K00(max2)/K01(max10): 12 hit-arg sets. Pred: an arg/ret tracks maxlen (1/2/10).
- P6: clz-hit total on R02 uncapped (expect 26 suf-batches x 8 lanes = 208/site-cluster? count all-8 sites). Pred: multiple of 8 near 208.

## S4b watch-silence + host-L0 (3)
- B1: br-set -a PRE-run on E+2972 (known-hot): pred SILENT (W3 NOTE reproduced).
- B2: same br POST-launch (file-off): pred FIRES (x2=Lr).
- B3: br _platform_memmove census on K01: pred >=2 hits (+2972-literal + table-fill). host-L0 := memmove region (defined; CR-guess flagged).

## S4c rbit base/w10 (3)
- C1: rbit census P2-result. If in decoder helpers: C2 = 22 samples base/w10 across K01/R02/T08. If absent: C2 = encoder-TEXT rbit census (dis msh_encode_buffer), C3 = verdict (decoder-rbit OPEN/encoder-only?). Pred: rbit in Huffman-helper (table-reverse) with w10 = len/index.

## S4d orr-PCs (2)
- D1: 8 sentinel-orrs (file-offs from full-28 list) br on D07 (1 suf batch): pred 8 hits, val = win|0x8000000000000000.
- D2: orr w10+1060 x5 samples on R02. Pred: w10 small int (lane idx? shift?).

## S4e A1-x3 mem-compare (2)
- E1: import census: only-memmove (7 bl: 4 Fetch + 2 mm + 1 cold-stub). Verify 0x19cca8040-target if hittable else cold-OPEN. Pred: no memcpy import.
- E2: overlap behavioral cell (dst=src+2, RAW R00-shape): pred CORRECT output (memmove-safe). GAP-06 handoff note.

## S4f V1/V2/V3 := table-base u32[0,1,2] (defined; CR-guess flagged) (3)
- F1/F2/F3: write-watch each word on R02: hit counts + writer PCs. Pred: word0 multi-phase (init+fill+mm), words1-2 fewer.

## WHY OPINIONs (4 records, W4-LOG)
- WHY-16, WHY-3-checks, guard, trigger: evidence + candidates + verdict.
