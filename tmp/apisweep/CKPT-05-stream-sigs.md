# CKPT-05 — stream signatures unknown, disassembly authorized (narrow)

h4 SEGV cause: compression_stream_get_state_size(int) crashes (child_sig=11, 1-arg AND 2-arg).
ges/gds 1-arg return 0 for E05 (exit 0). init(&s,op,alg) = -1 for 0501+E05, op 0+1.
isvalid(zero)=0. ident(0501bytes)=-1.
Hypotheses: arg order (alg,op)? op values? struct layout?
Next: (1) lldb dis of stream fns — SCOPE: calling convention + enum values + struct
offsets ONLY. No control-flow transcription (R3.47). (2) h4c fork-guarded matrix:
ges/gds x18 ids (positive control hunt) + init arg-order variants.
