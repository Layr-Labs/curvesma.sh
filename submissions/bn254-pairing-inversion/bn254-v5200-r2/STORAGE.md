# BN254 bn254-v5200-r2 Flat-64 Storage & Arena Certificate

All node arenas fit strictly below `2^64 B` (zero flat-64 RAM penalty) and total machine RAM fits strictly below `2^100 B`:

- **Operating point & geometry:** `lf = 67.50`, `lg = 67.75`, `exc = 0.00336`, `slack = 85.0`, `p_mid = p_lat = 39.0` (strictly keeping full `[34.0, 39.0]` Band-1.5 list/init billing; `p_mid=35.0` rejected), `N0 = 38.5 <= HC = 39.5`, `BP = 202`, `log2_V = 83.672901`, `Ra = 297.57`, `Rb_GA = 395.23`, `W29_RA_SLAB = 303`, `W27_RA_SLAB = 310`.
- **Single-source `W32-ELL456D` slab (`HM = (5,5,4,4,8)`, `sum(HM) = 26`):** `Gc = (1<<26)*320 + 22*5e5 = 21,485,836,480`, `FL = (1<<26)*400 + 22*5e5 = 26,854,545,600`, `FO = 9*(1<<26)*2056 = 1,242,319,290,368 B <= A8 = 2^42 B`, `W47-RECT128` (`K = 128`, `sum_d3 = 476389072`), `score_node = 63.9785 < 64`.
- **Per-node RAM peaks (`log2 B`):** `score_node = 63.9785`; `list_node = 63.9189`; `emit = 63.5493`; `f_node = 63.2707`; unsigned `priv52 CRT14` `crt14_node = 62.8074` (`14/14` true `3*2^51+1` primes, `di[13] = 187*3*2^51+1`, safe NTT `u = 2.78125`, zero `W32-COF612`); `split_ram_log2 = 62.1286` (`i = 16` at `2^52.5`); `la_1own = 59.2777`; `bcoord = 51.4507`.
- **Machine total RAM:** `2^92.0529 B < 2^100 B`.
