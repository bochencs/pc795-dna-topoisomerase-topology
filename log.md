# Reproduction log · 2026-12-13

- CPython 3.13.13, NumPy 2.5.5; deterministic ordering, no random seed.
- The column-cycle census found 6,350,400 normalized sites and 3,704
  unresolved words. A first pass on the 2,000 words affecting either
  target flux used 3,608 moves and already gave singleton intervals.
- The submitted pass covers all 3,704 words. Chain length histogram:
  `1:1681, 2:1464, 3:523, 4:34, 5:2`. There are 6,324 moves and at most
  14 crossings per starting word. The total is below the 12,000-move limit.
- The unmodified checker accepted the full certificate at L3, objective 8,
  against a grid-number record of 7. Its stdout is `check_output.txt`.

SHA-256:

```text
43ca4eac4d8fcebc7fc3c1b8189743815dfee8ad161f037836d4accdfe4e25ed  check.py
64419b4e75fabb24ba13796f97fcea44cdf6dcaecc8f6626dee4a68e38f464b8  submission/certificate.json
```
