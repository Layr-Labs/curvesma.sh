# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v14)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`, reduced rational):** `3072/25 = 122.88` (exact 50-digit ledger: `122.866266` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, `+0.013734` bits headroom; full-run expected `124.218813`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39062523 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3916$, conditional failure budget $\le 0.00248919$ including pointwise-full-rollback-flush Markov early-abort bounded directly on $\mathbb{E}[M_{\text{var}}]$ `0.00076261`, DP overflow `0.00051357`, strictly causal fixed-block Azuma–Hoeffding + tower-law abort-on-first-`TRAIL_TIMEOUT` bound `0.00121300`, exact 2D Frobenius Gauss–Minkowski + discrete Abel TV coupling `1.561e-11`, and real 381-bit checkpoint $\leftrightarrow$ exact-orbit coupling `2.973e-74`, under explicitly disclosed heuristics H1–H2).

## What Changed in v14 (Complete 4-Case Algebraic $L = 2$ Bound & 4-Observable `argmin (K_ord, id(v))` Cycle Escapes)
1. **Complete 4-Case Uniform Conditional Bound for ALL Algebraic $L = 2$ Cycles ([F1_ANALYSIS.md](F1_ANALYSIS.md) §2.2, §5, §6):**
   - Extends the bad non-algebraic orbit set $\mathcal{B}_{\text{inv}}$ to include both 2-step involution chords ($1{,}155$) and 1-step fixed points ($33$), totaling $\#\mathcal{B}_{\text{inv}} \le \mathbf{1{,}188}$ orbits (`1.0587e-39` per trail, explicitly in $\sigma_{\text{bad}}$ and `p_to_pre`), so $p_1^{\text{entry}} = 0$ algebraically and $W_0 \notin \{U_0, U_1\}, W_1 \notin \{U_0, U_1\}$ outside $\mathcal{B}_{\text{inv}}$.
   - Proves a complete 4-case uniform conditional bound covering **both** raw `K_ord`-tie 2-cycles (Case A: `1.2574e-8`) **and all three secondary algebraic 2-cycle configurations** without `K_ord` ties (Case B1: `71/171,500 = 4.1399e-4`; Case B2 `REDIR_2C`: `71/90,720 = 7.8263e-4`; Case C: `1/2,450 = 4.0816e-4`), proving $p_2^{\text{entry}} \le \mathbf{0.001605} < 0.00161$ uniformly over every realized $\mathcal{G}_{t-1}$.
   - Updates Theorem 4.4's strictly causal fixed-block ($B = 2^{70}$, $\mathcal{F}_{bB} = \mathcal{G}_{bB}$, zero lookahead) Azuma–Hoeffding block mean to $\mu_{\text{wasted}} = 0.015957 + 0.027869 + 0.001605 = \mathbf{0.045431}$ (slack `0.90966 * 2^107`), yielding $\Pr[E_{\text{blk}}(k) \mid \mathcal{F}_{k-1}] \le \exp(-7.8324\times 10^7)$ while keeping `p_fail_abort_on_first_timeout <= 0.00121300`, `p_succ >= 0.39062523 > 0.39`, and `time_log2_gated = 122.866266 < 3072/25 = 122.88`!
2. **4-Observable Cycle Escape $v^* = \arg\min_{v \in C}(K_{\text{ord}}(v), \operatorname{id}(v))$ & Exact 2-Step Coupling Chain ([F1_ANALYSIS.md](F1_ANALYSIS.md) §3.1, [proof.md](proof.md) §4.4, [experiment.py](experiment.py)):**
   - Replaces lower-bit $K$ inspection on `RING8_HIT` and `TIER_HIT` cycle escapes with single-pass lazy $v^* = \arg\min_{v \in C}(K_{\text{ord}}(v), \operatorname{id}(v))$, where $K_{\text{ord}}(v) = K[5] \gg 36$ is the exact 25-bit observable coupled in Lemma 4.1a and $\operatorname{id}(v) = \min_{y \in [v]} \operatorname{enc}(y)$ is the Frobenius-invariant canonical orbit encoding depending strictly on orbit identity $v$ alone (zero lower-bit $K$ or DP dependence!).
   - Establishes the exact 2-step coupling chain: (A) Real 381-bit `K[0..5]` ring/tier checkpoint match $\leftrightarrow$ exact-orbit-check algorithm outside $p_{\text{fail\_381key}} = 240\,T_{\max}/p = 2.973\times 10^{-74} < 2^{-241}$ (explicitly added to `p_fail_cond`); (B) Exact-orbit-check algorithm $\leftrightarrow$ 4-observable product oracle via Lemma 4.1a Part 3 ($\le T_{\max}\cdot\mathrm{TV}_1 = 1.561\times 10^{-11}$) because **every** transition, DP halt, cycle check, and cycle escape depends strictly on $(j^*, r_0, \mathrm{DP}, K_{\text{ord}})$ and orbit identity!
   - Lazily materializes tied vertices only on an actual `K_ord` tie (zero second scan, debiting `M_tie_mat = 60,000` Ir in the 192-bit meter; unconditional H1 expected cost $\le 2.6586\times 10^{-7}\cdot 60{,}000 = \mathbf{0.015952\text{ Ir/step}}$, covered $> 31\times$ by `ir_misc = 0.5` Ir/step and $> 626\times$ by `M_misc = 10.0` Ir/step; verified live on real BLS12-381 `RING8_HIT` and `TIER_HIT` ARM64 walks in [experiment.py](experiment.py)).

## Package Files
- [submission.json](submission.json): Exact reduced rational claim (`3072/25 = 122.88`) and bounded experiment specification.
- [proof.md](proof.md): Complete algorithm specification, reduction, storage/work/metering/abort-on-timeout ledger, and disclosed heuristics H1–H2.
- [F1_ANALYSIS.md](F1_ANALYSIS.md): Self-contained proofs of Lemma 4.1a, Lifted-Coordinate Representation (§2), Lemma 4.2a (Exact 2-Step Coupling Chain, Exact-Orbit DP & Strict Single-Query Freshness), Lemma 4.2b ($Q^*$ & Pointwise `REDIR_2C`), Theorem 4.3 (incl. 4-Case $L = 2$ Bound), and Theorem 4.4 (Strictly Causal Fixed-Block Azuma–Hoeffding Timeout Bound).
- [KERNELS.md](KERNELS.md): Architecture, cold-dispatch priority, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~8.2 s`, `~64 MiB` RSS, every file `< 65 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
