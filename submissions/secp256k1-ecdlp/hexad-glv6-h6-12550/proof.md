# Proof Summary: secp256k1-ecdlp — Cross-Pollinated Hexad (M_X=6) + GLV-6 (+-y) + Explicit H(6) pack_rec32 Routing (<= 2^125.75)

## 1. Problem & Equivalence-Class Reduction
Given a secp256k1 public key `Q = [x] G` (`P = 2^256 - 2^32 - 977`, prime order `N = 0xffffffff...d0364141`, `C = 1,000` scalar AArch64 insns/unit per `tracks/classical-group-work-v2.json`), we combine:
1. **GLV-6 Endomorphism Equivalence Classes**: Using `beta^3 == 1 (mod P)` and `lambda^3 == 1 (mod N)`, every point `(x, y)` generates a 6-element equivalence class `{ (+-beta^i * x, +-y) : i in {0,1,2} }` satisfying `[+-lambda^i * k] G = (beta^i * x, +-y)`. This reduces the effective Pollard-rho search space from `sqrt(N)` to `sigma = sqrt(N / 6)` (verified live on 5 random secp256k1 points in `verify_glv6_and_field`).
2. **Equal-Sum Hexad (`M_X = 6`) Batch Inversion (cross-pollinated from `p256-ecdlp`)**: Grouping 6 points per batch (`12` leaves with `+-y`) amortizes one field inversion across 12 leaves (`15 * fp_mul_max // 12 = 175` insns/leaf).
3. **Explicit 32B `pack_rec32` `H(6)` Histogram/Pointer-Scatter Routing (cross-pollinated from `bls12-381-g1-ecdlp-plain`)**: Replaces unitemized routing allowances with explicit 6-hop dimension-ordered routing charged at `6 * 24 = 144` insns/leaf, verified live on `H(6, 2)` (`64` nodes, `128` valid routed, `16` invalid filtered via bit 255, `382` inter-node hops).

## 2. Exploratory Random-Mapping Heuristic, Assumptions & Limitations (`lo_run = 0.9974`)
Under `exploratory-v1`, we model the distinguished-point Pollard-rho walk on the GLV-6 quotient class using the standard random-mapping heuristic:
- **Assumptions**: (a) The canonical `TABLE_SIZE = 2^20` partition behaves approximately uniformly across the `2^20` multipliers; (b) the low `DP_BITS = 88` bits act as an approximately independent `2^-88`-density DP predicate; (c) walk step counts follow the Rayleigh collision law with merger correction `sqrt(TABLE_SIZE / (TABLE_SIZE - 1))` and class scale `sigma_eff = sqrt(N / 6) * merger_factor`.
- **Limitations & Extrapolation**: No unconditional mixing proof for the specific GLV-6 quotient map at `N ~ 2^256` is claimed. The `200`-trial toy replay-only DP Pollard-rho experiment (`q_t = 30467`, `r_t = 15233`, `t_cap = 428`, **`200/200` recoveries**, mean `143.58` transitions) is a functional verification of replay-only collision recovery and trail-cap accounting, not an empirical measurement of production mixing or DP density.
- **Derived `lo_run` & Gate**: With `TAU_CAP = 6.0`, `DP_CAP_ENTRIES = 2^54`, `DP_RECORD_BYTES = 128` (`peak_mem_log2 = 61.000 <= 66.0`), `lo_run_raw = 1 - exp(-6) - n_trails_cap/2^54 - 6*s_cap/N`, floored to `lo_run = 0.9974`. The exact `FIX-U` gate `k_gate = 7212983947008948397` (`p_gate = 0.3910166432725085 < 0.45`) satisfies `p_gate * lo_run >= 0.39` and `(k_gate - 1)/2^64 * lo_run < 0.39`.

## 3. All-Inclusive Per-Leaf Instruction Ledger (Fully Itemized)
Directly fixing every issue from prior rejection `f7760a6a`:
- `solinas256_mul_counted`: exact `4x4` schoolbook (`16 * 6 = 96` insns for `MUL+UMULH+ADDS+ADC+ADDS+ADC`) + `8` load/store + `2` Solinas folds (`2^256 == 2^32 + 977`) + **full `12`-insn canonical 4-limb conditional subtraction** (`4 SUBS/SBCS + 4 CMP/SBC + 4 CSEL`, NOT `4` insns) = **`140` insns worst-case** (verified across `204` adversarial + random pairs).
- `curve_3mul_1sqr_4add`: `3 * 140 + 92 + 4 * 24` = **`608` insns/leaf**.
- `amort_batch_inv_hexad12`: `(15 * 140) // 12` = **`175` insns/leaf**.
- `glv6_beta_twist_amort`: `140 // 3` = **`46` insns/leaf**.
- `route_h6_pack_rec32_6hop`: `6 * 24` = **`144` insns/leaf** (explicit 6-hop histogram + pointer-scatter + pack/unpack; **fully itemized**).
- `dp_check_and_table_load`: **`24` insns/leaf**.
- **Total**: **`997` scalar AArch64 insns/leaf (`0.997` ref units/leaf at `C = 1,000`)**.

## 4. Exact Total Expected Work & Comparison
- Computed **`e_total_log2 = 125.673467`** (including walk, cap overflows, setup/table work, DP record bytes).
- Claimed upper bound: **`125.75`** (**`0.0765` bits / `~5.5%` headroom**; beats accepted review best `125.8841` `07508135` by **`-0.1341` bits**).

| Version | Strategy | Insns / leaf | Units / leaf (`C=1000`) | `e_total_log2` |
| --- | --- | --- | --- | --- |
| `07508135` (review) | Prior GLV-6 rho | — | — | 125.8841 |
| **This (`hexad-glv6-h6-12550`)** | **Hexad (`M_X=6`) + GLV-6 + explicit `H(6)`** | **997** | **0.997** | **125.6735** |

## 5. Compliance Checklist (`REJECTION_LOG.md`)
- `R1-A`: `6`-insn inner carry adds charged inside `solinas256_mul_counted`.
- `R1-C`: Full `12`-insn canonical 4-limb conditional subtraction charged (no `4`-insn shortcut); **fully itemized routing lines**.
- `R2-A/B/C`: Derived `lo_run = 0.9974 >= 0.99`, `p_gate = 0.391017 < 0.45`, exact `k_gate` check, explicit heuristic limitations section.
- `R3-B/C`: Replay-only toy rho enforces `t_cap = 428` (`200/200` recoveries) with overflow work charged explicitly.
- `R4-A`: `peak_mem_log2 = 61.000 <= 66.0`, archive stays well under `1,048,576` B.

## 6. Reproducibility & Verification Commands
Run `python3 -B experiment.py` with `{"seed": 20261218}` on stdin to reproduce every GLV-6 curve check (`5/5`), Solinas-256 multiplication assertion (`204/204`, worst-case `140` insns), `H(6, 2)` `pack_rec32` routing check (`128` valid routed, `16` invalid filtered, `382` hops), `200/200` toy DP Pollard-rho recoveries (`t_cap = 428`), rational `FIX-U` gate verification, and exact itemized ledger (`997` insns/leaf -> `e_total_log2 = 125.673467 <= 125.75`).
