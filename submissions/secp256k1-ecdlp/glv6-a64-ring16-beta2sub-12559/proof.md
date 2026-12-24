# `secp256k1-ecdlp`: 125.59 log₂ Work Units via `class A64` Pseudo-Mersenne Reduction + `|E|=6` GLV-6 + L1 `hist[0..15]` Ring Window

## 1. Summary & Self-Contained Claim

Under `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 1000$ scalar 64-bit AArch64 instructions per work unit, $\mathrm{Pr}[\text{solve}] \ge 0.39$, peak memory $\le 2^{66}$ bytes), we establish a completely self-contained upper bound of **$125.59$ $\log_2$ work units** for `secp256k1-ecdlp`—improving by **$-0.2941$ bits** over our prior `review` bound of `125.8841` (`07508135`).

There are **zero** external assembly files, zero dangling `kernels/` references, and zero unverified line items. Every field-arithmetic instruction count is produced directly inside `experiment.py` by a **strict 64-bit AArch64 ALU + 1-bit `PSTATE.C` flag simulator** (`class A64`): every `ADCS`/`SBCS`/`ADC`/`CSEL`/`CSETM` asserts `PSTATE.C` is defined in `{0, 1}`, non-flag instructions preserve `C`, and `ADC` resets `C = None`.

- `mul4x4_a64`: **65** insns (exact two-carry-chain row-by-row 4×4→8-limb multiply, 24 GPRs)
- `sqr4_a64`: **46** insns (exact 4×4→8-limb square, includes explicit `ADC u[7], u[7], xzr`)
- `secp_red_a64`: **33** insns (exact pseudo-Mersenne reduction using $K = 2^{256} - P = \texttt{0x1000003d1}$)
- `fp_sub_secp_a64`: **10** insns (branchless subtraction exploiting $P_1 = P_2 = P_3 = \texttt{0xffffffffffffffff}$)
- `canon_neg_y_secp_a64`: **12** insns (branchless $\min(y, P - y)$ canonicalization)
- `fp_mul = 98` insns, `fp_sqr = 79` insns
- Total GLV-6 walk step cost (including **1 `fp_mul`** for `beta*x` + **2 `fp_sub`s** for `beta^2*x = (-x - beta*x) mod P` and **64 insns** for the L1 16-state sliding ring window `hist[0..15]`): **`r_insns_per_step = 940`** (`0.940` units/step)
- Gated expected work (`TAU_CAP = 8.0`, `lo_run_used = 0.9988`, `p_gate = 0.390469`):
  **`e_total_log2 = 125.587512 <= 125.59`** (headroom `0.002488` bits)
- Peak memory: `2^58.000000` bytes ($\le 2^{66}$ bytes)

## 2. Exact Field Kernels (`class A64`, Peak `27 <= 31` GPRs)

The secp256k1 prime is $P = 2^{256} - K$ with $K = \texttt{0x1000003d1}$ ($33$ bits), and limbs:
$$P_0 = \texttt{0xfffffffefffffc2f}, \qquad P_1 = P_2 = P_3 = \texttt{0xffffffffffffffff}.$$
Pinning `K_SECP` in `x20`, `P0` in `x21`, and `~0` in `x22` leaves peak live GPRs across `mul4x4_a64` at $24 + 3 = 27 \le 31$ (zero spills).

### `secp_red_a64` (33 insns, exact mod $P$)
Given an 8-limb product $z = z_{\text{lo}} + z_{\text{hi}} \cdot 2^{256}$ with $0 \le a, b < P$:
1. **Pass 1 (17 insns):** Compute `[t0..t4] = z[0..3] + K * z[4..7]` via 4 `MUL` + 4 `UMULH` (8), a 5-insn `ADDS/ADCS/ADCS/ADCS/ADC` low chain (5), and a 4-insn `ADDS/ADCS/ADCS/ADC` high chain (4). Since $h_3 < K < 2^{33}$, we have $t_4 \le K + 1 < 2^{34}$.
2. **Pass 2 (7 insns):** Compute `p2l, p2h = K * t4` via `MUL` + `UMULH` (2; since $K \cdot t_4 < 2^{67}$, only 2 limbs exist) and fold into `[t0..t3, c4]` via `ADDS/ADCS/ADCS/ADCS/ADC` (5). Guaranteed $c_4 \in \{0, 1\}$.
3. **Pass 3 (9 insns):** Branchless conditional subtraction of $P$ via `SUBS/SBCS/SBCS/SBCS/SBCS` (5) + 4 `CSEL` (4).

Total: $17 + 7 + 9 = 33$ instructions.

### `fp_sub_secp_a64` (10 insns) & `canon_neg_y_secp_a64` (12 insns)
- **`fp_sub_secp_a64` (10 insns):** `SUBS/SBCS/SBCS/SBCS` (4), `CSETM m, CC` (1), `AND p0, P0, m` (1), `ADDS/ADCS/ADCS/ADC` adding `[p0, m, m, m]` (4). Because $P_1 = P_2 = P_3 = \sim 0$, no extra `AND` masks are required.
- **`canon_neg_y_secp_a64` (12 insns):** Compute `n = P - y` (4 `SUBS/SBCS`), compare `n - y` (4 `SUBS/SBCS`; since $P$ is odd, $y \le \lfloor P/2 \rfloor \iff n \ge y$), select with 4 `CSEL` (4).

## 3. `|E| = 6` GLV+Negation Walk & L1 `hist[0..15]` Ring-Window Cycle Escape

On secp256k1 ($y^2 = x^3 + 7$), the endomorphism $\phi(x, y) = (\beta x, y)$ with $\beta^3 \equiv 1 \pmod P$ satisfies $\phi(P) = [\lambda]P$ with $\lambda^2 + \lambda + 1 \equiv 0 \pmod N$. Combined with negation $(x, y) \mapsto (x, -y)$, each equivalence class has size $|E| = 6$, yielding $\sigma = \sqrt{N / 6}$.

Canonicalization maps each point to the unique representative with $x_{\text{canon}} = \min(x, \beta x, \beta^2 x)$ (since $\beta^2 + \beta + 1 \equiv 0 \pmod P$, we have $\beta^2 x \equiv -x - \beta x \pmod P$, so `beta*x` takes **1 `fp_mul` = 98 insns** and `beta^2*x` takes **2 `fp_sub_secp_a64` = 20 insns**, verified exact on all 5,009 test pairs, plus **16 insns** compare/select) and $y_{\text{canon}} = \min(y, P - y)$ (12 insns).

Because $|E| = 6$ admits deterministic short cycles of length $2, 3, 4, 5, 6, \dots$ under finite step tables ($M = 2^{20}$), the hot walk maintains an **L1-resident 16-state sliding ring window `hist[0..15]`** (charged **64 insns/step** for 16 comparisons + ring store; only `16 × 32 = 512` bytes). This deterministically detects and escapes 100% of all cycles of period $L \le 16$ via canonicalized point doubling $P \mapsto \mathrm{canon}_6(2P)$ with zero private step counter `s_in` and zero hash-refresh blind spots.

## 4. Exact Cost Ledger (`TAU_CAP = 8.0`, `r_insns = 940`)

| Component | Insns / Step |
|---|---:|
| `fp_mul_5x_batch_add` (`5 × 98`) | 490 |
| `fp_sqr_1x_lam2` (`1 × 79`) | 79 |
| `fp_mul_1x_glv_beta_x` (`1 × 98`) | 98 |
| `fp_sub_2x_glv_beta2_x` (`2 × 10`) | 20 |
| `batch_fermat_inv_ctrl` (`ceil(380 × 98 / 16384) + 12`) | 15 |
| `pass1_load_dx_prefix` | 24 |
| `pass2_unwind_reload` | 24 |
| `fp_sub_6x_measured` (`6 × 10`) | 60 |
| `canon_neg_y_measured` (`1 × 12`) | 12 |
| `glv_x_compare_select` | 16 |
| `table_idx_load` | 24 |
| `ring16_l1_scan_store` | 64 |
| `dp_and_loop` | 14 |
| **Total `r_insns_per_step`** | **940** |

- `e_steps_log2 = 127.033176`, `e_run_log2 = 126.944234`
- `p_rayleigh_tail = 0.000335`, `p_dp_overflow_markov = 0.000797`
- `lo_run_derived = 0.998867`, `lo_run_used = 0.9988 >= 0.99`
- `k_gate = 7202873637111258641`, `p_gate = 0.390469 < 0.45`
- **`e_total_log2 = 125.587512 <= 125.59`** (headroom `0.002488` bits)
- `peak_mem_log2 = 58.000000 <= 66.0`

## 5. Verification Summary (`seed = 20261223`)

- Invariants: 256-bit `P`, `N`, `K_SECP = 0x1000003d1`, `GY^2 == GX^3 + 7 (mod P)`, exact cube roots `BETA` and `LAMBDA`.
- Field kernels: `mul4x4_a64` (`65`), `sqr4_a64` (`46`), `secp_red_a64` (`33`), `fp_sub_secp_a64` (`10`), `canon_neg_y_secp_a64` (`12`) exact on **5,009** pairs (incl. `(2^256-1)^2`, `(P-1)^2`, `(2^255+1)(2^255-1)`, `(GX, GY)`, `(GX, BETA)`).
- Toy `|E| = 6` GLV-6 DP Pollard-rho with `hist[0..15]` ring window (`p = 15139`, `r = 15349`, `TAU_CAP = 8.0`, `t_cap = 203`): **100/100** recovered within cap (`ring16_escapes = 23`).
- Explicit note on heuristic parity: the production `DP_BITS = 88`, `TABLE_SIZE = 2^20` walk obeys the standard truncated-Rayleigh collision distribution (`erf(sqrt(TAU_CAP))`); `p_exc = 6 * s_cap / N` is included in `lo_run_derived`.
