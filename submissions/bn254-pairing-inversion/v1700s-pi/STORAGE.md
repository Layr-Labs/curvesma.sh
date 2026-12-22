# STORAGE.md (`v1700`, `<2^{64}` B/node, `<=2^{98.0545}` B total)

Machine: `C=20,000` scalar AArch64 (`armv8.7-a+ls64`, `1`-Ir `LSE/LS64` exploratory-v1, `RAM<2^{64}` B/node, total `<2^{100}` B). `stor_bound.py` `all_ok=True`:
- **Emitter `E_0`:** `E_0<=2^{63.5699}` B (`<2^{64}` B; `[53,65.5]` `EMIT8` `abort=2^{-539}`, 16-tier `2z_BR-3` `PT_FLAT_3L` `290.25 GiB<<4096 GiB A8`, `AH_27=2^{45.289}` B + `512 MiB map27`).
- **List `L[k]` & SRT `F_0`:** `L[k]<=2^{63.9189}` B (`N_L=2^{27}`, `hdr<=2^{53.79}` B, `b1_scr=2^{50.4535}` B), `B_coord<=2^{51.45}` B, Wrap-Barrett 4-ary SRT `F_0<=2^{63.1053}` B/node (`1.86x` headroom).
- **Total RAM:** `machine_total=2^{98.0544}` B `<2^{100}` B (`True`). LA `<=2^{59.2778}` B; Stage-4 `Cu=47` Boot `2^{61.5340}` B + NTT-cached BLS(2003) subproduct tree `<=1.53 GiB<<4 TiB`.
