# CHECKPOINT 04 — cells 03-04 (lo/hi re-verify)
cells 4 total. forged 2. ACCEPT-EXACT 1. REJECT 1. FORGE-FAIL 2 (prior).
- R60000 ds60019 ret60019 ACCEPT-EXACT fnv2e8271e952ffbb52 sha-bin c9390a637006732cc1aaeaf630b277cf594be9aa0aa8bf64a41cf977d317d671 sha-out c1f37249ed6416a39c7aff37d632942d848e804fe3d693246a8935d7cea4dbb3 walk hdr0173ea000072ea72ea ftr00000200050061ea0100 endff pos60028 walkOK.
- R65000 ds65019 ret0 REJECT fnv cbf29ce484222325(empty) sha-bin c65a09fbd44f1a241c63c8f64ec0a7db3da2fd02261cd424cd57ce7d36f4239a no out. walk hdr01fbfd0000fafdfafd ftr000002000500e9fd0100 endff pos65028 walkOK.
match LITRUN3 shas exactly (both bins + 60000 out). lo60000 ACCEPT hi65000 REJECT confirmed fixed harness.
next: bisect mid 62500.
