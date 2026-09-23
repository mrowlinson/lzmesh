# PREDICTED_Q (disk-first, pre-run; committed BEFORE any probe executes)

Formula: dist=(8<<sb)+l3+8*suf-7. suf from lane0 low bits (RAW dist + lane suffix pass).
H1: C13 post-literal timing, strict: accept iff d<=w where w=1+run. Reject=>dec=0.
Caps: capA=DS exact, capB=DS+900 roomy. ACCEPT=>dec=DS/DS. REJECT=>dec=0/0.
Alt H0: pre-literal timing (w=1 always) => all run>0 ACCEPT preds flip to 0/0.

## A: P-replicate (DS=100 run=0 tok=3F lens=[66] lane=00 caps=100/1000)
A01 sb28 dsym=E0 suf0 d=2147483641 pred=0/0 REJECT
A02 sb29 dsym=E8 suf0 d=4294967289 pred=0/0 REJECT
A03 sb30 dsym=F0 suf0 d=8589934585 pred=0/0 REJECT
A04 sb31 dsym=F8 suf0 d=17179869177 pred=0/0 REJECT

## B: sb0 l3-alphabet (DS=100 run=0 tok=3F lens=[66] lane=00 caps=100/1000)
B01 dsym=00 l3=0 d=1 pred=100/100 ACCEPT
B02 dsym=01 l3=1 d=2 pred=0/0 REJECT
B03 dsym=02 l3=2 d=3 pred=0/0 REJECT
B04 dsym=03 l3=3 d=4 pred=0/0 REJECT
B05 dsym=04 l3=4 d=5 pred=0/0 REJECT
B06 dsym=05 l3=5 d=6 pred=0/0 REJECT
B07 dsym=06 l3=6 d=7 pred=0/0 REJECT
B08 dsym=07 l3=7 d=8 pred=0/0 REJECT

## C: sb28 l3-alphabet (DS=100 run=0 tok=3F lens=[66] lane=00 caps=100/1000)
C01 dsym=E0 l3=0 d=2147483641 pred=0/0 REJECT
C02 dsym=E1 l3=1 d=2147483642 pred=0/0 REJECT
C03 dsym=E2 l3=2 d=2147483643 pred=0/0 REJECT
C04 dsym=E3 l3=3 d=2147483644 pred=0/0 REJECT
C05 dsym=E4 l3=4 d=2147483645 pred=0/0 REJECT
C06 dsym=E5 l3=5 d=2147483646 pred=0/0 REJECT
C07 dsym=E6 l3=6 d=2147483647 pred=0/0 REJECT
C08 dsym=E7 l3=7 d=2147483648 pred=0/0 REJECT

## D: sb2 suf-alphabet x2 l3 (run=32 DS=132 tok=FF lens=[29,66] w=33 caps=132/1032)
D01 dsym=10 lane=00 suf=0 d=25 pred=132/132 ACCEPT
D02 dsym=10 lane=01 suf=1 d=33 pred=132/132 ACCEPT d==w
D03 dsym=10 lane=02 suf=2 d=41 pred=0/0 REJECT
D04 dsym=10 lane=03 suf=3 d=49 pred=0/0 REJECT
D05 dsym=17 lane=00 suf=0 d=32 pred=132/132 ACCEPT
D06 dsym=17 lane=01 suf=1 d=40 pred=0/0 REJECT
D07 dsym=17 lane=02 suf=2 d=48 pred=0/0 REJECT
D08 dsym=17 lane=03 suf=3 d=56 pred=0/0 REJECT

## E: pos sweep, fixed d=9 (sb1 dsym=08 suf0)
E01 run=0 DS=100 tok=3F lens=[66] w=1 pred=0/0 REJECT caps=100/1000
E02 run=5 DS=105 tok=FF lens=[2,66] w=6 pred=0/0 REJECT caps=105/1005
E03 run=7 DS=107 tok=FF lens=[4,66] w=8 pred=0/0 REJECT caps=107/1007
E04 run=8 DS=108 tok=FF lens=[5,66] w=9 pred=108/108 ACCEPT d==w caps=108/1008

## F: size sweep, suf=max lane=FF (sb1)
F01 dsym=08 d=17 run=8 DS=108 lens=[5,66] w=9 pred=0/0 REJECT caps=108/1008
F02 dsym=08 d=17 run=16 DS=116 lens=[13,66] w=17 pred=116/116 ACCEPT d==w caps=116/1016
F03 dsym=0F d=24 run=16 DS=116 lens=[13,66] w=17 pred=0/0 REJECT caps=116/1016
F04 dsym=0F d=24 run=23 DS=123 lens=[20,66] w=24 pred=123/123 ACCEPT d==w caps=123/1023

## G: boundary fuzz
G01 dsym=10 d=25 run=24 DS=124 lens=[21,66] w=25 pred=124/124 ACCEPT d==w caps=124/1024
G02 dsym=10 d=25 run=23 DS=123 lens=[20,66] w=24 pred=0/0 REJECT caps=123/1023
G03 dsym=00 d=1 run=0 DS=21 tok=32 lens=[] w=1 pred=21/21 ACCEPT caps=21/921
G04 dsym=01 d=2 run=0 DS=21 tok=32 lens=[] w=1 pred=0/0 REJECT caps=21/921
G05 dsym=1F d=120 run=119 DS=219 lens=[116,66] w=120 pred=219/219 ACCEPT d==w caps=219/1119
G06 dsym=1F d=120 run=118 DS=218 lens=[115,66] w=119 pred=0/0 REJECT caps=218/1118

## X: bonus unscored (partial-cap MOK)
X01 craft=B01 cap=50 pred=dec=50 partial-prefix
X02 craft=G03 cap=20 pred=dec=20 partial-prefix

Tally scored: 42 cells (4+8+8+8+4+4+6). ACCEPT preds: 10. REJECT preds: 32.
