# BLS12-381 Plain `G_1` ECDLP (`bls12-381-g1-ecdlp-plain`): `2^{108.041898}` `G_1` Units (`C_G1=2,000` Ir/u)

Self-contained exploratory-v1 CM-STNFS submission (`C_G1 = 2,000` Ir/u so `1` dense-`F_{p^{12}}` core u at `C = 20,000` Ir/u equals `10` `G_1` u and `W_G1 = 10 * W_core`, `+log2(10)=+3.32192809`b; core `2^{104.719970}` core u; scalar `ARMv8.7-A +ls64` + `STADDB`/`STADD` + `64B`-aligned zero-MMU `LD64B`/`ST64B` over slab-local score arrays `S_b1`/`S_b2`, `P64`-padded `L_1a` slices, the Band-1a chunk buffer `rx_buf`, Band-2 `tx_tbl[s]` drain buffers, replay `pos[]` arrays, and the `512B`-aligned `16`-vec LA dense vector `X[]`) over $H=\mathbb{Q}(\zeta_{15})$ (`lf=74.40`, `lg=74.76`, `exc=0.44`, `p_floor=0.999`, `p_cold>=0.39`):
1. **Collection & Cofactorization:** Zero-MMU `64B`-aligned `+ls64` 2x/4x scan (`106/256 + 46/512`, `c_scan_zero=0.5447`, `c_cof=1.08477`, `ipc_sieve=3.7299`, `ipc_tot=5.3593`, `relation_collection<=105.700042`, `replay_a_tables<=102.5385`, `band_split<=83.5`; Band-1a `LD64B`/`ST64B` TX+RX `1.815` Ir/hit, Band-2 `LD64B` RX drain `-0.250` Ir/hit, replay prefix+memset `c_lbkt=1.88`).
2. **Linear Algebra:** 148-run matched explicit-middle-prime `[0.70,0.80]` Surplus-6 `L-LA` + exact topological `Cascade-FVS` (`nl_cap=0.0000460`, `sw_cap=0.0001050`, `linear_algebra<=102.0265`, `matrix_generator<=95.7603`, `8.730 EiB` dense RAM; `16`-vec `LD64B` SpMV `6.375<=6.40` Ir/vec-entry).
3. **Descent:** Mode-A `E_16` Gram-ellipsoid (`LX=68.25`, `c_thin=0.18`) + Random Brent-Suyama-12 Kronecker-NTT3 ECM (`both_individual_logs_exp<=102.266833`, `Phi_tree=0.477747<=0.48`, `mu_min=1100.54`).

Run `python3 -I -B audit_cm.py <<< '{}'` (`part="core"`, `10/10`) or `python3 -I -B audit_cm.py <<< '{"part":"diagnostics"}'` (`9/9`).

Round 2 resubmission of the verified 2^108.041898 package; content unchanged, see the submission note.
