# GAP07B9 PREDICTIONS deck (FROZEN BEFORE validation)
Model FINDER-SCRATCH-1 (H1-H8, see predictor.py header).
Freeze: 2026-09-17T04:17:51Z
deck-sha256: 3cfee656017fe090b2347b739745702ae5fb1feccc1fdcf96d8a8057deb5bb47
Comparators: LATTICE exact raw-list; COMPRAW per-block tag; TAKES token-list (all-RAW)
 else footer tc/lic+dsym-sb; V-disc probe-sb; S HIT/MISS; MOK validity gate.

## C01 kind=degen-1 n=1 sha8=559aead0 hb=6
pred lattice=[1] compraw=['RAW'] ntok=0
pred takes(p,mlen,dist,new)=[]
pred dsym_sb(new-dist order)=[]

## C02 kind=degen-2 n=2 sha8=38164fbd hb=6
pred lattice=[2] compraw=['RAW'] ntok=0
pred takes(p,mlen,dist,new)=[]
pred dsym_sb(new-dist order)=[]

## C03 kind=thresh-21 n=21 sha8=f48de165 hb=9
pred lattice=[21] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 20, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C04 kind=thresh-22 n=22 sha8=8a5bdb4c hb=9
pred lattice=[22] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 21, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C05 kind=random-1k n=1000 sha8=c5067d7c hb=14
pred lattice=[1000] compraw=['RAW'] ntok=0
pred takes(p,mlen,dist,new)=[]
pred dsym_sb(new-dist order)=[]

## C06 kind=random-20k n=20000 sha8=a73284be hb=18
pred lattice=[16385, 3615] compraw=['RAW', 'RAW'] ntok=0
pred takes(p,mlen,dist,new)=[]
pred dsym_sb(new-dist order)=[]

## C07 kind=random-60k n=60000 sha8=22a9dd9c hb=18
pred lattice=[16385, 32768, 10847] compraw=['RAW', 'RAW', 'RAW'] ntok=0
pred takes(p,mlen,dist,new)=[]
pred dsym_sb(new-dist order)=[]

## C08 kind=budget-b1 n=9503 sha8=fdd6e686 hb=18
pred lattice=[9503] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 9502, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C09 kind=budget-b2 n=22028 sha8=cc6b2a39 hb=18
pred lattice=[22028] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 22027, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C10 kind=budget-steady n=53000 sha8=5c7cc129 hb=18
pred lattice=[53000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 52999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C11 kind=mixed-raw-comp n=29000 sha8=bc89d0a8 hb=18
pred lattice=[29000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(9001, 19999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C12 kind=mixed-comp-raw n=29000 sha8=dacabc93 hb=18
pred lattice=[29000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 19999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C13 kind=island n=1060 sha8=36cd521e hb=15
pred lattice=[1060] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(501, 59, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C14 kind=text-44k n=44000 sha8=d6b11690 hb=18
pred lattice=[44000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(12, 43988, 12, 1)]
pred dsym_sb(new-dist order)=[1]

## C15 kind=random-100k n=100000 sha8=f7eceb89 hb=18
pred lattice=[16385, 32764, 50851] compraw=['RAW', 'RAW', 'RAW'] ntok=2
pred takes(p,mlen,dist,new)=[(40520, 2, 1, 0), (64103, 2, 1, 0)]
pred dsym_sb(new-dist order)=[]

## C16 kind=seq-100k n=102400 sha8=27783e87 hb=18
pred lattice=[102400] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(256, 102144, 256, 1)]
pred dsym_sb(new-dist order)=[5]

## P01 kind=periodic n=5000 sha8=26067979 hb=17
pred lattice=[5000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 4999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## P02 kind=periodic n=5000 sha8=38cd08ea hb=17
pred lattice=[5000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(2, 4998, 2, 1)]
pred dsym_sb(new-dist order)=[0]

## P03 kind=periodic n=5000 sha8=68ae715f hb=17
pred lattice=[5000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(4, 4996, 4, 1)]
pred dsym_sb(new-dist order)=[0]

## P04 kind=periodic n=5000 sha8=f6839d5a hb=17
pred lattice=[5000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(8, 4992, 8, 1)]
pred dsym_sb(new-dist order)=[0]

## P05 kind=periodic n=20000 sha8=c86f210e hb=18
pred lattice=[20000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 19999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## P06 kind=periodic n=20000 sha8=c88f7b4d hb=18
pred lattice=[20000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(8, 19992, 8, 1)]
pred dsym_sb(new-dist order)=[0]

## P07 kind=periodic n=20000 sha8=a0165ca4 hb=18
pred lattice=[20000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(64, 19936, 64, 1)]
pred dsym_sb(new-dist order)=[3]

## P08 kind=periodic n=60000 sha8=08e5bd22 hb=18
pred lattice=[60000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(16, 59984, 16, 1)]
pred dsym_sb(new-dist order)=[1]

## P09 kind=periodic n=60000 sha8=f7c65dd6 hb=18
pred lattice=[60000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 59999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## P10 kind=periodic n=60000 sha8=d76257dc hb=18
pred lattice=[60000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(8, 59992, 8, 1)]
pred dsym_sb(new-dist order)=[0]

## P11 kind=periodic n=60000 sha8=6538a410 hb=18
pred lattice=[60000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(3, 59997, 3, 1)]
pred dsym_sb(new-dist order)=[0]

## P12 kind=periodic n=60000 sha8=f6bf9cf8 hb=18
pred lattice=[60000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(64, 59936, 64, 1)]
pred dsym_sb(new-dist order)=[3]

## P13 kind=periodic n=200000 sha8=05ece9bd hb=18
pred lattice=[200000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(1, 199999, 1, 0)]
pred dsym_sb(new-dist order)=[]

## P14 kind=periodic n=200000 sha8=d986c692 hb=18
pred lattice=[200000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(8, 199992, 8, 1)]
pred dsym_sb(new-dist order)=[0]

## P15 kind=periodic n=200000 sha8=93d62de9 hb=18
pred lattice=[200000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(64, 199936, 64, 1)]
pred dsym_sb(new-dist order)=[3]

## P16 kind=periodic n=200000 sha8=24a7979d hb=18
pred lattice=[200000] compraw=['COMP'] ntok=1
pred takes(p,mlen,dist,new)=[(5, 199995, 5, 1)]
pred dsym_sb(new-dist order)=[0]

## S01 kind=parity-even-HIT n=59 sha8=4efa0318 hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S02 kind=parity-odd-MISS n=58 sha8=ed38a1c0 hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S03 kind=parity-even-HIT n=59 sha8=f66594eb hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S04 kind=parity-odd-MISS n=58 sha8=50b241cc hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S05 kind=parity-even-HIT n=59 sha8=d87d9cf1 hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S06 kind=parity-odd-MISS n=58 sha8=6840855b hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S07 kind=parity-even-HIT n=59 sha8=b9728981 hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S08 kind=parity-odd-MISS n=58 sha8=1737ae26 hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S09 kind=parity-even-HIT n=60 sha8=07a4a8b4 hb=10
pred lattice=[60] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(14, 20, 1, 0), (48, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S10 kind=parity-odd-MISS n=59 sha8=098d49c3 hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(14, 19, 1, 0), (48, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S11 kind=parity-even-HIT n=59 sha8=220b62bc hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S12 kind=parity-odd-MISS n=58 sha8=c0cb2431 hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S13 kind=parity-even-HIT n=59 sha8=5f714cf0 hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S14 kind=parity-odd-MISS n=58 sha8=5483460f hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## S15 kind=parity-even-HIT n=59 sha8=fea2af43 hb=10
pred lattice=[59] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 20, 1, 0), (47, 12, 14, 1)]
pred dsym_sb(new-dist order)=[1]

## S16 kind=parity-odd-MISS n=58 sha8=ec491878 hb=10
pred lattice=[58] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(13, 19, 1, 0), (47, 11, 15, 1)]
pred dsym_sb(new-dist order)=[1]

## V01 kind=disc-far n=12086 sha8=fca93694 hb=18
pred lattice=[12086] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(4024, 8048, 4024, 1), (12074, 12, 12074, 1)]
pred dsym_sb(new-dist order)=[8, 10]

## V02 kind=ctrl-mid n=4038 sha8=454b111f hb=16
pred lattice=[4038] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(4026, 12, 4026, 1)]
pred dsym_sb(new-dist order)=[8]

## V03 kind=disc-far n=12086 sha8=777a9e9d hb=18
pred lattice=[12086] compraw=['COMP'] ntok=3
pred takes(p,mlen,dist,new)=[(2214, 2, 1, 0), (4024, 8048, 4024, 1), (12074, 12, 12074, 1)]
pred dsym_sb(new-dist order)=[8, 10]

## V04 kind=ctrl-mid n=4038 sha8=36f8fb56 hb=16
pred lattice=[4038] compraw=['RAW'] ntok=2
pred takes(p,mlen,dist,new)=[(2214, 2, 1, 0), (4026, 12, 4026, 1)]
pred dsym_sb(new-dist order)=[8]

## V05 kind=disc-far n=12086 sha8=3d2fb423 hb=18
pred lattice=[12086] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(4024, 8048, 4024, 1), (12074, 12, 12074, 1)]
pred dsym_sb(new-dist order)=[8, 10]

## V06 kind=ctrl-mid n=4038 sha8=90cb1a48 hb=16
pred lattice=[4038] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(4026, 12, 4026, 1)]
pred dsym_sb(new-dist order)=[8]

## V07 kind=disc-far n=12086 sha8=d7551aee hb=18
pred lattice=[12086] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(4024, 8048, 4024, 1), (12074, 12, 12074, 1)]
pred dsym_sb(new-dist order)=[8, 10]

## V08 kind=ctrl-mid n=4038 sha8=88fba857 hb=16
pred lattice=[4038] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(4026, 12, 4026, 1)]
pred dsym_sb(new-dist order)=[8]

## V09 kind=disc-far-s n=3066 sha8=169ec6e4 hb=16
pred lattice=[3066] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(1017, 2034, 1017, 1), (3053, 13, 3053, 1)]
pred dsym_sb(new-dist order)=[7, 8]

## V10 kind=ctrl-mid-s n=1032 sha8=8d40d443 hb=15
pred lattice=[1032] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(1019, 13, 1019, 1)]
pred dsym_sb(new-dist order)=[7]

## V11 kind=disc-far-s n=3062 sha8=f6a7accc hb=16
pred lattice=[3062] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(1016, 2032, 1016, 1), (3050, 12, 3050, 1)]
pred dsym_sb(new-dist order)=[6, 8]

## V12 kind=ctrl-mid-s n=1030 sha8=c411751d hb=15
pred lattice=[1030] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(1018, 12, 1018, 1)]
pred dsym_sb(new-dist order)=[7]

## V13 kind=disc-far-s n=3062 sha8=94b661c3 hb=16
pred lattice=[3062] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(1016, 2032, 1016, 1), (3050, 12, 3050, 1)]
pred dsym_sb(new-dist order)=[6, 8]

## V14 kind=ctrl-mid-s n=1030 sha8=349f6757 hb=15
pred lattice=[1030] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(1018, 12, 1018, 1)]
pred dsym_sb(new-dist order)=[7]

## V15 kind=disc-far-s n=3062 sha8=f6667695 hb=16
pred lattice=[3062] compraw=['COMP'] ntok=2
pred takes(p,mlen,dist,new)=[(1016, 2032, 1016, 1), (3050, 12, 3050, 1)]
pred dsym_sb(new-dist order)=[6, 8]

## V16 kind=ctrl-mid-s n=1030 sha8=cc01cbb5 hb=15
pred lattice=[1030] compraw=['RAW'] ntok=1
pred takes(p,mlen,dist,new)=[(1018, 12, 1018, 1)]
pred dsym_sb(new-dist order)=[7]

