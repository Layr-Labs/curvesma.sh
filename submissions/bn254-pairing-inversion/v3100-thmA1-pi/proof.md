# BN254 `bn254-pairing-inversion` v3100-thmA1 Proof & Transparency Ledger
- **Claim (`FIX-U`):** `71.147039334 u` (`"71147039334"/"1000000000"`, `exp_run=72.505490419`, `gate_K=7194244577235879602`, `p_run>=0.999998`, `p_succ>0.39`).
- **Deltas:** `-37.291 mbit` vs `v3000` (`71.184330132`); `-197.770 mbit` vs `v2800` `CZ(-gamma)` (`71.344809657`); `-238.528 mbit` vs `35c90e21`/`47ab57fb`.
- **Sensitivities:** `cz_minus_gamma=71.344809657 u` | `plain_dickman_rho=71.197468014 u` | `no_ls64_scalar=71.287358 u`.
- **Base:** Identical armored `v2800` (`64x64` JointVor `0.6865`, `c6` pass, `Q14 _dr` fix, `z=11`, 186-run `W26-LA` `AR=128,W=18.0,col_lost_dyn=0`).
## 1. Fast Exact 80-bit Integer Theorem A1 (3-Layer Disclosure)
1. **Layer 1 (UNCONDITIONAL):** `fd_bounds.py::thm_a1_lb()` runs live (~2.1s, zero blob) using exact 80-bit fixed-point `math.sumprod` (`S=2^80`, `ROUND_FLOOR` on lower bounds, `ROUND_CEILING` on `denom_hi=u_hi-term1_lo` per `L1W6-F1`, `*(1-1e-14)` downward rounding), Dusart (2018) Thm 4.2, `P_0=10,540,000`, `M=2,000`, `um=7.35`. Bit-exact parity (`max_diff=0.000e+00`) vs 50-digit `Decimal` at `P_0=2M,M=2000`.
2. **Layer 2 (GRH-CONDITIONAL):** `O_{K_h}` transfer assumes **GRH** (Grenie-Molteni 2019) + standard NFS heuristic.
3. **Layer 3 (Scope):** Saves **0 AArch64 insns** vs `v2800` (`is_algorithmic_cut = false`).
## 2. Ledger (`log2 u`, Verbatim Synced) & Flat-64 RAM
`log2_V=84.401564`, `collection=72.368457244`, `two_logs=68.493013801`, `lists=67.137557169`, `la=62.316568275`, `gen=57.801233648`, `split=63.697296249`, `misc=61.767831224`, `fb=61.018961780`, `sm=60.258000587`, `gtree=59.967212171`, `wrapper=53.712288`, `cert=50.000001`, `canon=49.878205833`, `log_reconstruct=45.970288208`, `chi_setup=35.712287621`, `verify=11.000001`.
RAM: `emit=63.5493`, `list=63.9189`, `f_node=63.3942`, `score=54.5837`, `total=98.0335<100`.
