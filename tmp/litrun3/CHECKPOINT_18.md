# LITRUN3 checkpoint bisect +2 (edge CLOSED)
- R62817 ds62836 ret0 REJECT src-sha926fca86121c466e2a7b8a1720a5662206e9942166b30da6cf7e418e24338991 out-N/A
- R62818 ds62837 ret0 REJECT src-sha7db263ee2026a8a270965c24d67bdde7d19e83aafef5db9434ae8da1533cc659 out-N/A
- edge ±2 CLOSED: ACCEPT ...62813,62814,62815 | REJECT 62816,62817,62818...
- last ACCEPT R=62815. first REJECT R=62816. single-step.
- next: far-beyond confirm (65000, 65517 max-forgeable) expect REJECT.
