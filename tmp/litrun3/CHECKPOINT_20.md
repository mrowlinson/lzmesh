# LITRUN3 checkpoint far-beyond (container max)
- R65000 ds65019 ret0 REJECT src-shac65a09fbd44f1a241c63c8f64ec0a7db3da2fd02261cd424cd57ce7d36f4239a out-N/A
- R65517 ds65536 ret0 REJECT src-sha239868418d84e7ebb2a8bc40919b2e2187421c54e05811a23b07f6c93b5d8f09 out-N/A (fo65535 max)
- R65518 FORGE-FAIL ds65537 fo65536>65535 (first forge-fail above max)
- REJECT persists 62816..65517. no resumption. container ceiling 65517/65518.
- totals: ACCEPT 14, REJECT 5, FORGE-FAIL 3. grid 7A+2F. edge closed ±2.
