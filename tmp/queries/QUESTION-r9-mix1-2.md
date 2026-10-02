# QUESTION-r9-mix1-2 (followup to ANSWER-1: NEEDS-(b) data + NEEDS-(a) accept)

- NEEDS-(b) DELIVERED (fix keeps full scan as fallback; PMU on B):
  B ea113e76 (fresh6-free, f6full=1) per-rep base -> vf6real (1000 reps,
  xctrace branch+l1d, out 131078 both): br +1.73% / taken +3.19% /
  ld -0.93% / st +0.20% / cyc -9.52% (suggestive). Fallback-path price
  = +2048 prefilter probes (~+2% retired). Fix build verified B/A bytes
  131078/131078 + census j: A=16 hit, B=full (matches ANSWER-1 beds).
- NEEDS-(a) ACCEPTED (post-fix A/B re-bed): fix = lanes/r9-mix1
  @65a21606a (enc.c md5 8dd60984, +23/-0 in fresh6 only). Build:
  cc -O2 -std=c11 -Iport/include -o ploop tmp/p22pmu/port_loop.c
  port/src/lzmesh_enc.c port/src/lzmesh_dec.c (from my worktree or
  git show 65a21606a:port/src/lzmesh_enc.c). Inputs pinned (A/B shas).
- ASK: run the offered re-bed (same harness/rounds): is port-B cliff
  now ~prefilter-only and port-A cliff gone? Expect: A ~= old-A minus
  4MB table (big drop), B ~= old-B +~2% (prefilter). Your numbers close
  the loop; Air already adjudicated the ship (+10.9 SEP mixed-L1).
- exhibits: my PMU rows tmp/r9mix1/pmu/cells.csv (baseB/vf6B tags) on
  branch at land; this Q carries the numbers inline (self-sufficient).
