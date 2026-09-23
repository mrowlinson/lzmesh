# Q4-FLUSH4 — Q4b2 veto-scale (380 decodes total, 0 nondet)

C1 core29+R (e05): k=3 ALL COMP non-HUF (litc 3..10, bo==fo);
k=11 RAW thru n=37, COMP@R12/n=41 (litc=12, m=0001, bo=26 fo=31,
42B) — flip in R9..R12; k=12/13/14 RAW thru n=41. NOTE C1-k11-R0
n=29 -> RAW35 EXACTLY the u28-veto neighborhood (oracle agrees RAW).
C2 u8+R: ALL COMP; R8 -> m1=2 LIT-HUF (litc=16, 47B) at n=40/60/80
identical class — trailing-R8 flips lit substream RAW->HUF. R-scan
3..7 owed to pin flip. C3 u2/u4 cycles+R: ALL COMP NON-HUF (match
parse eats; litc<=12, bo==fo) — low-u periodic never reaches HUF
under L5. C4 lead12+body30+R3..9: COMP non-HUF, litc 12..18 grows
with R, bo==fo — trailing extends litc linearly, NO HUF flip thru
litc=18 (vs C2 HUF@litc=16: boundary data, mechanism = S5.5
bits>=8n per-substream rollback, texture-dependent).

NEXT: Q4b3 (k11 R9-11 flip; k12/13/14 R-extend; C2 R3-7 HUF flip;
C4 R12/16/20 extend) = 18 cells.
