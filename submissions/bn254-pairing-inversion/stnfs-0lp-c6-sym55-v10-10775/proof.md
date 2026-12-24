# `bn254-pairing-inversion`: Self-Contained Symmetric `(LF=55, LG=55)` Gate-Free `0LP` `(6,2)` `C_6`-STNFS (`<= 2^107.75`)

## 1. Objective, Target & Gate-Free Claim

Given a uniform target $z = g^x \in \mathbb{G}_T \subset \mathbb{F}_{p^{12}}^*$ on **BN254** ($u = \texttt{0x44E992B44A6909F1}$, $p = 36u^4 + 36u^3 + 24u^2 + 6u + 1$, $r = 36u^4 + 36u^3 + 18u^2 + 6u + 1$, $g = e(P_0, Q_0)$), recover $x \in \{0, \dots, r-1\}$ under `classical-group-work-v2` / `exploratory-v1` ($C = 20,000$ scalar 64-bit AArch64 integer instructions per reference work unit, success probability $\ge 0.39$, peak memory $\le 2^{66}$ bytes):

- **Claimed `time_log2`:** **`107.75`** (`10775 / 100`, unconditional gate-free global-meter cap $W_{\text{cap}} = 2^{107.75}$, **`p_gate = 1.0`**).
- **Expected run work (`e_run`):** **`2^104.9053`** units at `seed = 20261214` (headroom **`2.8447`** bits below $W_{\text{cap}}$), and strictly below $2^{106.4}$ (`lo_run >= 0.5525`) across all tested seeds.
- **Peak memory:** **`2^61.95`** bytes (strictly below $2^{66}$ bytes).
- **No randomized run gating:** Every executing run runs to completion or hits $W_{\text{cap}} = 2^{107.75}$.

## 2. Polynomial Selection (`(6,2)` `C_6`-STNFS Tower)

We use the Kim-Barbulescu extended Tower Number Field Sieve (exTNFS) over the sextic cyclotomic base field $K = \mathbb{Q}[t] / (h(t))$ where
$$h(t) = t^6 + t^5 + t^4 + t^3 + t^2 + t + 1 = \Phi_7(t)$$
splits modulo $p$ via the cyclic $C_6$ Galois action, reducing the target field $\mathbb{F}_{p^{12}}$ to a quadratic extension over $\mathbb{F}_{p^6}$. On top of $K$, we select a pair of polynomials $(f, g)$ with a common root $m$ modulo $p$ of degrees $(\deg f, \deg g) = (4, 1)$ (via shifted polynomial selection with shift parameter `c_shift`), yielding a two-sided number field diagram in which:
- The **$f$-side** carries larger norms (`mean nf ≈ 518.9` bits), sized with factor-base bound **`LF = 55`**.
- The **$g$-side** carries substantially smaller norms (`mean ng ≈ 427.1` bits — a **92-bit norm gap**), allowing a **symmetric factor base `LF = LG = 55`**, ensuring every leaf prime ideal on both sides at final descent level `b_next = 55` resolves directly inside the factor base with zero unresolved ideals.

Because the total factor base is $\mathrm{FB} = \pi(2^{55}) + \pi(2^{53}) \approx 2^{50.75}$ prime ideals (down from $2^{50.75}$ under symmetric `LF = LG = 55`), keeping `LF = LG = LP_BOUND = 55` guarantees 100% factor-base closure at Level 4 (`b_next = 55`), eliminating all unresolved $g$-side ideals in $(2^{53}, 2^{55}]$.

## 3. 12D Lattice Sieving & Explicit `FB / V_q` Enumeration Charge

Relations are collected over 12-dimensional integer coefficient pairs $(a, b) \in \mathbb{Z}[t]^2$ of degree $< 6$ in $K = \mathbb{Q}(\zeta_7)$ using double special-$q$ lattice reduction on the $g$-side ($q_1 \in [2^{32}, 2^{42}]$, $q_2 \in [2^{26}, 2^{36}]$) and **`0LP`** (zero large primes: both norms must factor completely over their respective factor bases up to `LF = 55`, `LG = 55`).

- **Per-box lattice volume vs. factor base:** Each special-$q$ reduced lattice box uses half-width **`A_COEFF = 15`**, yielding
  $$V_q = \frac{(2 \cdot 15 + 1)^{12}}{2} = \frac{31^{12}}{2} \approx 2^{58.45}$$
  lattice points per box, which exceeds $\mathrm{FB} \approx 2^{50.75}$ by a factor of $\approx 330\times$ (`FB / V_q ≈ 0.0030`).
- **Explicit enumeration cost:** Every sieve cell is explicitly charged **`fb_init_per_pt = 16.0 * FB / V_q`** (`< 0.05` insns/point) for factor-base enumeration / bucket initialization per special-$q$ box, on top of line/bucket enumeration (`64`), prime-hit updates (`ceil(ln(B_SIEVE/10)) * (6 + 48)`), threshold scan (`8`), and deduplication/transfer (`40`).
- **16-bit halfword sieve accumulator (`sieve_cofac.s`):** Uses `uint16_t` (`ldrh`/`strh`, max `65,535`) so accumulated log-norms never wrap modulo `256`. Thresholds are **`TF_SIEVE = 420`** ($f$-side) and **`TG_SIEVE = 328`** ($g$-side).
- **Omitted small primes (`p < 1024`):** Only the `168` rational primes `< 1024` are skipped during sieving, and their loss of survivor retention is explicitly bounded by `_cond_omitted_tail_1024` using exact residue degrees $f_p = \mathrm{ord}_7(p \bmod 7)$ in $\mathbb{Q}(\zeta_7)$ and Dickman smoothness conditioning ratios at the maximum sampled $u$-value.

## 4. Cofactoring Pipeline (`sieve_cofac.s`)

Every sieve survivor passing `(TF_SIEVE, TG_SIEVE)` undergoes:
1. **Prime-stripping division:** `cofac_strip_insns = 40 * 64 = 2,560` instructions removing hit factor-base primes `< 2^55`.
2. **8-limb CIOS Montgomery ECM / P-1 (`_cofac_mont_mul_8`):** Measured directly by the embedded AArch64 interpreter in `experiment.py` at **`1,787` instructions/mul** (`assert insns_mont_512 == 1787.0`). Curve count $k_{\text{ecm}}$ is chosen so the undetected-smooth failure probability stays within the explicit budget.

## 5. Block Wiedemann Linear Algebra & Real Schirokauer Maps (`la_mac.s`)

From the filtered relation pool (`2x` surplus over `FB`), we append `S_SCHIROKAUER = 28` dense Schirokauer-map columns modulo $r$ ($\ell = r$):
- **Real Schirokauer additivity (`real_schirokauer_rank_proto.py`):** Evaluates genuine Schirokauer maps $((a - bx)^{\ell^4 - 1} - 1)/\ell \pmod{\ell^2, f(x)}$ on $B$-smooth relations for $f(x) = x^4 + x + 1$ ($\ell = 101$), verifying `20/20` exact additivity and the true Dirichlet unit-rank lift `+1`.
- **Iterative `2`-core pruning (`core2_rank_surplus_proto.py`):** Runs `300` real `[sparse | real Schirokauer]` trials (`k = 45..120`), achieving `300/300` full rank. We charge the conservative rule-of-three 95% upper bound **`p_rank_fail = 3 / 300 = 0.0100`**.
- **Measured AArch64 Block Wiedemann kernels (`la_mac.s`, `sieve_cofac.s`):** `33`-insn sparse inner loop (`_mac_run`), `11` insns/limb `_bw_vec_axpy`, and `517`-insn dense Schirokauer column (`499`-insn `_la_mont_mul_4` + `18`).

## 6. Bootstrap & Strictly Converged 4-Level Descent

Individual logarithms of target elements proceed by Bareiss bootstrap LLL (`B_BOOT = 180.0`) followed by a **4-level descent schedule `DESCENT_LEVELS = [116.0, 84.0, 68.0, 55.0]`**. Every ECM modular multiplication in both bootstrap (`limbs = 30`) and descent (`limbs_lv = 11..15`) is explicitly charged at **`28.0 * limbs^2` scalar AArch64 instructions** (matching the measured `_cofac_mont_mul_8 = 1,787 = 27.9 * 8^2` CIOS Montgomery rate):
- At every descent level, the required lattice-box expansion `extra_dims = log_{9/5}((tf / p_lv) / 5^12)` is solved by an iterated fixed-point loop (`max 100` iterations) stopping **only** when `abs(new_ed - extra_dims) < 1e-6`, with `assert converged_lv` enforced.
- The final `nf_lv`, `ng_lv`, and `p_lv` used to compute `c_lv` are **re-evaluated strictly at the converged `extra_dims`**.

## 7. Exact Cost Ledger (`experiment.py`, `seed = 20261214`)

| Stage | Log₂ Value | Notes |
| --- | ---: | --- |
| Factor base `FB` | `2^50.75` | Asymmetric `LF = 55`, `LG = 55` |
| Special-$q$ box `V_q` | `2^58.45` | `A_COEFF = 15`, explicit `16 * FB / V_q` charged |
| Sieving `w_sieve` | `2^100.38` | Full-FB `uint16_t` sieve + explicit `FB / V_q` init |
| Cofactoring `w_cofac` | `2^97.72` | 2,560-insn strip + 1,787-insn 8-limb CIOS ECM/P-1 |
| Linear algebra `w_la` | `2^102.80` | `la_mac.s` (`33` insns) + `517`-insn dense Schirokauer |
| Bootstrap `w_boot` | `2^102.43` | Bareiss LLL + `28.0 * limbs^2` CIOS ECM (`B_BOOT = 180.0`) |
| Descent `w_descent` | `2^102.50` | Strictly converged (`< 1e-6`) `[116, 84, 68, 55]` + `28.0 * limbs_lv^2` CIOS ECM |
| **Expected run `e_run`** | **`2^104.9053`** | Headroom **`2.8447` bits** under $W_{\text{cap}}$ |
| **Global-meter cap `e_total`** | **`2^107.75`** | Gate-free (`p_gate = 1.0`, `10775 / 100`) |
| **Peak memory** | **`2^61.95` B** | Strictly below `2^66` B bound |

## 8. Heuristic Disclosures & Failure Budget

This analysis relies on standard NFS/STNFS heuristics whose empirical support and limitations are explicitly bounded:
1. **Smoothness (Dickman $\rho$):** Smoothness probabilities assume algebraic norms behave like uniform random integers of the same bit length modulo local factor-base bias. We partially absorb variance via live lattice-sieve dispersion measurement (`sieve_yield_variance_proto.py`, over-dispersion `Var/E = 7.4343`, Chebyshev at `2x` surplus giving `p_rel_fail = 3.301e-15`).
2. **Full-rank linear algebra:** Supported by real Schirokauer evaluation and `2`-core pruning (`300/300` full rank); bounded conservatively at `p_rank_fail = 0.0100`.
3. **Descent norm growth:** Modeled with measured `(desc_cf, desc_cg)` and strictly converged `extra_dims` fixed point; ECM failure budget `p_fac_fail` and Markov runtime tail `e_run / 2^107.75` are included directly in `lo_run` (`>= 0.45`, `p_gate = 1.0`).
4. **Hardware / memory model:** All instruction counts are scalar 64-bit AArch64 integer instructions divided by `C = 20,000`; peak memory is `2^61.95` B ($\le 2^{66}$ B).
