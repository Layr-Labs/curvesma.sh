# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v9)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`, reduced rational):** `3072/25 = 122.88` (exact 50-digit ledger: `122.866266` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, `+0.013734` bits headroom; full-run expected `124.218813`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39110058 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3916$, conditional failure budget $\le 0.00127532$ including pointwise-full-rollback-flush Markov early-abort bounded directly on $\mathbb{E}[M_{\text{var}}]$ `0.00076175`, DP overflow `0.00051357`, and telescoping $\mathcal{D}_K$ product-law TV coupling `1.112e-23`, under explicitly disclosed heuristics H1–H2).

## What Changed in v9 (Closing Both v8 Order-Key Distribution & Rollback-Flush Findings)
1. **Exact Frobenius-12 Canonical-Key Law $\mathcal{D}_K$ (`0 <= K <= p/3`), Telescoping TV Coupling Proof, Distribution-Free Lemma 4.2, and Live Real-BLS12-381 `K_ord` + Joint Diagnostics:**
   - Derives the exact discrete survival function of $K([y]) = \min_{0 \le j < 12}\kappa(\pi^j(y))$ respecting BOTH $\pi^6$-negation ($\kappa(\pi^{j+6}) \equiv -\kappa(\pi^j) \pmod p$) and $\pi^4$-zero-sum ($\kappa(\pi^j)+\kappa(\pi^{j+4})+\kappa(\pi^{j+8}) \equiv 0 \pmod p$): unconditionally $0 \le K \le \lfloor p/3 \rfloor$, with $S_6(x) = \frac{(p-3x+1)^2(p-3x+2)^2}{p^4}$ (strictly decreasing PMF on $x \ge 1$, verified exact on $p \in \{31, 61, 97\}$).
   - Proves a 3-line unconditional telescoping TV coupling bound $\mathrm{TV}((K_{\text{ord}}, K_{\text{low}}), K_{\text{ord}} \otimes \mathrm{Unif}\{0, \dots, 2^{171}-1\}) \le 30 \cdot 2^{171}/p < 2^{-204.8}$ per orbit ($\le 1.112 \times 10^{-23} < 2^{-75}$ across $T_{\max}$ orbits, added explicitly to `p_fail_cond`).
   - Proves Lemma 4.2 completely **distribution-free over ANY i.i.d. order-key law $\mathcal{D}_{\text{ord}}$ (including ties and worst-case arrival conditioning)**: $\Pr[X < Y] = (1 - \Pr[X = Y])/2 \le 1/2$, $\Pr[H_{\text{arr}} \mid \kappa] = 1 - g(\kappa)/36 \ge 35/36$, and $\Pr[\text{REDIR\_2C} \mid H_{\text{arr}}, \kappa] \le \ell(\kappa)/(35+\ell(\kappa)) \le 1/36 < 1/35$ (plus explicit `UMULH` rounding factor $(1+2^{-63})^L < 1+2^{-27}$).
   - Adds direct 8,000-step real BLS12-381 checks asserting `0 <= K <= p/3` on 100% of observations, `7,974/7,974` unique `K_ord` values (`0` ties), `chi2_kord_exact_cdf_9dof = 17.97`, `chi2_kord_vs_r_sel_indep_6dof = 4.13`, and `chi2_kord_vs_dp_K1_indep_9dof = 6.35`.
2. **Exact Pointwise Flush Decomposition Charging a Full `1.0` Speculative Extra Flush Per Rollback:**
   - Partitions every non-escape flush into **committed flushes** ($N_{\text{flush}}^{\text{comm}} \le \lfloor (T_{\text{normal}} + T_{\text{det\_rev}})/13 \rfloor + 1$) and **rolled-back speculative flushes** ($N_{\text{flush}}^{\text{rb}} \le N_{\text{rb}}$), proving $N_{\text{flush}}^{\text{tot}} \le (T_{\text{normal}} + T_{\text{det\_rev}})/13 + 1 + N_{\text{rb}}$ pointwise on every trajectory (matching the targeted flush-boundary test with 1 rollback and 2 flushes).
   - Charges a **full `1.0` extra flush** on every rollback at conservative rate `0.0165` (covering both normal and 1-rev scan rollbacks; $> 10\times$ above measured norm-12 boundary rollback rate `0.00162`) in BOTH `W_exec` (`5,532.3634` Ir/step $\implies 122.866266 < 3072/25 = 122.88$) and `M_var` (`M_rb_wc = 25,117` Ir, `899.9724` Ir/step $\implies p_{\text{fail\_metered\_cap}} = 0.00076175$, $p_{\text{succ}} \ge 0.39110058 > 0.39$ at $p_{\text{gate}} = 0.3916$).

## Package Files
- [submission.json](submission.json): Exact reduced rational claim (`3072/25 = 122.88`) and bounded experiment specification.
- [proof.md](proof.md): Complete proof, exact Frobenius-12 $\mathcal{D}_K$ law & telescoping TV coupling lemma, distribution-free Lemma 4.2, exact pointwise flush decomposition, static CFG bounds + literal 192-bit metered Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.3 s`, `~64 MiB` RSS, every file `< 61 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
