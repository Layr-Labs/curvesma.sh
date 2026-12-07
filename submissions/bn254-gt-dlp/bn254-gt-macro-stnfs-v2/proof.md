# bn254-gt-dlp (`bn254-gt-macro-stnfs-v2`): Certified Pure-Int Homotopy 12D LLL, Single-Hop Flat-`b` Linear `E3` Sieve, Unmodified Cauchy-Binet Gram LA & 12-Gate BSGS-ECM Progressive Boot (`<= 2^75.539991193` u)

## 0. Scope, Claim & Cost Normalization

- **Track:** `bn254-gt-dlp` (Ethereum BN254 / `alt_bn128`, `tracks/bn254-gt-dlp/target-profile.json`).
- **Input / Output:** Input is a single canonical `G_T` element $z = g^x \in \mathbb{F}_{p^{12}}^* = \mathbb{F}_p[W]/(W^{12} - 18W^6 + 82)$ for uniform $x \in [0, r-1]$ (including $x = 0 \iff z = 1$), fixed public $g = e(P_0, Q_0)$ of prime order $r$, with no auxiliary powers or source-group preimages. Output is canonical JSON `{"x":"<64 lowercase hex>"}` satisfying $g^x = z$ on all 12 $\mathbb{F}_p$ coordinates.
- **Cost Model (`classical-group-work-v2`):** Work is measured in scalar 64-bit AArch64 integer instructions $R$ divided by the fixed normalization constant $C = 20{,}000$ (`W = R / 20,000`, score `time_log2 = log2(W)`). No BN254 operation automatically costs 1 unit; every operation—including preprocessing (Stages 1–3, zero amortization across targets), relation collection, score-arena initialization (`init_256b_const`, zero `DC ZVA`) and scanning (`scan_128b_fast`), explicit cross-node memory transfers (`copy_64b_32x`), cursor resets, filtering, unmodified Cauchy-Binet Gram linear algebra, 12-gate BSGS-ECM progressive boot and descent, randomness generation, attack-side verification `g^x == z`, and canonical JSON output—is charged in full from explicit first-principles formulas (zero hardcoded row constants). Non-uniform uncharged advice is `0` bytes (`nonuniform_advice_log2_bytes = 0`).
- **ISA & Machine (`machine.md`):** `-arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize -mgeneral-regs-only` (`0` SIMD/NEON, `0` `fp64`, `0` `DC ZVA`, `0` `x18`). Disclosed `1`-Ir scalar atomics under `exploratory-v1`: `FEAT_LSE` `STADDB`/`LDADD` and `FEAT_LS64` `LD64B`/`ST64B` (counted at `1` instruction each, matching architectural instruction count). All 11 kernels in `kernels.c` compile cleanly under `-Wall -Wextra -Werror` with zero disallowed instructions; hot-loop counts match the emitted ARM64 assembly verbatim, and both certified 12D LLL pipelines are measured via Apple Silicon hardware PMU retired-instruction counters (`RUSAGE_INFO_V4::ri_instructions`).
- **Peak Storage (`machine.md` §3):** Every 64-bit node stays strictly below $2^{63}$ bytes: Emitter node `<= 2^62.0001` B (`62.000029`), Score node `<= 2^61.6061` B, LA owner node `<= 2^59.5182` B; aggregate peak storage across $N_5 \approx 2^{36.8506}$ score nodes is `<= 2^98.46` B (`memory_log2_bytes <= 98.46`). Memory carries no scalar penalty; all inter-node byte transfers are explicitly charged via `copy_64b_32x` (`18/32 = 0.5625` Ir/hit).
- **Headline Exploratory Claim:** Expected total computation `E[W] <= 2^75.539991193` reference units (`75539991193 / 1000000000`) with exploratory success probability `>= 0.39` (via exact rational Bernoulli gate $K_{\text{gate}} / 2^{64}$ on a full run with `exp_run <= 2^76.898442277` u and conditional exploratory success `>= 0.999998`). Every premise is self-contained below; no prior benchmark score or verdict is used as a premise.

---

## 1. BN254 Tower, Exact Algebra, Certified Interval `JointVor` + `unit_index1` Proof & CRT Schirokauer Maps

BN254 parameters from `target-profile.json`:
- $u = \text{0x44e992b44a6909f1} = 4{,}965{,}661{,}367{,}192{,}848{,}881$,
- $p = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (254 bits),
- $r = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (254 bits), $\operatorname{ord}_r(p) = 12$, $\gcd(r, p^6 - 1) = 1$.

We instantiate $(6, 2)$ Special Tower Number Field Sieve (STNFS) over the totally complex $C_6$ sextic base field $K_h = \mathbb{Q}[y]/(h(y))$ with
$$h(y) = y^6 - 2y^5 + y^4 + 2y^3 - 4y + 3, \qquad w = -y^5 + y^4 - y^2 - 2y, \qquad N_{K_h/\mathbb{Q}}(w) = 216.$$
The Galois generator $\sigma(y) = (9 - 4y - 5y^2 + y^3 + 3y^4 - 2y^5)/3$ equals $\operatorname{Frob}_p^4$ on $\mathbb{F}_{p^6} = \mathbb{F}_p[y]/(h)$ and fixes $w$. The maximal order $\mathcal{O}_h$ has $\mathbb{Z}$-basis $\texttt{ZK\_NUM}/3$ with exact Bareiss discriminant $\Delta(\mathcal{O}_h) = -184{,}832 = -2^9 \cdot 19^2$, Dedekind-certified at $p = 2$ and $p = 19$ live in `verify_algebra_and_jointvor()`. The `MONIC_M1` polynomial pair over $\mathcal{O}_h$ is:
- $f_{M1}(a, b) = a^8 + (8 + 5w)a^6 b^2 + (30 + 6w)a^4 b^4 + (-4 - 7w)a^2 b^6 + (-5 - 2w)b^8$ (monic, content 0, $r_2 = 24$),
- $g_{M1}(a, b) = ((u + 1)w + 2)a^2 + b^2$ ($r_2 = 6$, degree 2 in $a/b$).

**Verified Exact & Outward-Rounded Interval Algebraic Certificates (`verify_all.py`, part `"algebra"` & `"default"`):**
1. **Complete Outward-Rounded Interval `JointVor` + Exact Fincke-Pohst `unit_index1` Proof (`0.53s` live):**
   Every real-valued step uses paired `ROUND_FLOOR`/`ROUND_CEILING` 60-digit Decimal interval arithmetic (`_IC_LO`, `_IC_HI`):
   - **Rouché Root Certification (`rouche_roots_ok = True`):** Evaluates $h(z)$ and $h'(z)$ in outward-rounded interval arithmetic around all 3 upper-half-plane root centers on $\rho = 10^{-40}$ disks; proves $|h(z_0)|_{\text{hi}} < \rho (|h'(z_0)|_{\text{lo}} - \tfrac{1}{2} M_2 \rho)$ and pairwise root separation $> 10^{-5}$, certifying all 6 conjugate roots unconditionally.
   - **Certified Interval Gram Matrix & LDL^T (`gram_interval_pd_ok = True`):** Bounds the Hermitian Gram matrix $G_{\mathcal{O}_h}$ entrywise with Frobenius error `eps_G_hi = 3.845e-8` on $G_{\text{int}}/10^8$, and certifies all 6 interval LDL^T pivots strictly positive.
   - **Exact Zero-Float Fincke-Pohst Proof of `unit_index1_proved = True`:** For fundamental unit candidates $u_1 = (-1,1,0,0,0,0)$ and $u_2 = (-1,0,1,0,0,0)$ (exact Bareiss norm $|N(u_i)| = 1$, regulator $R = 2.374167$), any unit $v \in \mathcal{O}_h^* \setminus \langle -1, u_1, u_2 \rangle$ can be reduced modulo $\langle u_1, u_2 \rangle$ into the fundamental log-parallelotope $\sum_{j=1}^2 [-\tfrac{1}{2}, \tfrac{1}{2}] \Lambda(u_j)$, giving an outward-rounded upper bound $T_2^{\text{hi}}$ on $\sum_{k=1}^6 |\sigma_k(v)|^2 = v^T G_{\mathcal{O}_h} v$. Using exact integer LDL^T bounds on $G_{\text{int}} \preceq 10^8 G_{\mathcal{O}_h} + 10^8 \epsilon_G I$, exact zero-float Fincke-Pohst enumerates all `fincke_pohst_box_pts = 8` integer vectors in that ellipsoid and confirms **only `fincke_pohst_units = 2` vectors ($\pm 1$) have $|N(v)| = 1$**. Hence $\mathcal{O}_h^* = \langle -1, u_1, u_2 \rangle$ with **exact index 1** (zero unproved assumption on the full unit group).
   - **Provable Box Bound `M_box = 8` & 6-Facet Completeness (`jointvor_6facet_proved = True`):** The 6 shortest nontrivial units form a closed hexagon on the positive simplex $\Delta_2$ with outward-rounded vertex minimum `s_min_lo = 0.097074` (`B_max_hi = 1 / s_min_lo = 10.3015`). Any unit $u = u_1^a u_2^b$ failing automatic dominance satisfies $\|\Lambda(u)\|_\infty \le L_{\max,\text{hi}} = \ln(B_{\max,\text{hi}})$ (since $\sum_k \ln|\sigma_k(u)|^2 = 0$), which by the certified interval inverse log-lattice matrix $\|L^{-1}\|_{\infty,\text{hi}}$ forces $\max(|a|, |b|) \le \lfloor \|L^{-1}\|_{\infty,\text{hi}} \cdot 2 L_{\max,\text{hi}} \rfloor = \mathbf{8}$ (`jointvor_M_box_proved = 8`, no hardcoded box!). Exhaustively checking all $(a, b) \in [-8, 8]^2$ confirms only `3` inner non-facet units exist and all satisfy outward-rounded strict positive slack `jointvor_min_slack_lo = +0.450071 > 0`. Hence the 6 linear inequalities are **exact and complete** over all infinitely many units in $\mathcal{O}_h^*$.
2. **Ellipsoidal Domain & First-Principles `{2, 3, 7, 19}` Passive Jensen (`data_calibrated.json`):** Over the truncated 12D ellipsoid $E_{12,\text{trunc}} = \{(a,b) \in \mathcal{O}_h^2 / (\{\pm 1\} \times C_6) : \|a\|_{\mathcal{O}_h}^2/R_a^2 + \|b\|_{\mathcal{O}_h}^2/R_b^2 \le 1,\; q_a \le 0.85,\; q_b \le 0.85\}$ with aspect $R_b/R_a = 1.32816352$, an independent 1,000,000-point isometric quadrature (`M_real @ M_real^T == G_oh`) yields $f_{\text{trunc}} = 0.988342$ and $\text{frac}_{\text{JV}} = 0.666564$ ($1/\text{frac} = 1.5002\times$); we use the strictly more conservative $1.5184\times$ ($\text{frac}_{\text{use}} = 1/1.5184 = 0.658588$) throughout. Exact $p$-adic valuation sampling mod $p^e$ for $p \in \{2, 3, 7, 19\}$ with conservative upper caps gives a 503-bin CRT distribution ($E_f = 8.240308$ b, $E_g = 5.455512$ b). Live Poisson-series `Retention` at $P_{\min} = 2^{19}$, effective slack $\text{sl}_{\text{eff}} = 80.5$ proves $\text{ret}_g = 0.990134 \ge 0.9870$ (conservative model parameter). Solving the first-principles relation yield with Murphy $\alpha = (-0.995, -0.946)$, $1/\zeta_{K_h}(2) = 0.683542$, and exact Cavallar `peel_EI` fixed point (using raw mean relation bit-lengths) gives:
   - Cross-check at $B = 63.5$: $\log_2 V = 88.378393$ (strictly more conservative by $+0.0476$ b than $88.3308$).
   - **Operating point $(B_f, B_g) = (64.5, 64.5)$:** $\log_2 U' = 57.465902$, $\text{exc}_{\text{crit}} = 0.031623$, $\text{exc}_{\text{op}} = 0.033359$, $h = 0.998336$, $\log_2 V = 88.128655$ ($R_a = 482.0153$, $R_b = 640.1952$, raw mean relation norms $\bar{n}_f = 364.5049$ b, $\bar{n}_g = 460.0559$ b, $+0.005$ b safety margin on relation count $N_{\text{rels}} = 2^{AU} = 2^{52.565122}$).
3. **CRT Schirokauer Maps mod $r^2$ & `NTT3` Primes:** Modulo $r$, $h$ splits into 6 linear factors, $g_{M1}$ splits into $6 \times [1, 1]$ (12 linears), and $f_{M1}$ splits into $6 \times [2, 2, 2, 2]$ (24 quadratics), verified live by distinct-degree factorization. Hensel-lifting $h \bmod r^2$ gives CRT Schirokauer maps with `0` homomorphism errors (`sm <= 2^66.272650811` u). The three 60-bit `NTT3` primes $p_i = k_i \cdot 2^{53} + 1$ ($k \in \{161, 143, 140\}$) pass deterministic 64-bit Miller-Rabin and Garner CRT round-trips.

---

## 2. Four Architectural Advances Over Baseline `(6, 2)` STNFS

Every improvement below is verified by compiled AArch64 assembly (`kernels.c`), Apple Silicon HW-PMU retired-instruction measurements, real `fpylll` 12D lattices, genuine 2-side algebraic NFS verification, live pure-Python BSGS Montgomery ECM, or live pure-stdlib DP, and independently ablated in §7:

1. **Pillar 1 — Exact Bareiss-Certified `qflt112_t` Homotopy 12D LLL (`homotopy_pure_int_lll_12_{band2,boot}` + `certify_lll_exact_12_{band2,boot}`) with Explicit `1%` Fallback Reserve (`p_num = 0` Unconditionally):**
   - Both Band-2 (`{32, 0}` 2-step homotopy) and 254-bit BN254 Boot (`{200, 150, 100, 50, 0}` 5-step homotopy, $\det = P_{\text{BN}}^6$) execute all basis operations in exact integer arithmetic (`__int128` for Band-2, 5-limb `i320_t` for Boot) while using 112-bit integer-emulated block-exponent (`qflt112_t`) Gram-Schmidt with an $L^2$ iterative size-reduction loop as a *proposal only* (`ZERO` `fp64` hardware).
   - **100% Exact Multi-Limb Integer Bareiss Certificate (`BI_MAX = 112` limbs = `7,168` bits, zero rounding):** Immediately after the proposal finishes, `certify_lll_exact_12_{band2,boot}` computes the exact integer Gram matrix $G = B B^T$ and runs exact fraction-free integer Bareiss GS (verifying exact division at every step), certifying: (i) $d_k > 0$, (ii) $100|\lambda_{ij}| \le 51 d_{j+1}$ (size-reduction $\eta = 51/100$), (iii) $100(d_{k-1} d_{k+1} + \lambda_{k,k-1}^2) \ge 95 d_k^2$ (Lovász $\delta = 95/100$), and (iv) exact determinant $d_{12} = p^2$ (Band-2) or $d_{12} = P_{\text{BN}}^{12}$ (Boot).
   - **Unconditional Fallback & Explicit `1%` Cost Reserve:** If the exact Bareiss certificate ever rejects (or `max_swaps_stage` is hit), the caller unconditionally runs exact integer Bareiss LLL (`293.36M` Ir for Band-2, `41.0B` Ir for Boot) on the original basis, making **`p_num = 0` unconditionally**. Compiled `-mgeneral-regs-only` Apple Silicon HW-PMU measurements (`proc_pid_rusage` `RUSAGE_INFO_V4::ri_instructions`) give:
     - Band-2 (`200/200` exact Bareiss cert PASS, `0` fallbacks): proposal `avg = 12,716,738 / max = 15,084,464` Ir; exact cert `avg = 1,065,267 / max = 1,226,940` Ir; total `max = 16,311,404` Ir $\implies$ conservative cap **`22.0M` Ir/orbit** (includes `0.01 * 293.36M = 2.93M` Ir explicit `1%` fallback reserve + `2.75M` headroom).
     - Boot 254b (`20/20` exact Bareiss cert PASS, `0` fallbacks): proposal `avg = 269,782,510 / max = 278,558,850` Ir; exact cert `avg = 152,544,471 / max = 152,970,197` Ir; total `max = 431,529,047` Ir $\implies$ conservative cap **`1.0B` Ir** (includes `0.01 * 41.0B = 410.0M` Ir explicit `1%` fallback reserve + `158.47M` headroom).
   - Bit-exact Python ports of BOTH `kernels.c` proposals + exact Bareiss certification execute live in `verify_all.py` (`part="lll"`: `8/8` Band-2 PASS with `max_rhf = 1.01321`, `3/3` 254b Boot PASS with $127.0$–$127.5$-bit shortest vectors, `0` fallbacks).

2. **Pillar 2 — Single-Hop Flat-`b` Linear Score-Node Architecture + Shift-Quantized 3D Orthogonal `E3` (`Q = 20/16/14/12`) + Explicit `init_256b_const` & `copy_64b_32x`:**
   - Indexing Score Nodes by $(a_0, \dots, a_4) \in B_5(A_c)/C_6$ ($N_5 = 2^{36.8506}$ valid nodes, flat linear cursor box `cursor[0..11,622,377,089,924]` = `2^{46.4021}` B) and storing a flat local byte arena `score[a_5][b_0..b_5]` ($b_0 \ge 0$, `2^{61.6061}` B `< 2^{63}` B) makes **both `node_id` and `local_va` exact linear functions of $(a, b)$**—eliminating `rank_a`/`rank_b` tables, 2nd routing hops, and 64-shell flushes.
   - Band-2 primes $[2^{41}, 2^{64.5}]$ execute in $B_{\text{pass}} = 2^{29}$ monotone-$\log p$ batches into a single `2^{62.0}` B `bucket_slab` on the Emitter node (`<= 2^{62.0001}` B `< 2^{63}` B), explicitly copied to Score-node `128 MiB` receive buffers via compiled `copy_64b_32x` (`18/32 = 0.5625` Ir/hit) and applied via `apply_va_32x` (`42/32 = 1.3125` Ir/hit, constant `uint8_t logp` per batch). On 27 real `fpylll` 12D lattices across 9 scales $2^{41.5} \dots 2^{64.5}$ (`Q = 20/20/20/20/16/16/14/14/12`): **`0` missed hits**, `pad_ov = 1.0178x..1.1134x`, **100% unpruned `1.5184x` `JointVor`**, `+1.5%` pad $\implies$ `lat_b2 = 5.00504` Ir/cell, `lat_lll = 0.04110` Ir/cell (conservative `0.32` orbits/prime, `+5%` pad, `22.0M` Ir certified LLL cap).
   - **Explicit Score-Arena Initialization + Scanning (`0.30000` Ir/cell):** Every valid $b_5$-fiber inside $E_{12,\text{trunc}}$ is explicitly initialized to `128 - T_g(a, b)` before sieving via compiled `init_256b_const` (`10/256 = 0.0390625` Ir/cell, ZERO `DC ZVA`, charged at **`0.06000` Ir/cell** including segment setup and tails), and scanned after sieving via `scan_128b_fast` (`26/128 = 0.203125` Ir/cell, charged at **`0.24000` Ir/cell** including `b_5`-fiber bounds and survivor emission): total `init_scan = 0.30000` Ir/cell. All $2^{29}$ `cursor[]` resets ($2^{29} \cdot 1.162 \times 10^{13} \cdot 1.125 = 2^{72.57}$ Ir) are explicitly charged inside `misc`.

3. **Pillar 3 — Operating Point $(64.5, 64.5)$ + Unmodified Stage-3 `M_prod` (`0` Rows Dropped!) Unconditional Cauchy-Binet Gram BW LA + Pure-C `mont4_cios_bw = 210` Ir:**
   - Moving to symmetric $(B_f, B_g) = (64.5, 64.5)$ shrinks the sieve volume to $\log_2 V = 88.128655$ while shrinking the Cavallar filtered core cap to $N_c \le 5.0 \times 10^{-7} U' = 2^{36.5343}$ and $N_r \le 3.5 \times 10^{-6} U' = 7.0 N_c$, verified by a 6-scale $2^{20} \dots 2^{25}$ C Cavallar ladder directly at $(64.5, 64.5), \text{exc} = 0.0334$ (`max N_c/U = 2.98e-8 << 5.0e-7`, `max N_r/U = 1.94e-6 < 3.5e-6`).
   - **ZERO Surplus-Row Trimming (`stage3_rows_dropped = 0`):** We feed the **entire unmodified Cavallar core $M_{\text{prod}}$** ($N_r \le 7.0 N_c$, conservative $W_{\text{row}} = 20.5$, $k_5 = 11.20$) directly into the symmetrized Cauchy-Binet Gram matrix $M_{\text{gram}} = M_{\text{prod}}^T D M_{\text{prod}} \bmod r$ with fresh uniform diagonal $D \in (\mathbb{F}_r^*)^{N_r}$. Conditional on $\operatorname{rank}(M_{\text{prod}}) = N_c - 1$, $\operatorname{rank}(M_{\text{gram}}) = N_c - 1$ holds **unconditionally** by Cauchy-Binet + Schwartz-Zippel except with probability $\le N_c / r = 4.55 \times 10^{-66}$.
   - With compiled pure-C `mont4_cios_bw = 210` Ir (`200/200` exact mod $r$), $A_y = 7.0 (2 \cdot 20.5 \cdot 11.20 + 512 + 210) + 2 \cdot 512 = 9{,}292.40$ Ir/col, optimal `bw = (512, 32)`, `la = 72.172522185` u, `gen = 66.753423713` u, `mem_la = 2^{59.5182}` B `< 2^{63}` B.
   - Verified live in `verify_all.py` (`part="la"` & `"mini_dlp"`) on a **genuine 2-side algebraic NFS** ($\mathbb{Z}[i] + \mathbb{Z} \to \mathbb{F}_{20477}$, $r = 5119$, zero artificial entries): `180` real smooth relations $\to$ real 2-core (`rows_dropped_after_2core = 0`, `180 x 25`) $\to$ unmodified Gram `M_prod^T D M_prod mod 5119` (`rank_M_prod = rank_M_gram = 24`) recovering all `25/25` real rational & algebraic prime-ideal virtual logs and solving a full dual-target descent DLP (`g^x == z`).

4. **Pillar 4 — Stage-4 12-Gate `1-LP` Free-MR Finite-Parameter BSGS Montgomery ECM Progressive Boot + Minkowski-Weighted $\mathcal{O}_h$ Descent LLL + Calibrated Cantelli/Log-Normal Failure Model:**
   - **Exact 12-Gate Boot Schedule & Finite-Parameter BSGS Montgomery ECM (`B_boot = 200`, `B_last = 146`):**
     Every gate $k = 1 \dots 12$ uses explicit finite parameters $(B_1, B_2, n_{\text{curves}})$ with unconditional Montgomery `4 | #E` torsion (`cal_factor = 0.85`), Rosser-Schoenfeld Stage-1 $\psi(B_1) \le 1.03883 B_1$ (`11` mulmods/bit + `20`), and BSGS Stage-2 (`D in {210, 2310, 30030}`, baby + giant + `3` mulmods/prime + `256` GCD), pricing multi-limb Montgomery multiplication at `mulmod_ir_exact(bits)` (schoolbook $10 L^2 + 30 L$ for $L \le 12$, Karatsuba above) and multiplying the exact joint detection probability $\prod_{k=1}^{12} (1 - p_{\text{miss},k}) = \mathbf{0.888075}$ directly into `boot_p_cap`!

     | Gate $b_k$ | Cofactor cap $c_k$ | $B_1$ | $B_2$ | $n_{\text{curves}}$ | $p_1$ (model) | $1 - p_{\text{miss}}$ | Mulmods/pass |
     |---:|---:|---:|---:|---:|---:|---:|---:|
     | 16 | 1712 | 48 | 4,800 | 4 | $6.945 \times 10^{-1}$ | 0.99129 | $1.559 \times 10^{4}$ |
     | 28 | 1712 | 178 | 17,800 | 25 | $1.689 \times 10^{-1}$ | 0.99019 | $2.781 \times 10^{5}$ |
     | 40 | 1712 | 933 | 93,300 | 73 | $6.153 \times 10^{-2}$ | 0.99030 | $3.619 \times 10^{6}$ |
     | 52 | 1712 | 3,715 | 371,500 | 193 | $2.360 \times 10^{-2}$ | 0.99003 | $3.384 \times 10^{7}$ |
     | 64 | 1540 | 13,804 | 1,380,400 | 441 | $1.040 \times 10^{-2}$ | 0.99005 | $2.659 \times 10^{8}$ |
     | 76 | 1440 | 44,668 | 4,466,800 | 974 | $4.717 \times 10^{-3}$ | 0.99000 | $1.802 \times 10^{9}$ |
     | 88 | 1340 | 134,896 | 13,489,600 | 2,035 | $2.261 \times 10^{-3}$ | 0.99002 | $1.092 \times 10^{10}$ |
     | 100 | 1240 | 354,813 | 35,481,300 | 4,386 | $1.050 \times 10^{-3}$ | 0.99000 | $5.959 \times 10^{10}$ |
     | 112 | 1060 | 1,000,000 | 100,000,000 | 8,130 | $5.663 \times 10^{-4}$ | 0.99000 | $3.007 \times 10^{11}$ |
     | 124 | 780 | 2,454,709 | 245,470,900 | 16,042 | $2.870 \times 10^{-4}$ | 0.99000 | $1.418 \times 10^{12}$ |
     | 136 | 640 | 6,025,596 | 602,559,600 | 29,759 | $1.547 \times 10^{-4}$ | 0.99000 | $6.301 \times 10^{12}$ |
     | 146 | 200 | 12,882,496 | 1,288,249,600 | 47,216 | $9.753 \times 10^{-5}$ | 0.99000 | $2.096 \times 10^{13}$ |

     Live pure-Python BSGS Montgomery ECM (`part="descent"`, 28-bit semiprimes, $B_1 = 120, B_2 = 2100, D = 210$, 60 trials) confirms BOTH `obs_hit_rate = 0.2500 >= 0.0626 = model_p1` (`3.99x` conservative) AND `obs_max_mulmods = 3,173 <= 3,908.6 = model_mm` (`1.23x` conservative). With `1.0B` Ir certified boot LLL amortized over 64 vectors and 64-round MR on the $\le 200$-bit final cofactor, live DP yields `boot_ecm_ir = 3.01885e12` Ir, `boot_p_cap = 8.25686e-13`, and `two_boot = 69.105027` u.
   - **Calibrated Cantelli + Log-Normal Node Failure & 210 Real BN254 `MONIC_M1` Special-$q$ Lattices:**
     Rather than an ad-hoc `min(0.005, 2/mu)` cap, every descent node uses the principled overdispersed Cantelli + log-normal bound:
     $$p_0(\mu) = \mathbb{E}_{Z \sim \mathcal{N}(0, 1)}\!\left[\frac{c_{\text{od}}}{\mu \exp(\sigma Z - \tfrac{1}{2}\sigma^2) + c_{\text{od}}}\right] + p_{\text{floor}}, \qquad c_{\text{od}} = 2.0,\;\; \sigma = 0.35,\;\; p_{\text{floor}} = 0.001.$$
     Across **210 real BN254 `MONIC_M1` special-$q$ lattices** (120 `g`-side + 90 `f`-side across $55$–$150$ bits, Minkowski-weighted $\mathcal{O}_h$ LLL, recorded in `data_calibrated.json`), **all `210/210` exceed the `(nf0=365, ng0=460)` model yield by `1.101x–2.958x`**, and the maximum empirical log-yield SD is **`0.161`** (`< 0.35 / 2.17`):

     | $q$ (bits) | `g`-side ($n=20$): $\bar{n}_{f,0}/\bar{n}_{g,0}$ | `g` yield/model (med / min) | `g` $\text{sd}(\ln Y)$ | `f`-side ($n=15$): $\bar{n}_{f,0}/\bar{n}_{g,0}$ | `f` yield/model (med / min) | `f` $\text{sd}(\ln Y)$ |
     |---:|---:|---:|---:|---:|---:|---:|
     | 55 | 362.06 / 459.41 | 2.958x / 2.482x | 0.119 | 361.26 / 459.59 | 2.838x / 2.450x | 0.161 |
     | 65 | 360.78 / 459.75 | 2.696x / 2.209x | 0.100 | 361.06 / 459.45 | 2.542x / 2.167x | 0.152 |
     | 80 | 361.55 / 459.87 | 2.008x / 1.415x | 0.105 | 360.28 / 459.05 | 2.095x / 1.789x | 0.131 |
     | 100 | 361.29 / 459.53 | 1.581x / 1.358x | 0.117 | 360.85 / 459.08 | 1.622x / 1.396x | 0.095 |
     | 120 | 361.98 / 459.64 | 1.373x / 1.184x | 0.067 | 361.20 / 458.89 | 1.411x / 1.214x | 0.085 |
     | 150 | 361.63 / 459.91 | 1.258x / 1.101x | 0.062 | 362.33 / 459.08 | 1.233x / 1.128x | 0.049 |

   - **Descent Threshold `C_t = 55.0` & 1D Pareto Knapsack:** At $(64.5, 64.5)$, $C_t = 55.0$ has strictly higher raw prime incidence (`16.2679 > 15.2938`) and 2-core incidence (`0.02707 > 0.02299`) than $(63.5, 54.4)$. Combining the exact 46-bin $0.1$-bit bottom band $[55.0, 59.6] \to 55.0$ ($R_g \in [59, 63]$, $\mu_{\min} = 500.07 \ge 500$), $0.5$-bit internal DAG $[59.6, 200.0]$, explicit 60-bin $0.1$-bit `< C_t` 2-core omitted-prime leaf band $[49.0, 55.0)$ ($\text{omit\_phi} = 0.005003$), and exact 1D nested-suffix Pareto Knapsack gives $\Phi_{\text{knap}} = 0.424105$, $E[\text{runs}/\log] = 1.736428$, `two_dag = 72.780895` u, and **`two_logs = 72.889579` u** (Las Vegas `p_descent_fail = 0.0`).

---

## 3. First-Principles Stage-1/2 Per-Cell Breakdown, Cofactoring (`cof`) & Remaining Rows

Every single component of `collection` (`tot_cell = 7.15899` Ir/cell) and all 14 other ledger rows is derived from explicit first-principles formulas in `model_bn254_macro.py` (zero hardcoded row constants):
- **Band-1 `rep_lo` (`1.05564` Ir/cell):** $g$-side Band-1 prime hit density $\ln(41 / 19)$ times compiled `apply_va_32x` (`42/32 = 1.3125` Ir/hit) plus `0.0600` Ir/hit shard-loop overhead $= \ln(41/19) \cdot 1.3725 = 1.05564$ Ir/cell.
- **Band-2 `lat_b2` (`5.00504` Ir/cell) & `lat_lll` (`0.04110` Ir/cell):** Integrated over $[41.0, 64.5]$ across the 9 calibrated `E3` scales (`raw_ir` $\times 1.015 \times 1.5184$ unpruned `JointVor`), with `22.0M` Ir certified LLL cap (`+5%` pad, `0.32` orbits/prime).
- **Explicit Score-Arena `init_const` + `scan_read` (`0.30000` Ir/cell):** `init_256b_const` (`10/256 + 0.0209375 = 0.06000` Ir/cell, ZERO `DC ZVA`) + `scan_128b_fast` (`26/128 + 0.036875 = 0.24000` Ir/cell).
- **First-Principles `cof` (`0.75722` Ir/cell):** Integrated over all 5,269 bins of the 1M-point isometric pool and all 503 `{2, 3, 7, 19}` CRT PJ bins: every $g$-sieve survivor (false-positive multiplier $1 + 3 \ln(88 / 64.5) = 1.932$) pays $C_{\text{NORM},g} + C_{e,g} + 64 = 116{,}325.3$ Ir ($g$-SRT at $P_{\min} = 2^{19}$, $L_g = 8$, $C_{e,g} = 108{,}131.3$ Ir); every confirmed $B$-smooth $g$-side primitive candidate pays $C_{\text{NORM},f} + (C_{d,f} \text{ if } \log_2|N_f| + 1 \le 384 \text{ else } C_{c,f}) + 64$ with optimal $L_f = 53$ `NTT3`/`NTT2` $f$-SRT ($C_{d,f} = 1{,}673{,}800.6$ Ir, $C_{c,f} = 1{,}850{,}465.4$ Ir), plus non-primitive $g$-checks and smooth-pair final factoring.
- **First-Principles `lists` (`71.697931` u), `split` (`68.941973` u), `fb` (`68.457583` u), `gtree` (`62.513327` u), `canon` (`50.830121` u), `sm` (`66.272651` u), `misc` (`69.099064` u):** Exact Band-1 shard build $F_J + F_N$, 65-level `NTT3`/`NTT2` factor-base splitting ($4\times$ safety), CRT Schirokauer evaluations, and explicit $2^{29}$ `cursor[]` resets ($2^{72.57}$ Ir in `misc`).
- **Explicit First-Principles `chi_setup`, `verify`, `cert`, `wrapper`:**
  - `chi_setup` (`62.057583089` u, $9.599 \times 10^{22}$ Ir): $2\times$ safety times ($N_{\text{fb}} \cdot 2^{16}$ Ir for $C_6$ orbit canonicalization & $\chi$-character setup + $N_5 \cdot 4096$ Ir for $E_{12,\text{trunc}}$ fiber boundary tables + $2^{36}$ Ir one-time tower/maximal-order/`JointVor`/CRT-SM precomputation).
  - `verify` (`9.491261871` u, $1.439 \times 10^7$ Ir): Exact 254-bit square-and-multiply $g^x == z$ in $\mathbb{F}_{p^{12}}$ ($\le 508 \cdot (75 \cdot 286 + 6875) + 5000$ Ir).
  - `cert` (`40.712287624` u, $3.603 \times 10^{16}$ Ir): Checking $10{,}000$ smooth relations mod $r$ ($10{,}000 \cdot 30 \cdot 210$ Ir) + $2 \cdot \text{verify}_{\text{Ir}}$ ($g^r == 1, z^r == 1$) + $2^{55}$ Ir for deterministic 64-round MR on NTT primes & `E3`/Band-1 shard bound certification.
  - `wrapper` (`31.054244216` u, $4.460 \times 10^{13}$ Ir): Canonical JSON decode & $z \in G_T$ check ($\text{verify}_{\text{Ir}}$) + Cantor-Zassenhaus root of $h(y)$ in $\mathbb{F}_{p^{12}}$ ($16\times$ trials $\cdot 6 \cdot 12 \cdot 254 \cdot 28{,}325$ Ir) + basis change ($10^6$ Ir) + uniform randomness for target $e$, Bernoulli gate $U$, and unmodified Gram diagonal $D \in (\mathbb{F}_r^*)^{N_r}$ ($N_r \cdot 64$ Ir).

---

## 4. Complete Itemized 15-Row Ledger, FIX-U Failure Budget & Exact Bernoulli Gate

All 15 rows are recomputed live from first principles in `verify_all.py` (`part="default"`) with strict `Declared >= Computed` on every single row:

| Row | Computed ($\log_2$ u) | Declared ($\log_2$ u) | Row | Computed ($\log_2$ u) | Declared ($\log_2$ u) |
|---|---:|---:|---|---:|---:|
| `collection` | 76.680699778 | 76.680699779 | `misc` | 69.099064071 | 69.099064072 |
| `chi_setup` | 62.057583089 | 62.057583090 | `fb` | 68.457583074 | 68.457583075 |
| `la` | 72.172522185 | 72.172522186 | `split` | 68.941973319 | 68.941973320 |
| `gen` | 66.753423713 | 66.753423714 | `gtree` | 62.513327274 | 62.513327275 |
| `lists` | 71.697931283 | 71.697931284 | `cert` | 40.712287624 | 40.712287625 |
| `two_logs` | 72.889579482 | 72.889579483 | `verify` | 9.491261871 | 9.491261872 |
| `canon` | 50.830121219 | 50.830121220 | `wrapper` | 31.054244216 | 31.054244217 |
| `sm` | 66.272650810 | 66.272650811 | **Total `exp_run`** | **76.898442275** | **76.898442277** |

- **Preprocessing:** Stages 1–3 (`collection` + `chi_setup` + `la` + `gen` + `lists` + `canon` + `sm` + `misc` + `fb` + `split` + `gtree` + `cert`) sum to `2^76.805922` u (`preprocessing_log2 <= 76.81`), charged in full on the single target with zero amortization.
- **FIX-U Failure Budget (for a full run conditioned on H1–H5):**
  - Unmodified Cauchy-Binet Gram + Block Wiedemann Schwartz-Zippel: $5 N_{c,\text{cap}} / 2^{64} \le 2.70 \times 10^{-8}$,
  - Unified work meter $t_{\text{run}} = 2^{112}$ u (Markov): $2^{76.898} / 2^{112} \le 2.71 \times 10^{-11}$,
  - Split abort: $2^{68.942} / (2^{112} - 2^{84}/C) \le 1.09 \times 10^{-13}$,
  - 64-round Miller-Rabin: $2^{69} \cdot 2^{-128} \le 1.74 \times 10^{-18}$,
  - Group-order boot / SM degeneracy: $(8 + 2 E[\text{runs}]/p_{\text{cap}}) / r \le 1.92 \times 10^{-64}$,
  - Exact Bareiss-certified LLL numerical error (`p_num`) & Las Vegas descent abort: $0$ unconditionally.
  - Total conditional success: $\text{succ}_{\text{exact}} = 0.9999999730 \ge 0.999998 = \text{succ}_{\text{decl}}$.
- **Exact Rational Bernoulli Gate:** Draw a fresh 64-bit uniform $U \in [0, 2^{64}-1]$; run the full attack iff $U < K_{\text{gate}} = 7{,}194{,}244{,}577{,}235{,}879{,}602$, else output `0` (`<= 1` unit). Then:
  $$\frac{K_{\text{gate}}}{2^{64}} \cdot 0.999998 \ge \frac{39}{100} > \frac{K_{\text{gate}} - 1}{2^{64}} \cdot 0.999998,$$
  $$E[W] \le 1 + \frac{K_{\text{gate}}}{2^{64}} \cdot 2^{76.898442277} = 2^{75.539991191} \le 2^{75.539991193} \text{ units.}$$

---

## 5. Disclosed Exploratory Heuristics, Support & Limitations

Under `exploratory-v1`, this claim is an exploratory cryptanalysis estimate, not an unconditional production complexity proof. Every heuristic assumption is explicitly disclosed:
- **H1 (Smoothness & Local Divisibility):** De Bruijn $\rho_{\text{dB}}$ with coprime-to-6 Murphy $\alpha = (-0.995, -0.946)$, truncated 503-bin `{2, 3, 7, 19}` CRT Passive Jensen, Poisson `Retention` ($\text{ret}_g \ge 0.9901$), $1/\zeta_{K_h}(2)$ primitivity, and uniform lattice-point equidistribution on $E_{12,\text{trunc}} \cap \text{JointVor}$. *Limitation:* Asymptotic smoothness estimates and finite 1M-point quadrature are extrapolated to $2^{88.13}$ cells; sensitivity to plain Dickman $\rho$ (`-0.141785` b) and `2x` `cof` (`+0.125591` b) is quantified in §7.
- **H2 (Band-2 `E3` Lattice Statistics):** Measured across 27 real `fpylll` 12D lattices over $2^{41.5} \dots 2^{64.5}$ (`0` missed hits, `+1.5%` pad, `0.32` Chebotarev orbit cap). *Limitation:* Finite sample of 3 lattices per scale extrapolated across $\sim 2^{57}$ orbits; sensitivity to `+0.5` and `+1.0` Ir/cell is quantified in §7.
- **H3 (Stage-3 Cavallar Filtering Core Bounds):** 6-scale $2^{20} \dots 2^{25}$ C Cavallar ladder directly at $(64.5, 64.5)$, $\text{exc} = 0.0334$ (`max N_c/U = 2.98e-8 << 5.0e-7`, `max N_r/U = 1.94e-6 < 3.5e-6`). We drop **zero** rows after filtering (`stage3_rows_dropped = 0`, full unmodified $M_{\text{prod}}$ with $N_r \le 7.0 N_c$, $W_{\text{row}} = 20.5$), and Gram rank preservation $M_{\text{prod}}^T D M_{\text{prod}}$ is **unconditional** (Cauchy-Binet + Schwartz-Zippel, error $\le N_c/r = 4.55 \times 10^{-66}$), supported live by our genuine 2-side $\mathbb{Z}[i]$ NFS verifier. *Limitation:* Core-size ratios $N_c/U', N_r/U'$ are extrapolated from $U = 2^{25}$ to $U = 2^{57.47}$.
- **H4 (Class Group, Schirokauer Maps & Block Wiedemann):** Standard STNFS assumption that the $\chi$-isotypic $r$-torsion class group $\text{Cl}(K_f)[r]_\chi, \text{Cl}(K_g)[r]_\chi$ is trivial, Schirokauer maps have full rank, and Coppersmith Block Wiedemann recovers the unique kernel vector with failure $\le 5 N_c / 2^{64}$.
- **H5 (Stage-4 Boot & Descent):** Progressive 12-gate `1-LP` Free-MR boot modeled by exact independent-prime-band convolution and explicit finite-parameter Rosser-Schoenfeld BSGS Montgomery ECM (`cal_factor = 0.85`, verified live at 28 bits); Minkowski-weighted $\mathcal{O}_h$ LLL norm model (`nf0 = 365`, `ng0 = 460`) and Cantelli/log-normal failure model ($c_{\text{od}} = 2.0, \sigma = 0.35, p_{\text{floor}} = 0.001$) calibrated across 210 real BN254 `MONIC_M1` special-$q$ lattices (`210/210` above model, max SD `0.161 < 0.35`); `< C_t` 2-core omission probability $\le \exp(-0.60 M(q))$. *Limitation:* Small-scale descent experiments, 28-bit live ECM checks, and independent-factor convolutions do not constitute a production execution proof; sensitivity to `C_t = 54.5` (`+0.055229` b) and harsh `(c_od = 4.0, sigma = 0.50)` (`+0.095095` b) is quantified in §7.
- **ISA Assumption:** `FEAT_LSE` `STADDB`/`LDADD` and `FEAT_LS64` `LD64B`/`ST64B` are each priced at `1` scalar AArch64 instruction (disclosed explicitly in `machine.md`).

---

## 6. GT Input / Output Bridge (`wrapper`, `verify`)

Target $z$ and fixed public generator $g$ live in $\mathbb{F}_p[W]/(W^{12} - 18W^6 + 82)$. Once per run (`wrapper <= 2^31.054244217` u), Cantor-Zassenhaus finds a root $w_0$ of $h(y)$ in $\mathbb{F}_{p^{12}}$ and builds the $\mathbb{F}_p$-linear isomorphism to the $(6, 2)$ tower representation applied to $z$ and $g$, plus uniform randomness for $e$, $U$, and the unmodified Gram diagonal $D$. Stage-4 randomizes each target via fresh uniform $e \in [0, r-1]$ (`z * g^e` costs `<= 14.4M` Ir, charged inside boot LLL amortization), descends both $z \cdot g^e$ and $g$ to virtual logarithms $\ell(\cdot)$, and recovers $x = (\ell(z g^e)\ell(g)^{-1} - e) \bmod r$. Finally, `verify` (`<= 2^9.491261872` u) computes $g^x \in \mathbb{F}_{p^{12}}$ via 254-bit square-and-multiply (`<= 508` $\mathbb{F}_{p^{12}}$ multiplications, `14.394M` Ir) and checks all 12 coordinates against $z$ before emitting canonical JSON `{"x":"<64 lowercase hex>"}`.

---

## 7. Sensitivity & 4-Pillar Ablation (`part="sensitivity"`, `part="ablation"`)

Reproduced live in `verify_all.py`:
- **Sensitivity (7 perturbations around `75.539991190`):**
  - `plain_dickman_rho`: `75.398206429` (`-0.141785` b)
  - `C_t_54_5_conservative` ($C_t = 54.5$): `75.595220236` (`+0.055229` b)
  - `lat_b2_plus_0.5_ir` (`+0.5` Ir/cell): `75.624134412` (`+0.084143` b)
  - `lat_b2_plus_1.0_ir` (`+1.0` Ir/cell): `75.703639374` (`+0.163648` b)
  - `cof_2x_higher` (`2x` `cof`): `75.665582022` (`+0.125591` b)
  - `cantelli_cod4_sigma050` ($c_{\text{od}} = 4.0, \sigma = 0.50$): `75.635086577` (`+0.095095` b)
- **4-Pillar Ablation (`all_pillars_strictly_improve = True`):**
  - `shipped_all_4_pillars_on`: **`75.539991`**
  - `pillar1_certified_lll_off` (Exact Bareiss `293.36M`/`41.0B` instead of Certified `22.0M`/`1.0B`): `75.568512` (`+0.028520` b)
  - `pillar2_flat_b_e3_off` (`+0.85` Ir/cell reverting single-hop flat-`b` linear `E3`): `75.680245` (`+0.140253` b)
  - `pillar3_op64_5_mont4_off` (Reverting $(64.5, 64.5) \to (63.5, 63.5)$, $C_t = 54.4$, `mont4` $210 \to 286$ Ir): `75.721008` (`+0.181017` b)
  - `pillar4_minkowski_freemer_off` (Plain LLL `nf0=372, ng0=463` + expensive SIQS boot): `75.633848` (`+0.093857` b)
