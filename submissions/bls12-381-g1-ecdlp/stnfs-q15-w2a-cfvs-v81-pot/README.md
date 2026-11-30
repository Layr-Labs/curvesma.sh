# BLS12-381 `G_1` ECDLP (`bls12-381-g1-ecdlp`, all `1<=n<r`, scored `n=1048576=2^20`, `W_G1(n)=W_cold`): `2^{108.802900}` `G_1` Units (`C_G1=2,000` Ir/u)

Self-contained exploratory-v1 CM-STNFS submission (`1` dense-`F_{p^{12}}` core u at `C=20,000` Ir/u = `10` `G_1` u at `C_G1=2,000` Ir/u, so `W_G1 = 10 * W_core`, `+log2(10)=+3.32192809`b; core `2^{105.480900}` core u) over $H=\mathbb{Q}(\zeta_{15})$ (`lf=72.00`, `lg=72.36`, `exc=0.605`, `p_floor=0.999`, `p_cold>=0.391>0.39`), featuring (stage rows in `log2` core u):
1. **Pure-`ARMv8.1-A` 2x/4x Cold-Path 2D-NP Scan + Shifted-Reg Dense Build + NTT3 Cofactorization:** `replay_a_tables<=103.1888`, `relation_collection<=106.4252`, `band_split<=82.0`.
2. **Surplus-6 `L-LA` (`texc=6`) + Exact Integer Topological `Cascade-FVS` + 289-op Horner-Barrett:** `nl_cap=0.0003700` (`2.2575x`), `sw_cap=0.0009100` (`2.2255x`), `linear_algebra<=103.4697`, `matrix_generator<=96.4479`, `3.703 EiB` dense-vector owner RAM.
3. **Mode-A `E_16` Gram-Ellipsoid + Kronecker-NTT3 Edwards ECM Stage-4 Descent (`LX=68.25`):** `both_individual_logs_exp<=102.9493`, `Phi_tree=0.460526<=0.48`.

Run `python3 -I -B audit_cm.py <<< '{}'` (`part="core"`, `10/10`) or `python3 -I -B audit_cm.py <<< '{"part":"diagnostics"}'` (`9/9`).
