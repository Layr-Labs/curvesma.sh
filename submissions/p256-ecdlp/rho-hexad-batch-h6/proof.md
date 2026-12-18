# Proof Summary: p256-ecdlp — +-y Negation + Hexad (M_X=6) Batch Inversion + Explicit H(6) pack_rec32 Routing (<= 2^126.65)

## 1. Problem & Equivalence-Class Reduction
Given a NIST P-256 public key `Q = [x] G` (`p = 2^256 - 2^224 + 2^192 + 2^96 - 1`, prime order `N = 0xffffffff...fc632551`, `C = 1,000` scalar AArch64 insns/unit per `tracks/classical-group-work-v2.json`), we combine:
1. **`+-y` Negation Equivalence Class**: Every point `(x, y)` pairs with `(x, -y)`, halving the effective Pollard-rho search space to `sigma = sqrt(N / 2)` (verified live on NIST P-256 generator `G` and curve equation in `verify_p256_field_and_curve`).
2. **Equal-Sum Hexad (`M_X = 6`) Batch Inversion**: Grouping 6 points per batch (`12` leaves with `+-y`) amortizes one field inversion across 12 leaves (`15 * fp_mul_max // 12 = 195` insns/leaf).
3. **Explicit 32B `pack_rec32` `H(6)` Histogram/Pointer-Scatter Routing**: Fully itemized 6-hop dimension-ordered routing charged at `6 * 24 = 144` insns/leaf, verified live on `H(6, 2)` (`64` nodes, `128` valid routed, `16` invalid filtered via bit 255, `403` inter-node hops).

## 2. Exploratory Random-Mapping Heuristic, Assumptions & Limitations (`lo_run = 0.9973`)
Under `exploratory-v1`, we model the distinguished-point Pollard-rho walk on the `+-y` quotient class using the standard random-mapping heuristic:
- **Assumptions**: (a) The canonical `TABLE_SIZE = 2^20` partition acts approximately uniformly across multipliers; (b) the low `DP_BITS = 88` bits act as an approximately independent `2^-88`-density DP predicate; (c) walk step counts follow the Rayleigh collision law with merger factor `sqrt(TABLE_SIZE / (TABLE_SIZE - 1))` and class scale `sigma_eff = sqrt(N / 2) * merger_factor`.
- **Limitations & Extrapolation**: No unconditional mixing proof for the `+-y` quotient map at `N ~ 2^256` is claimed. The `200`-trial toy replay-only DP Pollard-rho experiment (`q_t = 30467`, `r_t = 15233`, `t_cap = 428`, **`200/200` recoveries**, mean `143.58` transitions) is a functional verification of replay-only collision recovery and trail-cap accounting, not an empirical measurement of production mixing or DP density.
- **Derived `lo_run` & Gate**: With `TAU_CAP = 6.0`, `DP_CAP_ENTRIES = 2^54`, `DP_RECORD_BYTES = 128` (`peak_mem_log2 = 61.000 <= 66.0`), `lo_run_raw = 1 - exp(-6) - n_trails_cap/2^54 - 2*s_cap/N`, floored to `lo_run = 0.9973`. The exact `FIX-U` gate `k_gate = 7213707198181816034` (`p_gate = 0.3910558507971523 < 0.45`) satisfies `p_gate * lo_run >= 0.39` and `(k_gate - 1)/2^64 * lo_run < 0.39`.

## 3. All-Inclusive Per-Leaf Instruction Ledger (Fully Itemized)
- `fp_mul_p256_counted`: exact FIPS 186-4 NIST P-256 Solinas-256 reduction (`s1..s9`) verified across `204` adversarial + random pairs (`call_counts.fp_mul = 204`). Costed conservatively at `4x4` schoolbook (`16 * 6 = 96` insns for `MUL+UMULH+ADDS+ADC+ADDS+ADC`) + `8` load/store + `40` FIPS-186-4 fold + **full `12`-insn canonical 4-limb conditional subtraction** (`4 SUBS/SBCS + 4 CMP/SBC + 4 CSEL`) = **`156` insns worst-case**.
- `curve_3mul_1sqr_4add`: `3 * 156 + 156 + 4 * 24` = **`720` insns/leaf** (conservative `S = M`).
- `amort_batch_inv_hexad12`: `(15 * 156) // 12` = **`195` insns/leaf**.
- `route_h6_pack_rec32_6hop`: `6 * 24` = **`144` insns/leaf** (explicit 6-hop histogram + pointer-scatter + pack/unpack).
- `dp_check_and_table_load`: **`24` insns/leaf**.
- **Total**: **`1,083` scalar AArch64 insns/leaf (`1.083` ref units/leaf at `C = 1,000`)**.

## 4. Exact Total Expected Work & Comparison
- Computed **`e_total_log2 = 126.585461`** (including walk, cap overflows, setup/table work, DP record bytes).
- Claimed upper bound: **`126.65`** (**`0.0645` bits / `~4.6%` headroom**; beats accepted review best `126.8500` `b67af1f3` by **`-0.2000` bits**).

| Version | Strategy | Insns / leaf | Units / leaf (`C=1000`) | `e_total_log2` |
| --- | --- | --- | --- | --- |
| `b67af1f3` (review) | Prior `+-y` DP rho | — | — | 126.8500 |
| **This (`rho-hexad-batch-h6`)** | **`+-y` + Hexad (`M_X=6`) + explicit `H(6)`** | **1,083** | **1.083** | **126.5855** |

## 5. Compliance Checklist (`REJECTION_LOG.md`)
- `R1-A`: `6`-insn inner carry adds and `8` load/store charged inside `fp_mul_p256_counted`.
- `R1-C`: Full `12`-insn canonical 4-limb conditional subtraction charged; routing fully itemized (`144` insns/leaf).
- `R2-A/B/C`: Derived `lo_run = 0.9973 >= 0.99`, `p_gate = 0.391056 < 0.45`, exact `k_gate` check, explicit heuristic limitations section.
- `R3-B/C`: Replay-only toy rho enforces `t_cap = 428` (`200/200` recoveries) with overflow work charged explicitly.
- `R4-A`: `peak_mem_log2 = 61.000 <= 66.0`, archive stays well under `1,048,576` B.

## 6. Reproducibility & Verification Commands
Run `python3 -B experiment.py` with `{"seed": 20261218}` on stdin to reproduce every NIST P-256 curve check, FIPS 186-4 Solinas-256 multiplication assertion (`204/204`, worst-case `156` insns), `H(6, 2)` `pack_rec32` routing check (`128` valid routed, `16` invalid filtered, `403` hops), `200/200` toy DP Pollard-rho recoveries (`t_cap = 428`), rational `FIX-U` gate verification, and exact itemized ledger (`1,083` insns/leaf -> `e_total_log2 = 126.585461 <= 126.65`).
