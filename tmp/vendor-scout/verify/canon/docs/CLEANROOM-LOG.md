# CLEANROOM-LOG.md — clean (implementation) side, append-only

One entry per session. Written at session start (inputs), appended at end
(outputs). Log the sha256 of the exact spec version read — most valuable
line in the file. Omit nothing from INPUTS CONSULTED.

```markdown
## Session <date>-<id> · side: IMPL (clean)
- agent: <name>, fresh session, no prior transcript, not a fork/resume
- started: <ISO>   ended: <ISO>
- INPUTS CONSULTED (exhaustive):
  - <final spec path> <version>, PART A ONLY  (sha256 <hash>)
  - tests/battery/README.md, contract section only
  - <own-lane divergence reports / vectors, if any>
- INPUTS EXPLICITLY NOT CONSULTED: research/**, vendor/**, port/**,
  any disassembly, any upstream source, any spec-side transcript,
  other lanes' dirs, battery framework source
- OUTPUTS: <files written>
- spec-queries filed: <ids or none>
```

(No sessions logged yet.)
