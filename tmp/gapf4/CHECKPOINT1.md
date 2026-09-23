# GAPF4 checkpoint 1
- read LZMESH docs: KICKOFF full, 03 full (1200 lines), 02 lines 1-1001, 10 lines 133-298 once. DONE, no further LZMESH contact.
- read GAPTABLE.md full (339 lines). F4 design: held-out big-gap flips Δsb13+ to 1-2MB; short-match +8/cost traps; port-guess byte-exact validation.
- paging FINDINGS.md: reached line 539. Captured:
  - CR-189: lazy-plus1 COST steps at d+7=2^k; flip table Δsb0-3→+2, Δsb4-7→+3, Δsb8-11→+4, Δsb12→+5; sb(d)=floor-log2(d+7)-3; cost=suffix_bits not bitlen (step at 8185=2^13-7 not 8192).
  - CR-190: skip iff 4x(len_next-len_cur) > sb(far)-sb(near)+4 STRICT; fits 25/25, 3/3 held-out; predicts Δsb13-15→+5, Δsb16+→+6 to 501KB done, far1-2MB untested; alternatives same-boundary unexcluded.
- next: CR-744-U, CR-948-U6. Continue paging.
