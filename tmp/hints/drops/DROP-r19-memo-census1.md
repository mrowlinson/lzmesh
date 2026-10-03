# DROP-r19-memo-census1 (H9-tip store census: volumes EXACT + last-writer pairs + same-value sets)

memo: r19-memo | rig: loop_shcnt (50 store hooks, warn0, bytes EXACT tL9
79169/b022 + mL9 32708/971b). base H9 3fec8aa3. n=1/rep.
reps: text L9 + mixed L9.

## volumes per rep (corroborate shadow1/census2 EXACT)

text: flood 262135x3=786405 / span 229509x3=688527 / direct
64474+64472+64470=193416 / C1 1+88+150=239 / g6=skip=win=0.
mixed: flood 131069/67/65 / span 108129/27/25 / direct 27679x3 / skip 835
h2+h1 / win 830 h2 / C1 187/508/508 / g6=0.
hook coverage cross-validated (independent rig, identical totals).

## span last-writer pairs (overwritten value's writer; h3/h2/h1)

text: span 138201/77568/33890 + flood 43547/103708/118740 + direct
47282/40332/35787 + init 479/7901/41091 + C1 ~0.
mixed: span 67232/63008/61123 + flood 33784/33552/27031 + direct
6811/5931/5719 + init 301/5636/14252.
flood positional values NEVER survive to span time (same-value flood-victim
= 0 all legs both cells).

## same-value (slot already holds i; h3/h2/h1)

text: 31840x3 (13.9%), 100% at span_lo, 100% direct-victim.
mixed: 5563/5563/40136; h3/h2 100% at-lo direct-victim; h1 = 5516 direct +
34620 span-victim non-lo (re-span, submech open).
sets: text xor+sum IDENTICAL 3 legs (onlyX=0 CONFIRMED); mixed h3==h2 EXACT,
h1 superset. mechanism: peek-direct(m+1) then span_lo=m+1 re-store (Q in
fusion1).

## consumes

DROP-r18-tL9-shadow1 (volumes corroborated) | DROP-r19-mL9-sv1 (fractions +
agreement corroborated EXACT; mechanism answers sv1 puzzle).
