# v4000 Storage Bounds
All per-node arenas < 2^64 B (flat-64 zero penalty); global RAM <= 2^92.18 B.
- W29-ELL4D max_node_log2 = 63.8638 (Ra = 309.25 < W29_RA_SLAB = 310, sum_d3 = 509016864).
- W27-SLAB8D fallback max_node_log2 = 63.9932 (W27_RA_SLAB = 310).
- 128 KiB owner slab (8 B hit, r_max >= 48, log2(p_ovf) = -512.12 <= -50).
