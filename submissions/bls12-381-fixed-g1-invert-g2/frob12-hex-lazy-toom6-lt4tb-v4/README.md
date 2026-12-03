# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v4)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `6137/50 = 122.74` (exact 50-digit ledger: `122.736702` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit; `+0.003298` bits headroom; full-run expected `124.089617`; literal pointwise 192-bit metered hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39113171 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00094072$ including Markov early-abort `0.00042716` & DP overflow `0.00051357`, under explicitly disclosed heuristics H1–H2).

## What Changed in v4
1. **Exact sub-stochastic domination for true $F_1$ (closing the v3 Lemma 4.2 gap):** Instead of identifying true $F_1$ with a non-backtracking Markov chain (which overlooks secondary 2-cycles involving redirected edges), `proof.md` Lemma 4.2 + Theorem 4.3 prove a direct gap-free stochastic domination bound over **true $F_1$** simple algebraic cycles ($L \ge 3$) via the sub-stochastic $36 \times 36$ matrix $Q$ ($0, 108/2592, 73/2592$, row/col sum $\rho = 2590/2592 < 1$, $\|E_\perp\|_2 \le 1/24$), accounting explicitly for geometric exclusion of $d_{t+1} = -d_t$, non-adjacent chord exclusion, disjoint on-cycle/off-cycle partition independence, mutually exclusive shared off-cycle partners, pointwise-worst-case arrival conditioning ($36/35$ and $1/(35\rho)$ uniformly over all $K(v_{t-1}) \in [0, 1]$), Weyl's eigenvalue-singular value trace inequality ($35\cdot 24^{-L/2}$), and exact positive integer Bernstein coefficients `[12556, 30224, 27724, 35000]` ($D = 5{,}760{,}000$). Combined detection + 1-rev overhead across ALL $L \in [9, 2^{35}]$ is $\le 0.015175$ steps/step (charged `0.0160`), tier escapes $\le 0.000395$/step, and tail $L > 2^{35} \le 2^{-158.05}$/step.
2. **Explicit 4-term trail-timeout sum:** Both `proof.md` Section 4.4 and `reproduce_ledger` in `experiment.py` explicitly compute and sum all four timeout mechanisms ($p_1 = 3.7751\times 10^{-11}$, $p_2 = 1.7353\times 10^{-9}$, $p_3 = 1.0289\times 10^{-14}$, $p_4 = 2.0823\times 10^{-11}$), giving $p_{\text{timeout}} = 1.7938\times 10^{-9} < 1.80\times 10^{-9}$/trail ($\le 4.3052\times 10^{-8}$ wasted steps/step).

## Package Files
- [submission.json](submission.json): Exact rational claim (`6137/50`) and bounded experiment specification.
- [proof.md](proof.md): Complete mathematical proof, exact sub-stochastic $Q$ domination theorem for true $F_1$, Weyl trace & Bernstein + Franel-EGF bounds, 12-tier geometric ladder theorem, explicit 4-term trail-timeout bound, literal 192-bit pointwise cap + Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture and audit of all six strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py) & [kernels.py](kernels.py): Self-contained stdlib-only ARMv8.0-A emitter, exact NZCV emulator, GAS renderer, hex ranking/DFS/norm-13 materialization helpers, and all six kernels.
- [experiment.py](experiment.py): Zero-external-path-dependency verification suite (`~6.5 s`, `~61 MiB` RSS, stdlib only).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
