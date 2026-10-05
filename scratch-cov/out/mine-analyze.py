#!/usr/bin/env python3
# mine-analyze.py: aggregate mine-*.tsv into H1/T1/N1 verdict tables.
import glob, collections

H = collections.Counter()  # (li,le,ge,win)->n
S = collections.Counter()  # (li,m4,sb)->n
P = collections.Counter()  # (li,cw,cr,far,p2,st)->n
for f in glob.glob("mine-*.tsv"):
    for line in open(f):
        t = line.rstrip("\n").split("\t")
        if t[0] == "HASH":
            H[(t[1], t[2], t[3], t[4])] += int(t[5])
        elif t[0] == "SC":
            S[(t[1], t[2], t[3])] += int(t[4])
        elif t[0] == "PEEK":
            P[(t[1], t[2], t[3], t[4], t[5], t[6])] += int(t[7])

print("== H1 hash duel (li evals wins losses catchable-loss badpass) ==")
for li in ("L9", "L5", "L1", "Lx"):
    ev = sum(n for k, n in H.items() if k[0] == li)
    w = sum(n for k, n in H.items() if k[0] == li and k[3] == "win1")
    l = ev - w
    catch = sum(n for k, n in H.items()
                if k[0] == li and k[1] == "le1" and k[2] == "ge1" and k[3] == "win0")
    bad = sum(n for k, n in H.items()
              if k[0] == li and k[1] == "le1" and k[2] == "ge1" and k[3] == "win1")
    print(f"{li} ev={ev} win={w} loss={l} catch={catch} ({100*catch/max(l,1):.1f}% of loss) BADPASS={bad}")
    # loss split by quad
    for le in ("le0", "le1"):
        for ge in ("ge0", "ge1"):
            nl = sum(n for k, n in H.items()
                     if k[0] == li and k[1] == le and k[2] == ge and k[3] == "win0")
            nw = sum(n for k, n in H.items()
                     if k[0] == li and k[1] == le and k[2] == ge and k[3] == "win1")
            print(f"  {le} {ge}: loss={nl} win={nw}")

print("== N1 sc (li m4 sb count) ==")
for k in sorted(S):
    print(f"{k[0]} {k[1]} {k[2]}: {S[k]}")
dead = S.get(("L9", "m4_1", "sb_1"), 0)
tot9 = sum(n for k, n in S.items() if k[0] == "L9")
print(f"L9 dead-sc={dead}/{tot9}")

print("== T1 peek (L9 only: cw cr far p2 st count, nonzero) ==")
tot = st = 0
for k in sorted(P):
    if k[0] != "L9" or P[k] == 0:
        continue
    tot += P[k]
    if k[5] == "st1":
        st += P[k]
    print(f"cw{k[1][-1]} cr{k[2][-1]} far{k[3][-1]} p2{k[4][-1]} st{k[5][-1]}: {P[k]}")
print(f"L9 gates={tot} stored={st} skipped={tot-st}")
# L5/L1 entry sanity
for li in ("L5", "L1"):
    t = sum(n for k, n in P.items() if k[0] == li)
    print(f"{li} gates={t}")
