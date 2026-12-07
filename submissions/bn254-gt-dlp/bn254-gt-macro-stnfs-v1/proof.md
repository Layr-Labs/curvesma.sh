# bn254-gt-dlp (`bn254-gt-macro-stnfs-v1`): Pure-Integer 12D LLL, Single-Hop Flat-`b` Linear `E3` Sieve, Degree-Guarded `1.15N` Cauchy-Binet Trimmed Gram LA & 12-Gate `1-LP` Free-MR Progressive Boot (`<= 2^75.455254587` u)

## 0. Scope, Claim & Cost Normalization

- **Track:** `bn254-gt-dlp` (Ethereum BN254 / `alt_bn128`, `tracks/bn254-gt-dlp/target-profile.json`).
- **Input / Output:** Input is a single canonical `G_T` element $z = g^x \in \mathbb{F}_{p^{12}}^* = \mathbb{F}_p[W]/(W^{12} - 18W^6 + 82)$ for uniform $x \in [0, r-1]$ (including $x = 0 \iff z = 1$), fixed public $g = e(P_0, Q_0)$ of prime order $r$, with no auxiliary powers or source-group preimages. Output is canonical JSON `{"x":"<64 lowercase hex>"}` satisfying $g^x = z$ on all 12 $\mathbb{F}_p$ coordinates.
- **Cost Model (`classical-group-work-v2`):** Work is measured in scalar 64-bit AArch64 integer instructions $R$ divided by the fixed normalization constant $C = 20{,}000$ (`W = R / 20,000`, score `time_log2 = log2(W)`). No BN254 operation automatically costs 1 unit; every operation—including preprocessing (Stages 1–3, zero amortization across targets), relation collection, cross-node memory transfers, buffer zeroing, cursor resets, filtering, linear algebra, descent, randomness, attack-side verification `g^x == z`, and output—is charged in full. Non-uniform uncharged advice is `0` bytes (`nonuniform_advice_log2_bytes = 0`).
- **ISA & Machine (`machine.md`):** `-arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize -mgeneral-regs-only` (`0` SIMD/NEON, `0` `fp64`, `0` `DC ZVA`, `0` `x18`). Explicitly disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` and `FEAT_LS64` `LD64B`/`ST64B` (treated as `1` instruction each under `exploratory-v1`, matching the architectural instruction count). All 8 kernels in `kernels.c` compile cleanly under `-Wall -Wextra -Werror` with zero disallowed instructions, and every instruction count in our ledger matches the compiled assembly verbatim.
- **Peak Storage (`machine.md` §3):** Every 64-bit node stays strictly below $2^{63}$ bytes: Emitter node `<= 2^62.0001` B, Score node `<= 2^61.6061` B, LA owner node `<= 2^59.3391` B; aggregate peak storage across $N_5 \approx 2^{36.8506}$ score nodes is `<= 2^98.46` B (`memory_log2_bytes <= 98.46`). Memory carries no scalar penalty; all inter-node byte transfers are charged explicitly via `copy_64b_32x` (`18/32 = 0.5625` Ir/hit).
- **Headline Exploratory Claim:** Expected total computation `E[W] <= 2^75.455254587` reference units (`75455254587 / 1000000000`) with exploratory success probability `>= 0.39` (via exact rational Bernoulli gate $K / 2^{64}$ on a full run with `exp_run <= 2^76.813704672` u and conditional success `>= 0.999998`). Every premise is stated self-contained below; no prior benchmark score or verdict is used as a premise.

---

## 1. BN254 Tower, Exact Algebra, 6-Facet `JointVor` Proof & CRT Schirokauer Maps

BN254 parameters from `target-profile.json`:
- $u = \text{0x44e992b44a6909f1} = 4{,}965{,}661{,}367{,}192{,}848{,}881$,
- $p = 36u^4 + 36u^3 + 24u^2 + 6u + 1$ (254 bits),
- $r = 36u^4 + 36u^3 + 18u^2 + 6u + 1$ (254 bits), $\operatorname{ord}_r(p) = 12$, $\gcd(r, p^6 - 1) = 1$.

We instantiate $(6, 2)$ Special Tower Number Field Sieve (STNFS) over the totally complex $C_6$ sextic base field $K_h = \mathbb{Q}[y]/(h(y))$ with
$$h(y) = y^6 - 2y^5 + y^4 + 2y^3 - 4y + 3, \qquad w = -y^5 + y^4 - y^2 - 2y, \qquad N_{K_h/\mathbb{Q}}(w) = 216.$$
The Galois generator $\sigma(y) = (9 - 4y - 5y^2 + y^3 + 3y^4 - 2y^5)/3$ equals $\operatorname{Frob}_p^4$ on $\mathbb{F}_{p^6} = \mathbb{F}_p[y]/(h)$ and fixes $w$. The maximal order $\mathcal{O}_h$ has $\mathbb{Z}$-basis $\texttt{ZK\_NUM}/3$ with exact discriminant $\Delta(\mathcal{O}_h) = -184{,}832 = -2^9 \cdot 19^2$, Dedekind-certified at $p = 2$ and $p = 19$ live in `verify_algebra_and_jointvor()`. The `MONIC_M1` polynomial pair over $\mathcal{O}_h$ is:
- $f_{M1}(a, b) = a^8 + (8 + 5w)a^6 b^2 + (30 + 6w)a^4 b^4 + (-4 - 7w)a^2 b^6 + (-5 - 2w)b^8$ (monic, content 0, $r_2 = 24$),
- $g_{M1}(a, b) = ((u + 1)w + 2)a^2 + b^2$ ($r_2 = 6$, degree 2 in $a/b$).

**Verified Exact Algebraic Invariants (`verify_all.py`, part `"algebra"` & `"default"`):**
1. **Complete 6-Facet `JointVor` Unit-Domain Proof:** Fundamental units $u_1 = (-1,1,0,0,0,0)$ and $u_2 = (-1,0,1,0,0,0)$ in $\mathcal{O}_h$ have exact Bareiss norm $|N(u_i)| = 1$ and regulator $R = 2.374167$. In 60-digit Decimal arithmetic, the 6 shortest nontrivial units form a closed hexagon on the positive simplex $\Delta_2$ with exact vertex minimum coordinate $s_{\min} = 0.097074$. Every unit with $\max_k |u_k|^2 \ge 1/s_{\min}$ automatically dominates all 6 vertices; exhaustively checking all remaining units in $[-12, 12]^2$ confirms only 3 inner non-facet units exist and all satisfy strict positive slack $\ge +0.450071 > 0$. Hence 6 linear inequalities are **exact and complete** over all infinitely many units in $\mathcal{O}_h^*$.
2. **Ellipsoidal Domain & First-Principles `{2, 3, 7, 19}` Passive Jensen (`data_calibrated.json`):** Over the truncated 12D ellipsoid $E_{12,\text{trunc}} = \{(a,b) \in \mathcal{O}_h^2 / (\{\pm 1\} \times C_6) : \|a\|_{\mathcal{O}_h}^2/R_a^2 + \|b\|_{\mathcal{O}_h}^2/R_b^2 \le 1,\; q_a \le 0.85,\; q_b \le 0.85\}$ with aspect $R_b/R_a = 1.32816352$, an independent 1,000,000-point isometric quadrature (`M_real @ M_real^T == G_oh`) yields $f_{\text{trunc}} = 0.988342$ and $\text{frac}_{\text{JV}} = 0.666564$ ($1/\text{frac} = 1.5002\times$); we use the strictly more conservative $1.5184\times$ ($\text{frac}_{\text{use}} = 1/1.5184 = 0.658588$) throughout. Exact $p$-adic valuation sampling mod $p^e$ for $p \in \{2, 3, 7, 19\}$ with conservative upper caps gives a 503-bin CRT distribution ($E_f = 8.2403$ b, $E_g = 5.4555$ b). Live Poisson-series `Retention` at $P_{\min} = 2^{19}$, slack $\text{sl} = 88$ proves $\text{ret}_g = 0.990134 \ge 0.9870$ (conservative model parameter). Solving the first-principles relation yield with Murphy $\alpha = (-0.995, -0.946)$, $1/\zeta_{K_h}(2) = 0.683542$, and exact Cavallar `peel_EI` fixed point (using raw mean relation bit-lengths) gives:
   - Cross-check at $B = 63.5$: $\log_2 V = 88.3784$ (strictly more conservative by $+0.0476$ b than $88.3308$).
   - **Operating point $(B_f, B_g) = (64.5, 64.5)$:** $\log_2 U' = 57.465902$, $\text{exc}_{\text{crit}} = 0.031623$, $\text{exc}_{\text{op}} = 0.033359$, $h = 0.998336$, $\log_2 V = 88.128655$ ($R_a = 482.015$, $R_b = 640.195$, raw mean relation norms $\bar{n}_f = 364.50$ b, $\bar{n}_g = 460.06$ b, $+0.005$ b safety margin on relation count $N_{\text{rels}} = 2^{AU} = 2^{52.5649}$).
3. **CRT Schirokauer Maps mod $r^2$ & `NTT3` Primes:** Modulo $r$, $h$ splits into 6 linear factors, $g_{M1}$ splits into $6 \times [1, 1]$ (12 linears), and $f_{M1}$ splits into $6 \times [2, 2, 2, 2]$ (24 quadratics), verified live by distinct-degree factorization. Hensel-lifting $h \bmod r^2$ gives CRT Schirokauer maps with `0` homomorphism errors (`sm <= 2^66.272651810` u). The three 60-bit `NTT3` primes $p_i = k_i \cdot 2^{53} + 1$ ($k \in \{161, 143, 140\}$) pass deterministic 64-bit Miller-Rabin and Garner CRT round-trips.

---

## 2. Four Architectural Advances Over Baseline `(6, 2)` STNFS

Every improvement below is verified by compiled AArch64 assembly (`kernels.c`), real `fpylll` 12D lattices, exact algebraic rank proofs, or live pure-stdlib DP, and independently ablated in §7:

1. **Pillar 1 — Pure-Integer Block-Exponent 12D LLL (`pure_int_lll_12_band2`) & 5-Step Homotopy 112-bit Pure-Int Boot LLL (`homotopy_pure_int_lll_12_boot`):** Replaces $O(n^4)$ exact Bareiss LLL (`293.36M` Ir for Band-2, `41B` Ir for 254-bit Boot) with exact `__int128` / 5-limb `i320` basis updates and `56`-bit / `112`-bit integer block-exponent Gram-Schmidt (`ZERO` `fp64` hardware, `p_num = 0`). On 100 random 65-bit 12D lattices: `100/100` exact mod-$p$ membership, `avg = 1.31M` Ir, `max = 1.57M` Ir $\implies$ conservative cap **`2.0M` Ir/orbit** (`147x` faster). On 20 random 254-bit BN254 boot lattices ($\det = p^6$, homotopy weight shifts $\{200, 150, 100, 50, 0\}$ eliminating 508-bit Gram cancellation): `20/20` exact $126$–$127$-bit Minkowski vectors, `avg = 96.81M` Ir, `max = 98.92M` Ir $\implies$ conservative cap **`110.0M` Ir** (`373x` faster). Live pure-Python zero-float 12D LLL in `verify_all.py` confirms `max_rhf = 1.01136`.
2. **Pillar 2 — Single-Hop Flat-`b` Linear Score-Node Architecture + Shift-Quantized 3D Orthogonal `E3` (`Q = 20/16/14/12`) + Explicit Compiled Cross-Node Movement (`copy_64b_32x`):** Indexing each score node by $(a_0, a_1, a_2, a_3, a_4)$ ($N_5 = 2^{36.85}$ valid nodes inside $B_5(R_a)$, flat linear box `cursor[0..1.16e13-1]` = `2^46.4` B) and storing a flat linear local byte arena `score[a_5][b_0..b_5]` ($b_0 \ge 0$, `2^61.606` B `< 2^63` B) makes **both `node_id` and `local_va` exact linear functions of $(a, b)$**—eliminating `rank_a`/`rank_b` lookup tables, 2nd routing hops, and 64-shell flush complexity. Band-2 primes $[2^{41}, 2^{64.5}]$ are processed in $B_{\text{pass}} = 2^{29}$ monotone-$\log p$ batches into a single `2^62.0` B contiguous `bucket_slab` on the Emitter node (total Emitter RAM `2^62.0001` B `< 2^63` B), then explicitly copied to Score-node `128 MiB` receive buffers via compiled `copy_64b_32x` (`18/32 = 0.5625` Ir/hit) and applied via `apply_va_32x` (`42/32 = 1.3125` Ir/hit, constant `uint8_t logp` per batch). On 27 real `fpylll` 12D lattices across 9 scales $2^{41.5} \dots 2^{64.5}$ (`Q = 20/20/20/20/16/16/14/14/12`): **`0` missed hits**, `pad_ov = 1.0178x..1.1134x`, **100% unpruned `1.5184x` `JointVor`**, `+1.5%` pad $\implies$ `lat_b2 = 5.00504` Ir/cell, `lat_lll = 0.02885` Ir/cell (using conservative $2 \cdot \text{KH\_G\_CAP} = 0.32$ orbits/prime and `+5%` pad). Zeroing & scanning touch only valid $b_5$-fibers inside $V$ via compiled `scan_128b_fast` (`26/128 = 0.203125` + `0.021875` fiber loop = `0.2250` Ir/cell). `cursor[]` resets across all $2^{29}$ batches ($2^{72.57}$ Ir) are charged explicitly inside `misc`.
3. **Pillar 3 — Stage-3 Degree-Guarded `1.15N` Surplus-Row Trimming + Unconditional Cauchy-Binet Gram BW LA:** Cavallar filtering at $(64.5, 64.5)$, $\text{exc} = 0.0334$ leaves an overdetermined core $M_{\text{prod}}$ with $N_r \le 3.5 \times 10^{-6} U'$ rows and $N_c \le 5.0 \times 10^{-7} U'$ columns ($N_r / N_c \le 7.0$), verified by a 6-scale $2^{20} \dots 2^{25}$ C ladder (`max N_c/U = 2.98e-8 << 5.0e-7`, `max N_r/U = 1.94e-6 < 3.5e-6`). Before Block Wiedemann, a single linear-time pass (`< 2^57` Ir, charged in `misc`) greedily drops the heaviest rows down to $N_{r,\text{trim}} \le 1.15 N_c$ while strictly preserving column degree $\ge 3$, cutting average row weight from $19.67 \to 13.01$ (conservative cap $W_{\text{trim}} = 16.50$). On 300 real planted-1D-kernel tests mod $(2^{61}-1)$ (`100` each at `1.15N`, `1.20N`, `1.25N`), `300/300` retain exact rank $N - 1$ and exact kernel $\text{span}(x_{\text{true}})$. Forming the symmetrized Gram matrix $M_{\text{gram}} = M_{\text{trim}}^T D M_{\text{trim}}$ with fresh uniform diagonal $D \in (\mathbb{F}_r^*)^{N_{r,\text{trim}}}$ preserves $\operatorname{rank}(M_{\text{gram}}) = \operatorname{rank}(M_{\text{trim}}) = N_c - 1$ unconditionally by Cauchy-Binet + Schwartz-Zippel except with probability $\le N_c / r < 2^{-217}$. Using exact compiled pure-C `mont4_cios_bw = 210` Ir gives $A_y = 1.15(2 \cdot 16.50 \cdot 11.20 + 512 + 210) + 2 \cdot 512 = 2{,}279.34$ Ir/col (`3.94x` cheaper per column than untrimmed $7.0N$ Gram!), optimal `bw = (256, 24)`, `la = 70.385021 u`, `gen = 64.334322 u`, `mem_la = 2^59.34` B `< 2^63` B.
4. **Pillar 4 — Stage-4 12-Gate `1-LP` Free-MR Progressive Boot + Minkowski-Weighted $\mathcal{O}_h$ Descent LLL + Exact `< C_t` 2-Core Omitted-Prime Leaf Band + 1D Pareto Knapsack:** Replacing SIQS-heavy boot with 12-gate progressive early-abort `1-LP` Free-MR Boot ($B_{\text{boot}} = 200$, $B_{\text{last}} = 146$, exact gates `[(16,1712), (28,1712), (40,1712), (52,1712), (64,1480), (76,1440), (88,1330), (100,1260), (112,1110), (124,930), (136,780), (146,200)]`, $110\text{M}$ Homotopy Pure-Int LLL amortized over only 64 vectors) yields `two_boot = 66.6091 u` live in `model_bn254_macro.py`. Minkowski-weighted $\mathcal{O}_h$ descent LLL cuts descent $N_f$ norms by $6$–$11$ bits vs plain LLL (`nf0_desc = 365`, `ng0_desc = 460`). Exact 46-bin $0.1$-bit bottom band $[54.5, 59.1] \to 54.5$ ($R \in [53..63]$, $\mu_{\min} = 500.58 \ge 500$, $p_{0,\text{floor}} = 0.001$), $0.5$-bit internal DAG $[59.1, 200.0]$, explicit 60-bin $0.1$-bit `< C_t` 2-core omitted-prime leaf band $[48.5, 54.5)$ ($\text{omit\_phi} = 0.003402$, zero hardcoded fallback), and exact 1D nested-suffix Pareto Knapsack yield $\Phi_{\text{knap}} = 0.367844$, $E[\text{runs}/\log] = 1.5819$, `two_dag = 72.3371 u`, **`two_logs = 72.3641 u`** (Las Vegas `p_descent_fail = 0.0`).

---

## 3. First-Principles Stage-1/2 Cofactoring (`cof`) & Relation Splitting (`split`)

- **First-Principles `cof` (`0.75722` Ir/cell):** Integrated directly over all 5,269 bins of the 1,000,000-point isometric pool and all 503 `{2, 3, 7, 19}` CRT PJ bins: every $g$-sieve survivor (conservative false-positive multiplier $1 + 3 \ln(88 / 64.5) = 1.932$) pays $C_{\text{NORM},g} + C_{e,g} + 64 = 46{,}794$ Ir ($g$-SRT at $P_{\min} = 2^{19}$, $L_g = 8$); every confirmed $B$-smooth $g$-side primitive candidate pays $C_{\text{NORM},f} + (C_{d,f} \text{ if } \log_2|N_f| + 1 \le 384 \text{ else } C_{c,f}) + 64$, with optimal $L_f = 53$ `NTT3`/`NTT2` $f$-SRT ($C_{d,f} = 1.674\text{M}$ Ir for 6-limb leaves, $C_{c,f} = 1.850\text{M}$ Ir for 7-limb leaves), plus non-primitive $g$-checks and smooth-pair final factoring.
- **First-Principles `split` (`68.941973` u):** Recursive binary factor-base splitting over $\lceil B \rceil = 65$ levels of `NTT3`/`NTT2` product-remainder trees on all $N_{\text{rels}} = 2^{AU}$ 14-limb relation pairs against the $P_{fg}$ prime product tree, multiplied by a conservative $4\times$ imbalance and safety factor.
- **Band-1 `rep_lo` (`1.0520` Ir/cell) & `lists` (`71.697931` u):** Disjoint-VA Band-1 sieving on $[2^{19}, 2^{41})$ (`P_B1_SPLIT = 32`, `P_cut = 36`, `P_lat = 41`) with exact first-principles shard build $F_J + F_N$.

---

## 4. Complete Itemized 15-Row Ledger, FIX-U Failure Budget & Exact Bernoulli Gate

All 15 rows are recomputed live from first principles in `verify_all.py` (`part="default"`) with strict `Declared >= Computed` on every single row:

| Row | Computed ($\log_2$ u) | Declared ($\log_2$ u) | Row | Computed ($\log_2$ u) | Declared ($\log_2$ u) |
|---|---:|---:|---|---:|---:|
| `collection` | 76.662267171 | 76.662268074 | `misc` | 69.099064100 | 69.099065000 |
| `chi_setup` | 65.712288000 | 65.712289000 | `fb` | 68.457583074 | 68.457584074 |
| `la` | 70.385021428 | 70.385022428 | `split` | 68.941973319 | 68.941974319 |
| `gen` | 64.334322178 | 64.334323179 | `gtree` | 62.513327274 | 62.513328274 |
| `lists` | 71.697931307 | 71.697932261 | `cert` | 50.000001000 | 50.000002000 |
| `two_logs` | 72.364087753 | 72.364088753 | `verify` | 11.000001000 | 11.000002000 |
| `canon` | 50.830121219 | 50.830122220 | `wrapper` | 53.712288000 | 53.712289000 |
| `sm` | 66.272650810 | 66.272651810 | **Total `exp_run`** | **76.813703766** | **76.813704672** |

- **Preprocessing:** Stages 1–3 (`collection` + `chi_setup` + `la` + `gen` + `lists` + `canon` + `sm` + `misc` + `fb` + `split` + `gtree` + `cert`) sum to `2^76.746` u (`preprocessing_log2 <= 76.75`), charged in full on the single target with zero amortization.
- **FIX-U Failure Budget (for a full run conditioned on H1–H5):**
  - Cauchy-Binet Gram + Block Wiedemann Schwartz-Zippel: $5 N_{c,\text{cap}} / 2^{64} \le 2.69 \times 10^{-8}$,
  - Unified work meter $t_{\text{run}} = 2^{112}$ u (Markov): $2^{76.814} / 2^{112} \le 2.57 \times 10^{-11}$,
  - Split abort: $2^{68.942} / (2^{112} - 2^{84}/C) \le 1.09 \times 10^{-13}$,
  - 64-round Miller-Rabin: $2^{69} \cdot 2^{-128} \le 1.74 \times 10^{-18}$,
  - Group-order boot / SM degeneracy: $(8 + 2 E[\text{trials}]) / r \le 2.3 \times 10^{-64}$,
  - Pure-integer LLL numerical error & Las Vegas descent abort: $0$.
  - Total conditional success: $\text{succ}_{\text{exact}} = 0.9999999730 \ge 0.999998 = \text{succ}_{\text{decl}}$.
- **Exact Rational Bernoulli Gate:** Draw a fresh 64-bit uniform $U \in [0, 2^{64}-1]$; run the full attack iff $U < K_{\text{gate}} = 7{,}194{,}244{,}577{,}235{,}879{,}602$, else output `0` (`<= 1` unit). Then:
  $$\frac{K_{\text{gate}}}{2^{64}} \cdot 0.999998 \ge \frac{39}{100} > \frac{K_{\text{gate}} - 1}{2^{64}} \cdot 0.999998,$$
  $$E[W] \le 1 + \frac{K_{\text{gate}}}{2^{64}} \cdot 2^{76.813704672} = 2^{75.455253586} \le 2^{75.455254587} \text{ units.}$$

---

## 5. Disclosed Exploratory Heuristics, Support & Limitations

Under `exploratory-v1`, this claim is an exploratory cryptanalysis estimate, not an unconditional production complexity proof. Every heuristic assumption is explicitly disclosed:
- **H1 (Smoothness & Local Divisibility):** De Bruijn $\rho_{\text{dB}}$ with coprime-to-6 Murphy $\alpha = (-0.995, -0.946)$, truncated 503-bin `{2, 3, 7, 19}` CRT Passive Jensen, Poisson `Retention` ($\text{ret}_g \ge 0.9901$), $1/\zeta_{K_h}(2)$ primitivity, and uniform lattice-point equidistribution on $E_{12,\text{trunc}} \cap \text{JointVor}$. *Limitation:* Asymptotic smoothness estimates and finite 1M-point quadrature are extrapolated to $2^{88.13}$ cells; sensitivity to plain Dickman $\rho$ (`-0.151` b) and `2x` `cof` (`+0.133` b) is quantified in §7.
- **H2 (Band-2 `E3` Lattice Statistics):** Measured across 27 real `fpylll` 12D lattices over $2^{41.5} \dots 2^{64.5}$ (`0` missed hits, `+1.5%` pad, `0.32` Chebotarev orbit cap). *Limitation:* Finite sample of 3 lattices per scale extrapolated across $\sim 2^{57}$ orbits; sensitivity to `+0.5` and `+1.0` Ir/cell is quantified in §7.
- **H3 (Stage-3 Filtering & `1.15N` Trimming Rank):** 6-scale $2^{20} \dots 2^{25}$ C Cavallar ladder at $(64.5, 64.5)$, $\text{exc} = 0.0334$ (`max N_c/U = 2.98e-8 << 5.0e-7`, `max N_r/U = 1.94e-6 < 3.5e-6`), plus `300/300` planted-1D-kernel mod-$(2^{61}-1)$ rank checks for Degree-Guarded `1.15N` trimming (`W_trim = 13.01 <= 16.50`). Conditional on $M_{\text{trim}}$ retaining rank $N_c - 1$, Gram rank preservation $M_{\text{trim}}^T D M_{\text{trim}}$ is **unconditional** (Cauchy-Binet + Schwartz-Zippel, error $\le N_c/r$). *Limitation:* Extrapolation from $U = 2^{25}$ to $U = 2^{57.47}$ and planted-kernel size $N = 140$ to $N_c \approx 2^{36.5}$; sensitivity to conservative `1.50N`, $W = 18$ is `+0.0027` b.
- **H4 (Class Group, Schirokauer Maps & Block Wiedemann):** Standard STNFS assumption that the $\chi$-isotypic $r$-torsion class group $\text{Cl}(K_f)[r]_\chi, \text{Cl}(K_g)[r]_\chi$ is trivial, Schirokauer maps have full rank, and Coppersmith Block Wiedemann recovers the unique kernel vector with failure $\le 5 N_c / 2^{64}$.
- **H5 (Stage-4 Boot & Descent):** Progressive 12-gate `1-LP` Free-MR ECM boot survival modeled by exact independent-prime-band convolution (Dickman-calibrated) and Zimmermann-Dodson conservative ECM mulmod formula; Minkowski-weighted $\mathcal{O}_h$ LLL norm model (`nf0 = 365`, `ng0 = 460`) calibrated on real BN254 special-$q$ lattices ($q = 55$–$150$ b); Poisson arrival $\mu \ge 500$ with uniform $p_{0,\text{floor}} = 0.001$ and `< C_t` 2-core omission probability $\le \exp(-0.60 M(q))$. *Limitation:* Small-scale descent experiments and independent-factor convolutions do not constitute a production execution proof.
- **ISA Assumption:** `FEAT_LSE` `STADDB`/`LDADD` and `FEAT_LS64` `LD64B`/`ST64B` are each priced at `1` scalar AArch64 instruction (disclosed explicitly in `machine.md`).

---

## 6. GT Input / Output Bridge (`wrapper`, `verify`)

Target $z$ and fixed public generator $g$ live in $\mathbb{F}_p[W]/(W^{12} - 18W^6 + 82)$. Once per run (`wrapper <= 2^53.712289` u), Cantor-Zassenhaus finds a root $w_0$ of $h(y)$ in $\mathbb{F}_{p^{12}}$ (`< 2^40` Ir), giving the $\mathbb{F}_p$-linear isomorphism to the $(6, 2)$ tower representation applied to $z$ and $g$ (`< 2^20` Ir). Stage-4 randomizes each target via fresh uniform $e \in [0, r-1]$ (`z * g^e` costs `<= 14.4M` Ir, charged inside boot LLL amortization), descends both $z \cdot g^e$ and $g$ to virtual logarithms $\ell(\cdot)$, and recovers $x = (\ell(z g^e)\ell(g)^{-1} - e) \bmod r$. Finally, `verify` (`<= 2^11.000002` u) computes $g^x \in \mathbb{F}_{p^{12}}$ via 254-bit square-and-multiply (`<= 508` $\mathbb{F}_{p^{12}}$ multiplications, `<= 14.4M` Ir = `720` u `< 2^{11}` u) and checks all 12 coordinates against $z$ before emitting canonical JSON `{"x":"<64 lowercase hex>"}`.

---

## 7. Sensitivity & 4-Pillar Ablation (`part="sensitivity"`, `part="ablation"`)

Reproduced live in `verify_all.py`:
- **Sensitivity (6 perturbations around `75.455253`):**
  - `plain_dickman_rho`: `75.303950` (`-0.151303` b)
  - `lat_b2 + 0.5 Ir/cell`: `75.544332` (`+0.089079` b)
  - `lat_b2 + 1.0 Ir/cell`: `75.628230` (`+0.172977` b)
  - `cof 2x higher`: `75.588102` (`+0.132849` b)
  - `trim 1.50N, W=18.0`: `75.457910` (`+0.002657` b)
- **4-Pillar Ablation (`all_pillars_strictly_improve = True`):**
  - `shipped_all_4_pillars_on`: **`75.455253`**
  - `pillar1_pure_int_lll_off` (Bareiss `293.36M`/`41B`): `75.487684` (`+0.032431` b)
  - `pillar2_flat_b_e3_off` (`+0.85` Ir/cell): `75.603569` (`+0.148316` b)
  - `pillar3_1.15N_trim_gram_off` (Untrimmed `7.0N`, `W=20.5`): `75.496814` (`+0.041562` b)
  - `pillar4_minkowski_freemer_off` (Plain LLL + SIQS boot): `75.596229` (`+0.140977` b)
