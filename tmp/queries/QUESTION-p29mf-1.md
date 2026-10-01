# QUESTION-p29mf-1: run-interior insert visibility (byte-safe run-skip threshold?)

lane: p29-mf | base: lanes/lane-4 @25236985 | step: B (run-skip probe)
need: BEHAVIOR beds + numbers, hardest first:
  (a) longest taken-match/run length L where span-INTERIOR writers are
      provably never read by a later oracle query (any level, esp e09/e05);
      i.e. is there a byte-safe "no hash/insert on run interior" threshold?
  (b) or ONE proving cell where a run-interior writer IS read (kills run-skip).
shape: e09/e05 long match taken at m len L>>8 (dist-1 run and dist>1);
  later query Q whose only port-candidate is interior pos in (m, m+L);
  oracle TAKE@Q with dist == Q-interior (read proven) vs MISS (unobservable).
tried: H1 C beds span visibility only at SHORT spans (d72, 12/12) — silent
  on long-run interiors. P4 probe: extends avg 7.3B, len>=16 0.1% on bench
  corpus — long runs rare there; battery unknown. Store-diet family dead
  (P25/P27/P28) but those were slot-overwrite diets, not run-interior skips.
exhibits: HINT-P23-DIRTY-SEARCH V8 (run-skip 8 insn, NO hash/insert;
  zeros-256k cost = table-clear-bound) + V5 (periods flat ~95us any dist).
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored.
