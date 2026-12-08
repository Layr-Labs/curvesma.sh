# BLS12-381 Plain `G_1` ECDLP (`bls12-381-g1-ecdlp-plain`): `2^{108.719794}` `G_1` Units (`C_G1=2,000` Ir/u)

Self-contained exploratory-v1 CM-STNFS submission (`C_G1 = 2,000` Ir/u so `1` dense-`F_{p^{12}}` core u at `C = 20,000` Ir/u equals `10` `G_1` u and `W_G1 = 10 * W_core`, `+log2(10)=+3.32192809`b; core `2^{105.397872}` core u; scalar `ARMv8.7-A +ls64` + `STADDB`/`STADD` + slab-local scan `LD64B`/`ST64B`, the Band-1a `rx_buf` consumer uses read-only `LD64B`; all other Band-1a/Band-2 kernels and cross-owner transfers are ARMv8.1-A) over $H=\mathbb{Q}(\zeta_{15})$ (`lf=72.00`, `lg=72.36`, `exc=0.605`, `p_floor=0.9999929`, `p_cold>=0.39`):
1. **Collection & Cofactorization:** Slab-local `+ls64` 2x/4x scan (`106/256 + 46/512`, `c_scan_zero=0.5445`, `c_cof=0.66798`, `ipc_tot=5.3473`, `relation_collection<=106.321407`, `replay_a_tables<=103.188645`, `band_split<=81.008206`).
2. **Linear Algebra:** 53-run matched Surplus-6 `L-LA` + exact topological `Cascade-FVS` (`nl_cap=0.0003700`, `sw_cap=0.0009100`, `linear_algebra<=103.469455`, `matrix_generator<=96.4477`, `3.703 EiB` dense RAM).
3. **Descent:** Mode-A `E_16` Gram-ellipsoid (`LX=68.25`, `c_thin=0.32`) + Kronecker-NTT3 Edwards ECM (`both_individual_logs_exp<=102.949016`, `Phi_tree=0.460526<=0.48`, `mu_min=905.26`).

Run `python3 -I -B audit_cm.py <<< '{}'` (`part="core"`, `10/10`) or `python3 -I -B audit_cm.py <<< '{"part":"diagnostics"}'` (`9/9`).
