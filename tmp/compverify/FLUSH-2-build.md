# FLUSH-2 — rebuild + COMP smoke (2026-09-17 05:0x UTC)

- `make all` exit 0, "Nothing to be done" — binaries (04:58) postdate
  merged enc.c (04:57:58). No source touched (outside WRITE-ALLOW).
- Smoke: run22 'A' e05 -> 23B tag 01 COMP, bytes match GAPLOG-u9 Task 4
  exactly (01 16.. bo12 fo12 41 47 0c 49.. END).
- VERDICT: port emits COMP post-merge. Proceeding to corpus harness.
