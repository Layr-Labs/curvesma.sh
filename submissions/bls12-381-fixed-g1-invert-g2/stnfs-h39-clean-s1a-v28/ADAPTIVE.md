# Stage-4 Adaptive Descent Specification (`S1a`: Homogeneous `VL-087` + Uniform `K_Q = 64` + Pointwise `eta_hom`)

**Scope:** Stage-4 bootstrap (`SEP_BEST_S32 + 48D BKZ-30`), unified fundamental domain (`D_Vor` Ultra-Fortress `s_tile = 4`), shared-budget 16-bucket selector (`c_bkt = 887/500`, `Q_pad = 22`), homogeneous `VL-087` closure (`S_det = 80`, `K_Q = 64`), and modular `deg-(72, 24)` adaptive BFS empirical audit.

---

## 1. Stage-4 Operating Point (`S1a`, `two_u = 103.057186` -> Charged `103.0572`)

| Parameter | Value | Audit Module |
|---|---|---|
| Bootstrap lattice | `SEP_BEST_S32` + bounded-tour `48D` `BKZ-30` (`47` blocks, `C = 1`, `b_0`-only, `2,048/2,048` in `[2280, 2334]b`, $f$-side bootstrap for both target logs) | `verify_global_sm.py:verify_sep_best_bkz30_s32` |
| Bootstrap trial cost | `49,203,329,840,127 Ir` (`48,524,962,984,959` LLL + `678,366,855,168` BKZ-30) | `verify_sep_best_bkz30_s32` |
| Bootstrap conservatism | `BA = 4.0`, `p_gate_cap = 0.90` (`<= 0.998538` CP95 LB), `boot_alpha = 0.0`, `0.95`, `CF`, `det_b` | `verify_stage4_boot.py` |
| Root acceptance rule | Root smoothness $\le 210$ bits, $\#\{70 \le b < 180\} \le 20$, $\#\{180 \le b \le 210\} \le 1$, **5 bit-length suffix gates**, **AND deterministic subtree-slot sum $\le S_{\det} = 80$** | `verify_stage4_boot.py:_build_root_lo_scap` |
| Retention floor | `one_minus_h = 0.020000` (`26.7%` cushion below `U33` `0.027274`), 1-interval `[0.020, 1.0]` cover | `verify_stage4_boot.py` |
| Fundamental domain | Unified `D_Vor = V_Vor^lex cap W60^+`, Ultra-Fortress `s_tile = 4`: `phi_vor = 0.240`, `tile_test = 0.15 Ir/cell`, unclipped list/`PT-3D`/post/RAM (`< 2^63 B`) | `verify_stage4_boot.py:verify_d_vor_unified_cert_live` |
| Sieve work envelope | `c_env = 2.00`, `eps_sieve = 0.0020`, model-dependent `1 - 10^-8` Suyama-12 ECM (`max_ecm_miss = 1.581e-6`, `<= 158` factors) | `verify_stage4_boot.py` |
| Interior schedule | `140` bins (`LX = 70.0` to `245.0`, step `2.5`, both sides `f, g`), `max_R = 86`, `Lambda_min = 145.02` (`min_mu6 = 87.97`), Band-1 RAM `9,004,224,041,667,735,880 B < 2^63 B` (`62.9654b`) | `verify_stage4_boot.py:evaluate_stage4_point_live` |
| Selector | Shared-budget 1-pass 16-bucket `O(1)`-RAM (`768 B` abstract layout), `c_bkt = 887/500`, `Q_pad = 22`, uniform `K_Q = 64`, `C_sel = 2.0`, analytic `ING_IR = 64` + `B_ing = floor(40000 E_1)` | `certify_bounds.py:verify_astra_16bkt_rational_cert` |
| `VL-087` closure | Homogeneous `VL-087`, `S_det = 80`, `m_0 = 0.60`, `H_shot = 1.15`, `c_tilde = 0.0300`, raw `eta = 0.00063712478...` -> upward-rounded `eta_hom_ub = 0.000637125`, weighted pooled `p_fail = 0.044099545`, `q_hom = 0.955900455` | `certify_bounds.py:cert_desc_tree_dp` |
| Single-tree & Wald | `a_min = 0.027102 <= q_hom^80`, `K_retry = 600`, `s_K_lb = 0.99999993`, `s_K2_lb = 0.99999986`, upward-rounded `e_runs_ub = 36.897644`, `two_u = 103.057186` (charged `103.0572`) | `verify_stage4_boot.py` + `certify_bounds.py` |

---

## 2. Why Uniform `K_Q = 64` + Pointwise `eta_hom` Eliminates Covariance & Filtration Complexity

In every interior bin $v \in \{1, \dots, 140\}$, the selector uses base sampling rate $\pi_v = \alpha_{\mathrm{hom}} / (m_0 \Lambda(v))$ and uniform work-budget multiplier $K_Q = 64$. Because every bin satisfies $\Lambda(v) \ge \Lambda_{\min} = 145.02$ deterministically,
$$\pi_v^{\mathrm{dyad}} \le \frac{\alpha_{\mathrm{hom}}(1 + 2^{-25})}{m_0 \Lambda_{\min}}$$
holds **pointwise** on every sample path. Therefore the per-visit selector deficit satisfies the deterministic pointwise bound
$$R_{s_{\mathrm{slot}}} = \frac{c_{\mathrm{bkt}} \pi_{v_{s_{\mathrm{slot}}}}^{\mathrm{dyad}} W_{\mathrm{tot}, s_{\mathrm{slot}}}}{K_Q \mathcal{W}_{\mathrm{an}}(v_{s_{\mathrm{slot}}})} \le \alpha_{\mathrm{hom}} \frac{\eta_{\mathrm{hom}}}{C_{\mathrm{sel}}} \cdot \frac{W_{\mathrm{tot}, s_{\mathrm{slot}}}}{\mathcal{W}_{\mathrm{an}}(v_{s_{\mathrm{slot}}})},$$
where raw $\eta_{\mathrm{hom,raw}} = \frac{c_{\mathrm{bkt}} C_{\mathrm{sel}}(1 + 2^{-25})}{K_Q m_0 \Lambda_{\min}} \approx 0.000637124783$ rounds upward to `eta_hom_ub = 0.000637125`. Taking the normalized predictable expectation $E_W[\cdot]$ pulls the constant prefactor outside:
$$E_W[R_{s_{\mathrm{slot}}}] \le \alpha_{\mathrm{hom}} \eta_{\mathrm{hom}} \quad \text{whenever} \quad E_W\!\left[\frac{W_{\mathrm{tot}, s_{\mathrm{slot}}}}{\mathcal{W}_{\mathrm{an}}(v_{s_{\mathrm{slot}}})}\right] \le C_{\mathrm{sel}} = 2.0.$$
- **Zero bin-conditional `H-EA`:** The selector penalty needs only the single pooled combined-workload inequality above (no tower-property conditioning on $v_{s_{\mathrm{slot}}} = v$ or $\mathcal{F}_{s-1}$); the ingestion cap uses the second pooled inequality $E_W[N_{1,s}/E_1(v_s)] \le C_{\mathrm{sel}}$ via Markov.
- **Zero log-penalty DP:** The common discount `q_hom = 0.955900455` is uniform across all 140 bins (while the abort bound `E_W[B] <= p_fail = 0.044099545` is **pooled**, not binwise), so `a_min` is verified in one exact-`Fraction` line: `0.027102 <= q_hom^80 = 0.02710275668...`.
- **Coordinatewise monotone `H5`:** Pointwise substitution $x_{s_{\mathrm{slot}}} = \min(Z_{s_{\mathrm{slot}}}, 1)$ in the 16-bucket safe-prefix bound yields $1 - e^{-T_k x} \ge (1 - 2^{-18})(1 - (1 - Z)_+^2) - R$, so larger yield $G_{s_{\mathrm{slot}}}$ **cannot worsen the deficit at fixed weights** (constant once $Z_{s_{\mathrm{slot}}} \ge 1$).

---

## 3. Unified `D_Vor` Ultra-Fortress `s_tile = 4` Verification (Live vs Stored Separation)

- **Live Docker checks (`verify_stage4_boot.py:verify_d_vor_unified_cert_live`):**
  1. 70-digit positive-regulator certification (`pos3 = [9, 11, 15]`, $R_{K_0} \in (1.100958, 1.100959)$).
  2. Adaptive-precision (`80..640` digits) `W60^+` uniqueness on `6` stress pairs (including $a = 13 \cdot 10^{39} - \alpha$ and $13 \cdot 10^{67} \pm \alpha$) across all `6` $\mu_6$ torsion rotations.
  3. **`120 / 120` live symmetric exact-`divmod` Bareiss 5x5 PD spectral checks** across `12` real 381-bit lattices (`10` quadratic-energy cuts each): constructs the rounded integer forms from 70-digit Decimal embeddings, checks the 70-digit scale guard `max_b^2 * 2^sh < 10^38`, and verifies exact integer symmetry & exact `divmod` zero-remainder Bareiss PD with Weyl margin `weyl_g = 6` (note: does not perform automated root-to-matrix interval-arithmetic propagation inside the Docker script).
- **Stored offline witnesses checked (empirical / offline certificates):** `32` extreme rays of the quadratic-energy cone, `5,490` checked $\mathbb{Z}^3$ classes (`0` violations), `175` orbits (`10/10` exact-tie orbits), `0 / 5,394,304` empirical false negatives in the `s_tile = 4` tiling sample (`2,048` prod lattices + `12` dedicated lattices, `vor10_s4_max < 0.240`, mean `< 0.130`), and `sum(w24_d_vor_cert) = 0.058252` (`512` train / `2,048` prod test / `>= 100` reach test, `Reach/Prod in [0.99, 1.03]`). Separately, `verify_c_half_plus_bijection` verifies the distinct logarithmic box domain $C_{\mathrm{half}}^+$.

---

## 4. Modular `deg-(72, 24)` Adaptive BFS & Diagnostic Audits

1. **Live High-$\Lambda$ Unsaturated `deg-(72, 24)` `f`-Descent Adaptive BFS (`bfs48`) & Separate `g`-Side Cohort (`g12`) (`verify_bfs_highlam.py:verify_deg72_highlam_bfs48_live`):**
   - **Live-vs-Offline Attribution:** `s4_certs.b85["deg72_highlam_bfs48"]` stores raw per-visit counts (`G, N_1..N_4`) together with stored hundredth-resolution offline Buchstab–Dickman denominators (`Lam_ret` and `Lam_raw`) and expected counts (`E_1..E_4`) produced by the offline analyzer; the 2000-rep tree-block bootstrap CIs quoted below are offline summary statistics from that analyzer. Inside Docker, `verify_bfs_highlam.py` verifies **live** from those stored raw tables: all `4` bit-exact `deg-(72, 24)` witnesses (`f d=0, f d=1, g_ctrl, g_d1`), exact `Fraction` pathwise telescoping (`residual == "0"`), `E_W[G/Lam]`, LOTO ranges, live `c_tilde_W`, weighted capped-quadratic `H5`, pooled `H-EA`, and live metered 128-bit `K_Q = 64` 16-bucket selector replay.
   - **Campaign 1 (`f`-descent only, `bfs48` — NEVER pooled with `g`, zero artificial scaling, zero saturation):** `48` independent `deg-(72, 24)` `f`-rooted adaptive FIFO BFS trees (`59` reached visits, `0` empty, depths `{0: 48, 1: 11}`, `B_F = 2^24`, `u = -5`):
     * **Stored retention-adjusted `Lam_ret` (matches production `certify_bounds.py` `(T0f, T0g)` model, mean `ret = 0.7137`):** `0 / 59` truncated (`max(12.5 * pi_v) = 0.3299 << 1` at `K_Q = 64, c_tilde = 0.0300`), live `E_W[G / Lam_ret] = 0.6539 > 0.60` (live LOTO `[0.65024, 0.65719]`; offline 2000-rep tree-block bootstrap 95% CI `[0.6309, 0.6742]`), sub-Poissonian live `c_tilde_W(H=1.15) < 0` (offline `c_tilde = 0.015` bootstrap 95% CI `[-0.0131, -0.0031]`), live monotone capped-quadratic `H5`: `E_W[(1 - Z_s)_+^2] = 0.006596 <= 0.054700 = E_W[1 - alpha_s]` (**`8.293x` margin** at `c_tilde = 0.0300`, live LOTO min `7.991x`; offline `c_tilde = 0.0150` `7.245x` / `100%` bootstrap pass), live exact `Fraction` pathwise telescoping residual `"0"`, live pooled `H-EA`: `E_W[W_tot / W_an] = 0.04051 << 2.0`, `E_W[N_j / E_j_an] = [0.30570, 0.15979, 0.05786, 4e-5]`, and live metered 128-bit 16-bucket selector replay at natural unscaled `K_Q = 64`: `0` truncated, `0` budget/ING violations, `emp_W_pv = 1.0000 >= lb_W_pv = 0.99337`.
     * **Side-by-side stored unclipped Dickman `Lam_raw` disclosure:** `0 / 59` truncated (`max(12.5 * pi_v) = 0.24082`), live `E_W[G / Lam_raw] = 0.46685` (reflecting the omitted `0.713x` cofactor-cap retention and Round-0 ECM recall), live `c_tilde_W(H=1.15) < 0`, live `E_W[(1 - Z_s)_+^2] = 0.076755` vs `E_W[1 - alpha_s] = 0.047527`.
   - **Campaign 2 (separate `g`-side cohort `g12` — NEVER pooled with `f`):** `12` visits (`6 g_ctrl + 6` real reached `g_d1` children spawned by `bfs48`, `B_F = 2^22`, `G in [7, 22]`):
     * Under stored `Lam_ret`: live `E[G / Lam_ret] = 1.00516`, `d1 / ctrl = 1.1727`, `E[(1 - Z)_+^2] = 0.002451 <= 0.170997 = E[1 - alpha]` (disclosing `12/12` truncated at `max(12.5 * pi_v) = 1.74957` and upper-tail `max G = 22`).
     * Under stored unclipped `Lam_raw`: live `0 / 12` truncated (`max(12.5 * pi_v) = 0.88787`), `E[G / Lam_raw] = 0.45236`, `d1 / ctrl = 1.1772`, `E[W_tot / W_an] = 0.08964 << 2.0`, `E[N_j / E_j_an] = [0.08701, 0.23237, 0.23197, 3e-5]`.
   - **4 bit-exact live `deg-(72, 24)` witnesses** covering all 4 arms (`f d=0`, `f d=1`, `g_ctrl`, `g_d1`) verified live via exact norms + Brent Pollard-rho smoothness check.
   - **Honest scope:** Both `bfs48` and `g12` are finite-scale `u = -5` unscaled `deg-(72, 24)` diagnostics; asymptotic production `H5` at $\Lambda \ge 145.02$ remains an explicit Mode-A exploratory-v1 hypothesis.
2. **Contrasting Saturated Low-$\Lambda$ 204-Tree / 485-Visit `deg-(72, 24)` BFS Diagnostic (`verify_deg72_bfs_w_raw_live`):**
   - Reconstructs all `204` genuine unscaled `u = -5` low-$\Lambda$ trees (`485` visits including all `87` empty `G = 0` visits, zero degree reduction, zero artificial scaling) as a contrasting saturated-regime diagnostic: exact `Fraction` telescoping residual `"0"`, `E_W[(1 - Z_s)_+^2] <= E_W[1 - alpha_s]` at `H_shot = 1.15` and `1.00`, `max E_W[N_j/E_j_an] <= 0.75 << 2.0`, `E_W[W_tot/W_an] <= 0.75 << 2.0`, `0` selector violations (`K_Q = 20`), and `6` verified raw `deg-(72, 24)` witnesses.
3. **Legacy 240-Tree Analytic-Denominator Replay & Separate 381-bit `D_Q(80)` Bridge (`verify_v22_analytic_denom_live` & `verify_prod_u_bridge`):**
   - **Legacy 240-tree replay (`q_weight = 0.960829816`, `S_cap = 12`, `u_g = 19`):** `883` visits (`max E_w[N_j/E_j_an] <= 0.033 << 2.0`, `max pointwise <= 0.22 << 2.0`, `4` live formula-identity witnesses).
   - **Separate 381-bit `D_Q(80)` bridge:** Stored 12-lattice / 3,072-vector `D_Q(80)` smooth-part check (`ratio_both <= 0.46`) plus live exact-DP sampling over `4` real 381-bit witnesses (`2` depth-1 parent-child witnesses) in `verify_prod_u_bridge`.
4. **Conservative `c_env = 2.00` Discrete 16D `PT-3D` & Suyama-12 ECM Diagnostics (`audit_algebra.py` & `verify_kernels.py`):**
   - `6,400` real 381-bit lattices (`3,200 Prod + 3,200 k=1 Reach`, `102,400` traversals): `0 / 6,400` exceed `1.50` or billed `c_env = 2.00`; `64`-lattice `pt3d_descbk_calib` tests five discrete radii (`R in {40, 52, 64, 77, 90}`, `max_pt747_over_env < 0.85`).
   - `79,008`-curve Suyama-12 ECM calibration spans 28–70 bits supporting the smoothness model; the `10^-8` per-factor miss target at production bit sizes remains model-dependent (`H-ECM4`).
5. **Offline Metered 128-Bit Selector Unit Tests (`certify_bounds.py:verify_shared_budget_16bkt_selector_live`):**
   - Live exact caps at $E_1 = 2^{60} \dots 2^{100}$ for **both `K_Q = 8` and production `K_Q = 64`** (4-stage and 5-stage), `B_ing` flood-cap enforcement at `K_Q = 64`, and `7` adversarial worst-case streams (including 5-stage production-quota `s7_prod_5stage_KQ64_meff87_non_trunc` at `K_Q = 64, m_eff = 87.0` with $12.5 \pi_v < 1$) with `0` total-work violations.
