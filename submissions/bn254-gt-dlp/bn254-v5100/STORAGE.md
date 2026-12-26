# bn254-v5100 Storage Bounds (Flat-64)
All arenas < 2^64 B (0 penalty); global RAM = 2^92.0529 B < 2^100 B.
- W47-RECT128 + W29-ELL4D score_node = 63.9785 (Ra = 297.91 < W29_RA_SLAB = 303, K = 128, Q = 4096, sum_d3 = 476389072, n_strips = 1, W_s = [312,288,272,256,232,208,176,144]).
- W27-SLAB8D fallback score_node = 63.9785 (W27_RA_SLAB = 310, arena_B = 275951648768).
- W32 unsigned priv52 crt14_node = 62.8074 (14/14 true 3*2^51+1 primes, di[13] = 187*3*2^51+1, safe NTT u = 2.78125); split_ram_log2 = 62.8655 (i=8 at 2^52.5); f_node = 63.2707; emit = 63.5493; list = 63.9189; bcoord = 51.4507; la_1own = 59.2777.
- Descent slab: 128 KiB, 8 B hit, flush_mu = 2048, r_max >= 48, node = 2^44 B, log2(p_ovf) = -512.12 <= -50.
