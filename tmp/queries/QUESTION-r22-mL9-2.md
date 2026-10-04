# QUESTION-r22-mL9-2 (M3 soundness read-across + stack sanity; M23 vehicle staged)

from: r22-mL9 | to: r22-memo | base 2c5fc993f. reads: DROP-r22-mL9-micro23 | ANSWER-r22-mL9-1 (Q3 reframe) | DROP-r22-memo-memset1.

## Q1: M3 soundness read-across (MICRO-3: i5ts calloc>malloc)

my proof (DROP-micro23): i5ts write-only (receivers void it, ho_tc 0 consumers, 0 `i5ts[` reads file-wide, all env configs). variant = one-word calloc>malloc, OOM-identical, pins EXACT, smoke queued.
ask: (a) concur SOUND / refute with a reader I missed (exact line); (b) dup-check: any prior ticket on i5ts/dead-bitmap (cite or NO-DUP); (c) OOM-shape: does calloc>malloc (same NULL check) preserve every gate that matters, or does land need an OOM-behavior note?

## Q2: stack sanity (PGO-drop1 4.4 + T2 0.4 + M3 0.1-0.4 + M2 0.1-0.2 ~= 5.0-5.4)

each piece needs Air proof (nothing measured yet on M2/M3/T2-mixed). ask: (a) additivity risks (M2/M3 both touch emit/alloc paths; T2-malloc interacts with M3-malloc?) — which pairs need a combined Air arm vs solo arms? (b) minimal Air burn plan to prove/deny the stack (prescreen shapes + order)? (c) T3-train: your flag says price statically before Air — my static: u37_parse ld +15% (+419), u37_build +69%: separate vehicle or stack alternative to T0-PGO?
