# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v12)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`, reduced rational):** `3072/25 = 122.88` (exact 50-digit ledger: `122.866266` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, `+0.013734` bits headroom; full-run expected `124.218813`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39064771 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3916$, conditional failure budget $\le 0.00243179$ including pointwise-full-rollback-flush Markov early-abort bounded directly on $\mathbb{E}[M_{\text{var}}]$ `0.00076261`, DP overflow `0.00051357`, exact abort-on-first-`TRAIL_TIMEOUT` martingale/tower-law bound `0.00115561`, and exact 2D Frobenius Gauss–Minkowski + discrete Abel TV coupling `1.561e-11`, under explicitly disclosed heuristics H1–H2).

## What Changed in v12 (Zero Timeout Endpoints, Exact-Orbit DP Lookup, Exact `1/70` Product-Cylinder Freshness & Multi-Trail Verifiers)
1. **Abort-on-First-`TRAIL_TIMEOUT` & Exact Run-Level Martingale Bound ([F1_ANALYSIS.md](F1_ANALYSIS.md) §3 & §6, Theorem 4.4):**
   - On `TRAIL_TIMEOUT` (`flags & 128` at $T_{\text{trail}} = 24\cdot 2^{107}$, checked after `DP_HIT`), the host **immediately aborts the entire run and outputs failure**. Consequently, on **every** non-aborted execution prefix up to step $t$, $\mathcal{U}_{\text{to}} = \emptyset$ **identically** — zero unstored timeout endpoints can ever exist or be revisited!
   - Proves the exact run-level failure probability `p_fail_abort_on_first_timeout <= 0.00115561` using: (i) a 1-line unconditional bound $\sum_{L=3}^{8} p_L^{\text{entry}} \le 0.027869$ from $Q^* \le \frac{3}{2}\cdot\frac{1}{36} J$ giving $\mu_{\text{wasted}} \le 0.043826$ across all $L \in [2, 2^{35}]$; (ii) a non-overlapping jump-filtration Freedman martingale bound proving $\Pr[\text{wasted} > 2\cdot 2^{107} \text{ across } D_0 = 22\cdot 2^{107}] \le \exp(-1.9347\times 10^{20})$; (iii) exact tower-law / Tonelli summation over $\tau_{\text{stop}}$ ($\mathbb{E}[\tau_{\text{stop}}]\cdot p_{\text{to\_pre}} \le 551{,}441.40 \times 2.0350\times 10^{-9} = 0.00112220$); and (iv) a pure union bound $2 e^{-11} = 0.00003340$ on the single solving-collision merge trail $A^{\text{merge}}$.
2. **Exact-Orbit DP Lookup & Strict Single-Query Product-Cylinder Theorem ([F1_ANALYSIS.md](F1_ANALYSIS.md) §3–§4, Lemmas 4.2a & 4.2b):**
   - The open-addressing DP table uses the 128-bit tag `(K[3], K[2])` strictly as an internal hash lookup index. On any tag match, the host verifies **exact orbit equality** across all 12 Frobenius shifts $j \in \{0..11\}$ from `(a, b)` and `(a', b')`; false 128-bit tag collisions (expected count $< 2^{-65}$) never halt the run and simply advance linear probing.
   - Coupled to the uncapped exact-orbit reference process, the 5-way disjoint partition $\mathcal{E}_{<t}^{\text{run}} = \mathcal{V}_{<t}^{\text{int}} \sqcup \{v_{t-1}\} \sqcup \mathcal{R}_{<t}^{\text{run}} \sqcup \mathcal{U}_{\text{DP}}^{\text{redir}} \sqcup \mathcal{U}_{\text{DP}}^{\text{clean}}$ proves Claim 5 (every $u \in \mathcal{U}_{\text{DP}}^{\text{clean}}$ was queried **strictly once** before step $t$), making $\{\mathcal{G}_{t-1} = \tau\}$ an **exact product of single-orbit cylinder events** with zero joint fingerprint constraints and exact inflation factor $\le \mathbf{36/35}$!
   - Tightens $Q^*$ off-cycle entries to exact $\frac{71}{2520} = \frac{1}{36}(1 + \frac{1}{70})$ ($\rho^* = \frac{2519}{2520} < 1$, $\|E_\perp\|_2 \le \frac{34+71}{2520} = \frac{1}{24} = \varepsilon$), keeping `det_rev <= 0.015957 < 0.0160`, `tier_esc <= 0.000417`, `tail <= 2^-158.03`, `time_log2_gated = 122.866266 < 3072/25 = 122.88`, and `p_succ >= 0.39064771 > 0.39`.
3. **Two-Phase Multi-Trail Shared-Oracle Adaptive Verifier ([bls12_math.py](bls12_math.py) & [experiment.py](experiment.py)):**
   - **Phase A (`600` shared-oracle runs on unwrapped $\mathbb{Z}[\zeta_6]^6$, `71,158` steps, `2,346` trails, `555` DP-collision halts, `45` timeout aborts):** verifies `0` Claims 1–4 violations across full cross-trail sets, `0` single-query violations on $\mathcal{U}_{\text{DP}}^{\text{clean}}$, and `empirical_L_ge_9_rate < 0.000417`.
   - **Phase B (`8,000` dense shared-oracle runs on exact Frobenius-12 group $u=5, r=601, N=50$, `90,794` steps, `28,504` trails, `20,504` DPs, `7,173` DP-collision halts, `722` timeout aborts, `19` cross-trail `U_DP -> R_run` moves):** verifies `0` Claims 1–4 violations, `0` single-query violations on $\mathcal{U}_{\text{DP}}^{\text{clean}}$, real `W_m in U_DP^clean` hits, and empirical $\mathcal{U}_{\text{DP}}^{\text{clean}}$ redirect rate `0.013961 ± 0.000824` vs theoretical `1/70 = 0.014286`.

## Package Files
- [submission.json](submission.json): Exact reduced rational claim (`3072/25 = 122.88`) and bounded experiment specification.
- [proof.md](proof.md): Complete algorithm specification, reduction, storage/work/metering/abort-on-timeout ledger, and disclosed heuristics H1–H2.
- [F1_ANALYSIS.md](F1_ANALYSIS.md): Complete self-contained proofs of Lemma 4.1a, Lemma 4.2a (Exact-Orbit DP & Strict Single-Query Product-Cylinder Freshness), Lemma 4.2b (Complete Partition Expansion & Pointwise `REDIR_2C` Domination via $Q^*$), Theorem 4.3, and Theorem 4.4 (Freedman + Tower-Law Abort-on-First-Timeout Bound).
- [KERNELS.md](KERNELS.md): Architecture, cold-dispatch priority, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.8 s`, `~64 MiB` RSS, every file `< 64 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
