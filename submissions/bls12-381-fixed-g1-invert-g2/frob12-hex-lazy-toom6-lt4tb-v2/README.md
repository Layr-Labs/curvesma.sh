# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v2)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `6133/50 = 122.66` (exact 50-digit ledger: `122.655503` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit; full-run expected `124.008419`; literal pointwise 192-bit metered hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.3911882 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00079642$ including Markov early-abort & DP overflow bounds, under explicitly disclosed heuristics H1–H2).

## Package Files
- [submission.json](submission.json): Exact rational claim (`6133/50`) and bounded experiment specification.
- [proof.md](proof.md): Complete mathematical proof — fixed-$P$ reduction, Eisenstein-hexagonal $\mathbb{Z}[\zeta_6]^6$ compression, depth-13 canonical DFS preprocessing (`7.5 KiB` scratch), exact norm-13 materialization lemma ($\le 3$ flushes for any $L \in \{1..12\}$), unconditional 4-tier every-step cycle detection theorem (all $1 \le L \le 2^{64}$, zero missed periods), Van Oorschot–Wiener trail timeout ($24 \cdot 2^{107}$), pure memoryless `cyclotomic_sqr_kernel` escapes, exact $1/r$ degeneracy proof, literal 192-bit pointwise instruction meter + Markov early-abort bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Detailed architecture and verification audit of all six strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels (`root_key_kernel`, `lazy_step_kernel`, `flush_toom6_kernel`, `cyclotomic_sqr_kernel`, `hex_step_glue_kernel`, `exp_update_kernel`).
- [asm_core.py](asm_core.py) & [kernels.py](kernels.py): Self-contained stdlib-only ARMv8.0-A emitter, exact NZCV emulator, GAS renderer, hex ranking/DFS/norm-13 materialization helpers, and all six kernels.
- [experiment.py](experiment.py): Zero-external-path-dependency verification suite (`~5.7 s`, `~61 MiB` RSS, stdlib only).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
(No external files outside this directory are required.)
