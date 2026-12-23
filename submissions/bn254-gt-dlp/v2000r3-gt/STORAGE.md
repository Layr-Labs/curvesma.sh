# STORAGE.md (`v2000r3`, `<2^{64}` B/node, `<=2^{98.0545}` B total)
`C = 20,000` scalar `armv8.7-a+ls64` (`1`-Ir `LSE`/`LS64` exploratory-v1; `no_ls64_scalar <= 71.600132` u). `log2_V <= 84.731761` (`84.731760328`).
- **`E_0`:** `E_0 <= 2^{63.5701}` B (`EMIT8` `abort <= 2^{-539}`; 16T `2z_BR-3` `max_cells <= 9<<25` = `311.7` GB `<= A8 = 4096` GiB; conservative `2x AH_27` = `1.344` PB `= 2^{50.26}` B, `2x` build in `misc`).
- **`L[k], S_0, B_0, F_0`:** `L[k] <= 2^{63.9189}` B (`N_L = 2^{27}`, `lists_node_max <= 2^{55.9461}`); `S_0 <= 2^{54.5838}`; `B_0 <= 2^{51.4508}`; `F_0 <= 2^{63.0557}` B (14-prime 50-bit NTT).
- **GTREE / LA / Boot / Total:** `W_f = 0.462`, `W_g = 1.306` EiB `<< 16` EiB; `machine_total <= 2^{98.0545}` B `< 2^{100}` B; `LA <= 2^{59.2779}` B; Boot `_Cu = 48` `boot_root <= 2^{60.5289}` B (`retained <= 2^{57.5289}` B, `48 * 2^{48} * 248 + 2^{57} < 2^{64}`).
