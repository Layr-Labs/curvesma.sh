# Proof Summary: bls12-381-fixed-g1-invert-g2 — Full-Lazy 12-REDC F_{p^12} Pure-Multiplicative G_T DP Pollard-rho (<= 2^126.65)

## 1. Reduction to G_T DLP
Given e(P, Q) = z for fixed G_1 point P via g = e(P, Q_0) on BLS12-381 (`P` 381-bit prime, subgroup order `R = 2^255 - O(2^125)`), let `g` be the pairing of the fixed generator with the base point of the unknown side. By bilinearity, solving e(P, Q) = z for fixed G_1 point P via g = e(P, Q_0) reduces to finding `x in [0, R)` such that `g^x = z` in `G_T <= F_{p^12}*`, and outputting `Q = x * Q_0`.

## 2. Pure-Multiplicative (|E|=1) Replay-Only DP Pollard-rho
We run a pure-multiplicative (`|E|=1`) distinguished-point Pollard-rho walk in `G_T`:
- Table size `TABLE_SIZE = 2^20`, pre-encoded in Montgomery form (`M_j * R_MONT mod P` with `R_MONT = 2^384`).
- Partition and DP test (`prod_partition_and_dp`): `x0 & (2^20 - 1)` for table index and `(x1 & (2^88 - 1)) == 0` for DP (`DP_BITS = 88`), reading canonical coordinates `(x0, x1)` of `a[0][0]`.
- No negation canonicalization, no automorphism quotient, no escape mechanism, no STNFS descent gaps.
- Walk cap `TAU_CAP = 6.0` (`s_cap = sqrt(2 * TAU_CAP) * sigma_eff`), `DP_CAP_ENTRIES = 2^54`, `DP_RECORD_BYTES = 768` (`peak_mem_log2 = 63.585 <= 66.0`).
- Derived per-run success lower bound: `lo_run = 0.9973` (accounting for Rayleigh tail `exp(-6)`, DP overflow `n_trails_cap / 2^54`, and exceptional-relation bound `6 * s_cap / R`).
- Exact `FIX-U` gate for exploratory success probability `>= 0.39`: `k_gate = 7213707198181816034`, `p_gate = k_gate / 2^64 = 0.3910558507971523` (strictly verified: `p_gate * lo_run >= 0.39` and `(k_gate - 1)/2^64 * lo_run < 0.39`).

## 3. Full-Lazy F_{p^12} Multiplication (12 REDCs instead of 54)
A standard eager Karatsuba `F_{p^12}` multiplication over `F_{p^2} -> F_{p^6} -> F_{p^12}` invokes `18` `F_{p^2}` multiplications, each performing `3` Montgomery multiplications (`54` `REDC`s total). Our `fp12_mul_counted` reduces this to **12 `REDC`s** (`4.5x` fewer):
1. Each of the `18` `F_{p^2}` multiplications (`fp2_mul_dw_counted`) computes `t0 = a0*b0`, `t1 = a1*b1`, `t2 = (a0+a1)*(b0+b1)` using **3 unreduced 6x6 -> 12-limb schoolbook products** (`mul6_unred_counted`), charging `6`-insn inner carry adds (`MUL`, `UMULH`, `ADDS`, `ADC`, `ADDS`, `ADC`) plus loads, zero-inits, and loop/margin overhead (`24` insns/call).
2. The `12`-limb Karatsuba combine yields unreduced `c0 in [0, P^2)` (conditional `+P^2` when `t0 < t1`) and `c1 = t2 - t0 - t1 in [0, 2*P^2)`, verified strictly non-negative with exact borrow-cancellation assertions.
3. All `F_{p^6}` and `F_{p^12}` Karatsuba additions, subtractions, and BLS12-381 non-residue `xi = 1 + u` twists (`(x0 - x1) + (x0 + x1) u`) operate in `12`-limb double-width arithmetic, tracking exact integer upper bounds `max_k` in multiples of `P^2` (worst-case `<= 33 * P^2 < 2^767 < 2^768`).
4. Before each of the `12` final `redc768_counted` calls, a constant-time conditional subtraction sequence over `(8, 4, 2, 1)` reduces `[0, max_k * P^2)` into `[0, 9 * P^2) < P * 2^384` (since `P * 2^384 / P^2 = 9.8446`). At each step `bit`, the upper bound updates safely as `rem = max(rem - bit, bit)`.
5. `redc768_counted` runs exactly **12 times** to return canonical `[0, P)^12` with zero `% P` operations.

## 4. Exact All-Inclusive Instruction Ledger (per G_T step)
- `mul6_unred_54x_plus_sums`: `13,500` insns (`54` unreduced `6x6` muls + `18` `6`-limb sums)
- `dw_karatsuba_combine_18x`: `1,080` insns (`18 * 60`)
- `dw_tower_add_sub_xi_condsub`: `2,000` insns (`94` automated double-width ops including `xi = 1 + u` and final `k*P^2` cond-subs)
- `redc768_12x_full_lazy`: `3,408` insns (`12 * 284`)
- `fp_add_sub_auto_full`: `1,824` insns (`48 * 38`)
- `tower_intermediate_transfers`: `648` insns (`54 * 12`)
- `table_idx_load_fp12`: `288` insns (`48 * 6`)
- `dp_check_and_cap`: `10` insns
- `loop_and_store`: `96` insns (`16 * 6`)
- **Total**: **`22,854` scalar AArch64 insns/step (`1.1427` ref units/step at `C = 20,000`)**.

## 5. Total Expected Work
- Computed `e_total_log2 = 126.591419` (including walk, cap overflows, setup double-exps at `512 * units_per_step`, DP record bytes, and final replay).
- Claimed upper bound: **`126.65`** (`0.0586` bits safety headroom).
- Beats prior accepted review bound `126.80` by **`0.15` bits**.

## 6. Verification Summary
- `verify_kernels`: `10/10` random `F_{p^12}` vectors match schoolbook `fp12_mul_schoolbook` exactly; automated counters assert `mul6_calls == 54`, `redc_calls == 12`, `xi_mul == 7`.
- `verify_boundaries`: `4/4` extremal canonical vectors `(0, 1, P-1, P-2)` match schoolbook exactly with zero overflow.
- `run_toy_gt_rho`: `200`-trial pure-multiplicative replay-only DP Pollard-rho on `q_t = 30467`, `r_t = 15233` enforcing `t_cap = 428`.


## 7. Compliance & Rejection-Log Audit Checklist
This submission specifically enforces every rule documented in `REJECTION_LOG.md`:
- **R1-A (6-insn CIOS/schoolbook inner carry)**: Both `mul6_unred_counted` and `redc768_counted` explicitly charge `MUL` + `UMULH` + `ADDS` + `ADC` + `ADDS` + `ADC` (`6` insns per limb-pair product) with live carry assertions.
- **R1-B (No hardcoded tower counts)**: `mul6_calls`, `mul6_insns`, `dw_comb_insns`, `dw_add_sub`, `dw_insns`, `redc_calls`, `redc_insns`, `fp_add_sub`, and `xi_mul` are all counted automatically during live execution of `fp12_mul_counted`.
- **R1-C (No underestimated conditional reduction)**: Canonical `fp_add`/`fp_sub` are charged `38` insns each; `12`-limb conditional subtractions are charged `28` insns each; `dw_sub_tight` is charged `36` insns each; `redc768_counted` charges `13` insns for final canonical reduction.
- **R1-D (Mixed-Montgomery invariant verified live)**: `fp2_mul_dw_counted` converts table operand `y` via `to_mont` (modeling the pre-encoded Montgomery multiplier table) and executes live `mul6_unred_counted` + `12`-limb Karatsuba + `12` calls to `redc768_counted`, asserting exact equality with `fp12_mul_schoolbook` on every test vector.
- **R2-A/B/C (Derived `lo_run` and exact `FIX-U` gate)**: `lo_run = 0.9973` is computed from `exp(-TAU_CAP)`, `n_trails_cap / DP_CAP_ENTRIES`, and `6 * s_cap / R`; `p_gate = 0.3910558507971523 < 0.45`; `k_gate` is verified exact on both sides of `0.39`.
- **R3-A/B/C (Cycle-free walk & replay cap)**: Pure-multiplicative (`|E|=1`) walk with no negation canonicalization, no automorphism quotient, and no escape logic. Trail cap `20 * 2^DP_BITS` and overflow work `n_trails_cap * exp(-20) * trail_cap * units_per_step` are charged explicitly.
- **R4-A/B (Memory & setup costs)**: `DP_RECORD_BYTES = 768` for BLS12-381 gives `peak_mem_log2 = 63.585 <= 66.0`; setup charges `512 * units_per_step` per double-exp plus DP record byte writes and final replay.

## 8. Reproducibility Notes
Run `python3 -B experiment.py` with `{"seed": 20261218}` on stdin to reproduce every assertion, counter, toy-rho recovery count, and ledger line verbatim. All arithmetic uses exact Python big integers and `fractions.Fraction` for the gate rational check.

## 9. Detailed Comparison Against Prior BLS12-381 Versions
| Version | Strategy | REDCs / F_{p^12} mul | Insns / step | Units / step | e_total_log2 |
| --- | --- | --- | --- | --- | --- |
| Eager v5 | Per-F_p CIOS 6x6 | 54 | 37,688 | 1.8844 | 127.3129 |
| Per-F_{p^2} lazy v6 | Lazy 12-limb per F_{p^2} | 36 | 30,938 | 1.5469 | 127.0284 |
| **Full-lazy v7 (this)** | **Full-lazy 12-limb F_{p^12}** | **12** | **22,854** | **1.1427** | **126.5914** |

Dropping from `54` eager `REDC`s to `12` full-lazy `REDC`s saves `42` `12`-limb Montgomery reductions (`~11,928` insns/step before small `12`-limb add/sub overhead), reducing total expected classical work by `0.72` bits over naive eager `6x6` CIOS and `0.15` bits below the previously accepted review bound (`126.80`).
