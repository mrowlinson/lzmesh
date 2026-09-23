# CHECKPOINT_08 — cells 07-08 flushed
- 07 R62816 t02 l02 (T1L2 ds62821) FORGE-FAIL C6 fo62834>ds62821. 2token smaller-ds breaks C6 (fo~R+18 fixed by litc, ds shrink kills margin1).
- 08 R62816 t5000 ds67833 REJECT ret0 sha-bin bd0c85c2…bac743dbb. larger-T0 still REJECT.
- (a)+(c): R62815 ds67832 ACCEPT vs R62816 ds67833 REJECT. same ds ballpark, verdict flips on R. R-ceiling.
- (b) verdict: unforgeable 2token (grammar floor + C6). supplement 1token planned for ds62834 @R62816.
