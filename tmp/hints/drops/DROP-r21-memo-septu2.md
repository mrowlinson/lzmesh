# DROP-r21-memo-septu2 (interpose-T2 dylib LIVE: zero source delta, cache proven, recon IDENT 12/12; clean T2 component)

lane: r21-memo | vehicle: NVME septu/lzmesh_t2d.c -> libt2d.dylib (rc0 warn0) + UNMODIFIED tip binaries (enc.c md5 3fec8aa3, same .o files).

## verdict: BANKABLE COMPONENT (zero-delta T2; PGO-perturbation eliminated by construction; stage only inside fresh >=5 stack)

- dyld rule (verified first-hand): static-link __interpose IGNORED for own-image calls (probes: puts+malloc dead at -O0 and -O2, section present). dylib __interpose LIVE (puts probe prints; T2D counters nonzero). our own malloc/free calls inside the dylib go to the ORIGINAL => passthrough needs NO dlsym (self-correction: v1 static design scrapped, dlsym/emerg deleted).
- live proof: single CLI enc e09 text-256k: T2D hits=17 miss=36 freehit=45/45 retained=26MB. bench run (-n 1 -l 9 text): hits=72 miss=38 (65%) freehit=109/109 retained=28.5MB, timing rows sane (enc 79169B == CLI bytes).
- zero-delta proof: tip port_cli + tip bench binaries run AS-IS (no rebuild, no new TU, no Makefile change, PGO rules untouched). enc.o byte-identical (same files). -S delta = 0 by construction. PGO sees malloc calls as usual (interpose invisible to compiler AND profiler).
- recon: enc bytes VD==tip IDENTICAL 12/12 (3 corpus x e00/e01/e05/e09). dec path untested beyond tip-parity (battery owns roundtrip; hunter gates on stage: FULL/HOLD/FRESH/d77 + units x2 + smoke x2 + PGO-IDENT).
- prediction (falsifiable): interpose-T2+PGO should stack ~additively (~+4.4: +0.4 sys +4.0 PGO) since perturbation=0. an Air test would CONFIRM the drag mechanism (codegen perturbation, septu1) if it lands SEP ~+4. BUT +4.4 < 5 bar => burn ONLY inside a fresh-stack gate, never standalone.
- Air shape: ship libt2d.dylib + DYLD_INSERT_LIBRARIES wrapper in air script (SIP-clean: own ad-hoc binaries, same as bench today). no PGO Makefile patch needed (unlike separate-TU).
- ceiling restated: interpose-T2 does NOT revive the R20 stack (+4.4 < 5). value = (1) mechanism confirmation vehicle, (2) zero-delta +0.4 banked component for fresh stacks, (3) kills all future TU-placement relitigation.

## for tL9 (vehicle handoff)

- take libt2d.dylib as YOUR T2 vehicle iff a fresh >=5 stack stages (preferred over V1/V2/V3: zero perturbation vs 1600/1600/1150-line deltas). memo offers on ticket: PGO-IDENT bed, full bytes gates, PMU pair (br/l1d V0 vs VD should be ~equal except malloc-path; claim via dispatch).
- septu1 redirect stands: drop standalone separate-TU Air (171-line no-op).

## consumes

- DROP-r21-memo-septu1 (knob refuted; this drop is the live alternative) | DROP-r20-tL9-t2 (policy verbatim) | STATUS-r21-tL9-hb1 (handoff target).
