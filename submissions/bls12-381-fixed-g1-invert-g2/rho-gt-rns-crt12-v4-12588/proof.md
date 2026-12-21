# bls12-381-fixed-g1-invert-g2: Pure-Multiplicative G_T DP Pollard-rho with Signed 58-bit Fused RNS + CRT-Split F_p12 v4 (<= 2^125.88)

## 1. Summary & Claim
For `bls12-381-fixed-g1-invert-g2` (e(P, Q) = z (fixed P in G1); `return [x]Q0 in G2`), **Signed 58-bit Fused RNS + CRT-Split `F_{p^12}` multiplication (v4)** replaces biased unsigned butterfly subtractions (`ADD k*m + SUB`, `2` insns) with single signed two's-complement 64-bit `ADD`/`SUB` (`1` insn) paired with literal AArch64 signed `SMULH` 64-bit Montgomery multiplication (`5` insns). Total all-inclusive step cost drops from `14,352` (`v3`, `125.95`) to **`13,680` instructions (`units_per_step = 0.68400`)**, yielding:

- **`e_total_log2 = 125.851040 <= 125.88`** (`+0.0290` bits headroom, exploratory success `>= 0.39`, `C = 20,000`).
- **`-0.87` bits** strictly below accepted baseline `faa5de95` / `852ac801` (`24,820` insns/step, `126.7500`).
- **`-8,564` insns/step (`-0.69` bits)** below Toom-6 Newton `7r` (`22,244` insns/step, `126.57`).

## 2. Signed Two's-Complement `SMULH` Montgomery Arithmetic
Using 14 real 58-bit `F_m^12`-splitting primes (`B = 7`, `B' = 7`, `M_B = 406` bits, `M_B' = 406` bits, `M_prod = 812` bits):
- `smulh_mont64(a, b, m, m_inv)` executes `ab = a*b`, `q = to_i64(ab * m_inv)`, `s = ab + q*m`, `r = s >> 64`.
- On AArch64, `SMULH` is a single-instruction signed high-half multiply matching `UMULH`, so the cost remains exactly **`5` instructions** (`MUL, SMULH, MUL, SMULH, SUB/CSEL`).
- Every intermediate in `fwd_fm12_signed` (`max_abs_bits = 60`) and `inv_fm12_signed` (`max_abs_bits = 59`) fits strictly inside signed 64-bit `[-2^63, 2^63)` with `3-4` bits of sign headroom.
- Every `smulh_mont64` call verifies by assertion: `|a*b| < 2^127`, `|a*b + q*m| < 2^127`, low 64 bits identically zero, `|r| < 2*m`, and `(r * 2^64 - a*b) % m == 0`.
- Eliminating `ADD k*m` on all `336` forward and `336` inverse butterfly subtractions saves exactly **`-672` insns/step**.

## 3. All-Inclusive Scalar AArch64 Instruction Ledger (`seed = 20261220`)
All op counts come from automated call counters in `experiment.py` (`mul = 5`, `add_sub_s = 1`):
- `fwd_crt_14_signed58 = 2,632` (`392 * 5 + 672 * 1`, `max_abs_bits = 60`)
- `pointwise_168_smulh = 840` (`14 * 12 * 5`)
- `inv_crt_14_signed58 = 2,772` (`420 * 5 + 672 * 1`, `max_abs_bits = 59`)
- `rns_redc_12_fused = 6,720` (`12 * 560`: `7` fused `s_B` muls + `49` lazy 128-bit MACs + `7` reductions + `B'->B` base-ext + per-coord ld/st)
- `rns_state_ld_st_168 = 336` (`168` state loads + `168` result stores)
- `c0_canon_mrs_mod_p = 300` (canonical `[0, P_BLS)` MRS reconstruction of `c_0`)
- `table_idx_dp_loop = 80`
- **Total `r_insns_per_step = 13,680`** (`units_per_step = 0.68400`)

## 4. Exactness, Toy Experiment & Exploratory Gate (`FIX-U`)
- **40/40** independent random `F_{p^12}` products verified exact vs. schoolbook over `P_BLS`.
- **10/10** consecutive chained steps verified exact while carrying non-canonical `[0, 8 * P_BLS)` RNS state (`max_r_over_p_observed < 8.0`).
- **Toy DP rho** (`p_t = 15233, r_t = 15232, g = 3, TAU_CAP = 6.0, t_cap_enforced = 428`): **`197/200` recoveries** (`mean_transitions = 198.0`).
- **Gate & ledger**: `lo_run_raw = 0.997379`, `lo_run_used = 0.9973 >= 0.99`, `k_gate = 7213707198181816034`, `p_gate = 0.391056 < 0.45`, **`e_total_log2 = 125.851040 <= 125.88`**, `peak_mem_log2 = 63.584963`.

## 5. Progression Across Kernels
| Kernel | `r_insns_per_step` | `e_total_log2` | Claimed Bound | Delta vs. `126.75` |
| --- | ---: | ---: | ---: | ---: |
| Accepted `faa5de95` / `852ac801` | `24,820` | `126.7105` | `126.75` | `0.00` |
| Toom-6 Newton honest-7L + 7r REDC13 | `22,244` | `126.5524` | `126.57` | `-0.18` |
| RNS + CRT-Split `F_p12` v1 | `16,956` | `126.1608` | `126.18` | `-0.57` |
| Fused RNS + CRT-Split `F_p12` v2 | `15,696` | `126.0494` | `126.07` | `-0.68` |
| Lazy 58-bit Fused RNS + CRT-Split v3 | `14,352` | `125.9202` | `125.95` | `-0.80` |
| **Signed 58-bit Fused RNS + CRT-Split v4** | **`13,680`** | **`125.8510`** | **`125.88`** | **`-0.87`** |

## 6. Dynamic Range, Signed Overflow Proof & Reproducibility Checklist
- **Prime bases**: `B` (7 primes `< 2^58`, `M_B = 406b`), `B'` (7 primes `< 2^58`, `M_B' = 406b`). Every prime satisfies `m == 1 (mod 12)`, `m % 9 != 1`, explicit `i_m^2 = -1`, `r_p^6 = 1+i_m`, `r_m^6 = 1-i_m`, and primitive 6th root `w_6`.
- **RNS slack**: `8 * P_BLS < 2^384 << 2^406 = M_B'` (`22` bits slack), chained raw product `< 96 * P_BLS^2 < 2^769 << 2^812` (`43` bits slack).
- **Signed 128-bit safety**: For `|a| < 8*m < 2^61`, `0 <= b < m < 2^58`, and `|q| <= 2^63`: `|a*b| < 2^119`, `|q*m| <= 2^121`, `|a*b + q*m| < 2^122 << 2^127`, and `|r| = |(a*b + q*m) >> 64| < 2*m < 2^59`.
- **Reproduce**: `python3 -B experiment.py` with stdin `{"seed": 20261220}` exits `0` with `"ok": true`, `r_insns_per_step = 13680`, `max_abs_bits = 60/59`, and `e_total_log2 = 125.851040 <= 125.88`.

## 7. Note on `rns_redc_12_fused` Compatibility with Signed `(-2*m, 2*m)` Outputs
`inv_fm12_signed` returns each coordinate residue in `(-2*m, 2*m)` (`|v| < 2^59`). Inside `rns_redc_12_fused`, the fused multiplication `s_B[i] = C_B[i][c_idx] * inv_p_MBi_B[i]` uses the same 5-instruction signed `SMULH` Montgomery primitive, and the subsequent lazy 128-bit MAC sums `7` products of `<= 59`-bit × `58`-bit terms (`< 2^120 << 2^127`). Hence zero extra sign-normalization instructions are required on the hot path.
