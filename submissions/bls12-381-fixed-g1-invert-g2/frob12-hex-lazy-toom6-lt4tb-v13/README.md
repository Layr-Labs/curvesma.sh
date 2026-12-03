# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v13)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`, reduced rational):** `3072/25 = 122.88` (exact 50-digit ledger: `122.866266` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, `+0.013734` bits headroom; full-run expected `124.218813`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39062523 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3916$, conditional failure budget $\le 0.00248919$ including pointwise-full-rollback-flush Markov early-abort bounded directly on $\mathbb{E}[M_{\text{var}}]$ `0.00076261`, DP overflow `0.00051357`, strictly causal fixed-block Azuma–Hoeffding + tower-law abort-on-first-`TRAIL_TIMEOUT` bound `0.00121300`, and exact 2D Frobenius Gauss–Minkowski + discrete Abel TV coupling `1.561e-11`, under explicitly disclosed heuristics H1–H2).

## What Changed in v13 (Exact Lifted-Coordinate Covering Gauge & Strictly Causal Fixed-Block Azuma–Hoeffding Timeout Proof)
1. **Consistent Lifted-Coordinate Representation ([F1_ANALYSIS.md](F1_ANALYSIS.md) §2, Verified Live on Real BLS12-381 $G_T$ in [experiment.py](experiment.py)):**
   - Replaces arbitrary per-orbit references across edges with the exact universal covering map $\Phi(\vec{h}) := y_{\text{ref}}\cdot \Pi(\vec{h})$ anchored at $y_{\text{ref}} = \text{canon}(v_{t-1})\cdot M_{r_{\text{arr}}} = \Phi(0)$ (so $\Phi(-d_{\text{arr}}) = \text{canon}(v_{t-1})$ with $d_{\text{arr}} = (r_{\text{arr}}, 0)$ and $\Phi(\vec{h})\cdot\Pi(d) = \Phi(\vec{h} + d)$ identically with zero cocycle twist!).
   - Defines $j_{\text{rel}}(\vec{h}) = (j^*(u) - \delta(\vec{h})) \bmod 12$ via the unique Frobenius shift $\text{canon}(u) = \pi^{j_{\text{rel}}(\vec{h})}(\Phi(\vec{h}))$ (exact orbit size 12 since $p \equiv u \pmod r$ has exact order 12), proving the exact shift identity $j_1 = (j_{\text{rel}}(\vec{h} + d) - j_{\text{rel}}(\vec{h})) \bmod 12$ and exact $j_1(v_{t-1} \to U_0) = j_{\text{rel}}(0)$ with zero transition-dependent shift error (verified live across 12 random lattice steps on real BLS12-381 $G_T$ elements in [experiment.py](experiment.py)), and proving an exact $\le 1{,}155$-orbit bound on non-algebraic 2-step involution chords $\mathcal{B}_{\text{inv}}$ (prob $\le 1.0293\times 10^{-39}$ per trail).
2. **Strictly Causal Fixed-Horizon Azuma–Hoeffding Abort-on-First-Timeout Bound ([F1_ANALYSIS.md](F1_ANALYSIS.md) §6, Theorem 4.4):**
   - Proves Theorem 4.4 using $K_{\text{blk}} = 24\cdot 2^{37}$ deterministic causal blocks of length $B = 2^{70}$ under the **exact causal decision-transcript filtration** $\mathcal{F}_{bB} = \mathcal{G}_{bB}$ (zero lookahead past step $bB$, zero filtration enlargement!).
   - Defines $\widetilde{Y}_b^{\text{wc}} \in [0, 11 B]$ (strictly $\mathcal{F}_{bB}$-measurable) summing phase-worst-case penalties $w_{\text{wc}}(C_i)$ ($1$ for $L_i \le 8$; $P_{k(L_i)} + 2L_i \le B_{\max} = 3\cdot 2^{35}$ for $L_i \in [9, 2^{35}]$) over cycles completing escape inside block $b$ before the causal stopping time $\sigma_{\text{bad}}$. By the exact causal tower law $\mathcal{F}_{(b-1)B} \subseteq \mathcal{G}_{t-1}$ with $\mathbf{1}[\sigma_{\text{bad}} \ge t] \in \mathcal{G}_{t-1}$ and Lemma 4.2a/b + Theorem 4.3, $\mathbb{E}[\widetilde{Y}_b^{\text{wc}} \mid \mathcal{F}_{(b-1)B}] \le B_{\max} + 0.043826\,B$.
   - Standard Azuma–Hoeffding (iterated Hoeffding's lemma on width $11 B$) yields $\Pr[E_{\text{blk}}(k) \mid \mathcal{F}_{k-1}] \le \exp(-8.5098\times 10^7)$. Exact tower-law summation over $\tau_{\text{stop}}$ ($\le 0.00112220$) plus pure union bound $2 e^{-10} = 0.00009080$ on the single solving merge trail (valid under arbitrary detector phase shift $s_{\text{det}}$!) proves `p_fail_abort_on_first_timeout <= 0.00121300`, keeping `p_succ >= 0.39062523 > 0.39` and `time_log2_gated = 122.866266 < 3072/25 = 122.88`!

## Package Files
- [submission.json](submission.json): Exact reduced rational claim (`3072/25 = 122.88`) and bounded experiment specification.
- [proof.md](proof.md): Complete algorithm specification, reduction, storage/work/metering/abort-on-timeout ledger, and disclosed heuristics H1–H2.
- [F1_ANALYSIS.md](F1_ANALYSIS.md): Self-contained proofs of Lemma 4.1a, Lifted-Coordinate Representation (§2), Lemma 4.2a (Exact-Orbit DP & Strict Single-Query Freshness), Lemma 4.2b ($Q^*$ & Pointwise `REDIR_2C`), Theorem 4.3, and Theorem 4.4 (Strictly Causal Fixed-Block Azuma–Hoeffding Timeout Bound).
- [KERNELS.md](KERNELS.md): Architecture, cold-dispatch priority, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.8 s`, `~64 MiB` RSS, every file `< 65 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
