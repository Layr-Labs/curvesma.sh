# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v3)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `6137/50 = 122.74` (exact 50-digit ledger: `122.733649` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit; `+0.006351` bits headroom; full-run expected `124.086565`; literal pointwise 192-bit metered hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39113524 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00093171$ including Markov early-abort & DP overflow bounds, under explicitly disclosed heuristics H1–H2).

## What Changed from v2
1. **Unconditional zero-condition-number $F_1$ Bernstein + Fourier theorem + 12-tier geometric ladder:** Replaced the wide 4-tier ladder (`2^8..2^64`) with an **8-ring (`L <= 8`) + 12-tier geometric ladder** ($P_k \in \{2^4, 2^6, 2^8, 2^{11}, \dots, 2^{35}\}$, ratio $\le 8\times \implies$ detect + 1-rev $\le 10L$). Under random-key model H1, a 4-line exact integer Bernstein polynomial identity (`[106821, 247284, 156084, 177600]`) + zero-condition-number symmetrization ($\Delta = \operatorname{diag}(1, \varepsilon^{-1/2})$) + 50-digit Franel-EGF proves **without any asymptotic CLT**:
   - Frequency-weighted detection + 1-rev cost across **ALL** $L \in [9, 2^{35}]$ is $\le 0.013446$ steps/step (charged at `0.0140`), and tier-escape rate is $\le 0.000348$/step.
   - Tail probability for **ALL** $L > 2^{35}$ is $\le 2^{-158.13}$/step, deriving the per-trail timeout rate $p_{\text{timeout}} < 1.78 \times 10^{-9}$/trail (wasted steps/step $< 4.3 \times 10^{-8}$) rather than assuming it!
2. **Real BLS12-381 8,000-step field-coordinate walk + matched random-oracle sparse-DP control:** Replaced SplitMix steady-state checks with an 8,000-step walk on **actual BLS12-381 $G_T$ elements using real 381-bit Hilbert-90 field-coordinate keys** (chi-square tests on `r_sel`, `j_canon`, low DP nibble + exact walk rates cleanly inside ledger charges), raised $c_\rho$ to `1.080`, and paired scale-matched toy sparse-DP (`u=25, dp=3`, Van Oorschot–Wiener fresh-trail-on-DP restart) with an identical-scale true random-oracle control (`ratio ~ 1.01–1.06`).
3. **Honest escape scope:** Squaring escape from $v^* = \arg\min_{v \in C} K(v)$ is explicitly stated as a heuristic escape under H1 (preserving trail merging), backed **unconditionally** against any re-entry loop by the 128-bit trail timeout $T_{\text{trail}} = 24 \cdot 2^{107}$.

## Package Files
- [submission.json](submission.json): Exact rational claim (`6137/50`) and bounded experiment specification.
- [proof.md](proof.md): Complete mathematical proof, exact zero-condition-number $F_1$ Bernstein + Fourier theorem, 12-tier geometric ladder theorem, derived trail-timeout rate, literal 192-bit pointwise cap + Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture and audit of all six strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py) & [kernels.py](kernels.py): Self-contained stdlib-only ARMv8.0-A emitter, exact NZCV emulator, GAS renderer, hex ranking/DFS/norm-13 materialization helpers, and all six kernels.
- [experiment.py](experiment.py): Zero-external-path-dependency verification suite (`~6.2 s`, `~61 MiB` RSS, stdlib only).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
