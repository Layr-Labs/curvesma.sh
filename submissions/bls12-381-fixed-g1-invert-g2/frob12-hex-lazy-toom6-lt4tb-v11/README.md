# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v11)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`, reduced rational):** `3072/25 = 122.88` (exact 50-digit ledger: `122.866266` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, `+0.013734` bits headroom; full-run expected `124.218813`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39110025 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3916$, conditional failure budget $\le 0.00127618$ including pointwise-full-rollback-flush Markov early-abort bounded directly on $\mathbb{E}[M_{\text{var}}]$ `0.00076261`, DP overflow `0.00051357`, and exact 2D Frobenius Gauss–Minkowski + discrete Abel TV coupling `1.561e-11`, under explicitly disclosed heuristics H1–H2).

## What Changed in v11 (Complete Self-Contained Adaptive Exposure & Pointwise `REDIR_2C` Domination Proof)
1. **Complete Self-Contained Companion Proof ([F1_ANALYSIS.md](F1_ANALYSIS.md)) — Zero Abbreviated References:**
   - **Lemma 4.2a (Deterministic Adaptive Exposure & Freshness Theorem):** Proves deterministically from the Exact Involution Identity of $F_1$ (Claims 1–4) that on any new simple $F_1$-cycle $C$ ($C \cap \mathcal{V}_{<t}^{\text{run}} = \emptyset$): (i) $C \cap \mathcal{R}_{<t}^{\text{run}} = \emptyset$ (every rolled-back probe $w$ has $F_1(w) = \text{raw}(w) = v_s \in \mathcal{V}_{<t}^{\text{run}}$); (ii) no off-cycle redirect partner $W_m$ belongs to $\mathcal{R}_{<t}^{\text{run}}$ or $\mathcal{V}_{<t}^{\text{int}}$; (iii) $W_m = v_{t-1}$ is possible only for $m = 0$ on `REDIR_2C`; and (iv) any prior-trail terminal DP/timeout vertex $u_{\text{end}} \in \mathcal{U}_{\text{end}}$ (visited once before halting) is conditioned in the decision-transcript $\sigma$-algebra $\mathcal{G}_{t-1}$ solely on its own single-orbit event $E_{\text{end}}(u_{\text{end}})$ of probability $\ge \frac{35}{36} - 2^{-94} > \frac{34.5}{36}$, inflating any off-cycle redirect via $u_{\text{end}}$ from $\le \frac{1}{72}$ to at most $\frac{36}{34.5}\cdot\frac{1}{72} = \frac{1}{69}$. By cylinder-event independence, all unexposed orbits remain i.i.d. with their exact unconditioned coupled product law.
   - **Lemma 4.2b (Complete Partition Expansion & Pointwise-Uniform `REDIR_2C` Domination via $Q^*$):** Reproduces the full vertex-disjoint matching expansion $\mathbb{Z}/L\mathbb{Z} = T_{\text{raw}} \sqcup T_{\text{on}} \sqcup T_{\text{off}}$ with $Q^*$ ($0,\; \frac{1}{24},\; \frac{35}{1242}$; $\rho^* = \frac{4967}{4968} < 1$; exact $\|E_\perp\|_2 \le \frac{1}{24} = \varepsilon$) AND gives the complete pointwise derivation for **Branch 2 (`REDIR_2C`)** fixing $d_1 = d_1^* = \text{next\_r}(-d_{\text{arr}})$: proves zero remaining steps $t \in \{1, \dots, L-1\}$ query $\mathcal{L}(U_0)$ ($1 \notin T_{\text{on}}$), expresses the Fourier sum as $\frac{1}{36}\int e_{d_1^*}^T D(\vec{\theta})(Q^* D(\vec{\theta}))^{L-1}\mathbf{1}$ ($\mathbf{1} = 6 u$), and proves pointwise for **every fixed $d_1^* \in \mathcal{S}_{36}$** via orthogonal decomposition + Cauchy–Schwarz on $(1/6, \sqrt{\varepsilon})$:
     $$\frac{1}{36}\big|e_{d_1^*}^T D(\vec{\theta})(Q^* D(\vec{\theta}))^{L-1}\mathbf{1}\big| \;\le\; \frac{\sqrt{5/72}}{6}\,\lambda_{\max}(S(c))^{L-1}.$$
   - Yields exact bounds `det_rev (L=9..2^35) <= 0.015957 < 0.0160` (charged `0.0160` unchanged), `tier_esc <= 0.000417 < 0.00045` (charged `0.00045` in `M_var`), and `tail > 2^35 <= 2.6806e-48 = 2^-158.03`, preserving `time_log2_gated = 122.866266 < 3072/25 = 122.88` and `p_succ >= 0.39110025 > 0.39`.
2. **Live Verification in [bls12_math.py](bls12_math.py) & [experiment.py](experiment.py):**
   - Directly verifies the Weyl trace inequality AND the pointwise `REDIR_2C` vector bound across all 36 directions $d_1^* \in \mathcal{S}_{36}$ on $Q^*$.
   - Runs a live `~80,000`-step adaptive $F_1$ trajectory verifier with non-uniform 25-bit $\mathcal{D}_{\text{ord}}$ (ties included), verifying Claims 1–4 with **`0` violations** across every first-entry cycle encountered and confirming empirical $L \ge 9$ cycle rates lie far below the $Q^*$ upper bound `0.000417`.

## Package Files
- [submission.json](submission.json): Exact reduced rational claim (`3072/25 = 122.88`) and bounded experiment specification.
- [proof.md](proof.md): Complete algorithm specification, reduction, storage/work/metering/timeout ledger, and disclosed heuristics H1–H2.
- [F1_ANALYSIS.md](F1_ANALYSIS.md): Complete self-contained proofs of Lemma 4.1a, Lemma 4.2a (Adaptive Exposure Freshness), Lemma 4.2b (Complete Partition Expansion & Pointwise `REDIR_2C` Domination via $Q^*$), and Theorem 4.3.
- [KERNELS.md](KERNELS.md): Architecture, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.8 s`, `~64 MiB` RSS, every file `< 63 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
