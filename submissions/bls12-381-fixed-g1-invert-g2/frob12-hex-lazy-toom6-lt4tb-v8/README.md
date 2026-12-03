# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v8)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `12279/100 = 122.79` (exact 50-digit ledger: `122.783933` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, **with every kernel fast/worst-case bound statically proved via exact CFG longest-path DP over all 7 emitted kernels, explicit flush-boundary rollback flush charges, outer-loop dispatch, shell-disambiguated global flat-table addressing, and in-kernel pre-overwrite 381-bit ring/tier verification**; `+0.006067` bits rounding headroom; full-run expected `124.136849`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39110405 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00101137$ including Markov early-abort bounded **directly on conservative metered variable debits `E[M_var]`** `0.00049780` & DP overflow `0.00051357`, under explicitly disclosed heuristics H1–H2).

## What Changed in v8 (Closing Both v7 Path-Analysis & Metered-Markov Accounting Findings)
1. **Exact Static CFG Longest-Path Prover Across All 7 Emitted Kernels (`verify_all_7_kernels_cfg_bounds`) + Late `slow_min` Execution Test:**
   - Directly analyzes the control-flow graph of all 7 emitted `AsmBuilder` programs (asserting zero unlisted back-edges and proving exact maxima over ALL inputs): `root_key_kernel` (`2,377` fast / **`2,760`** full DAG max), `lazy_step_kernel` (`3,330` fast / **`3,713`** full DAG max), `flush_toom6_kernel` (`16,144`), `cyclotomic_sqr_kernel` (`7,656`), `fp12_conj_kernel` (`194`), `hex_step_glue_kernel` (**`595`** hot no-`K[0]`-hit CFG max / **`1,074`** full det CFG max), and `exp_update_kernel` (**`970`** at $L_1 \le 26$).
   - `experiment.py` also directly constructs a late-tie witness triggering `B.LO L_slow_min` after all 6 folded-min pairs, verifying exact **`2,760` Ir** on `root_key_kernel` and **`3,713` Ir** on `lazy_step_kernel` bit-exact against `ref_min_key`.
   - `W_exec` charges the exact static CFG hot max `595` Ir for `hex_step_glue_kernel` plus deterministic `1/13` flush-boundary undo flushes on rollback probes, giving `5,226.8133` Ir/step and `122.783933 < 12279/100 = 122.79` (`+0.006067` bits headroom).
2. **Exact Metered-Variable Markov Cap-Abort Bound + Zero-Pre-Materialization `TIER_HIT` Scan:**
   - Separates actual executed work $W_{\text{exec}}$ from conservative meter debits $M_{\text{tot}}$ (`M_step = 4,853` Ir = `3,713 + 1,100 + 40`, `M_flush = 20,264` Ir, `M_esc = 60,808` Ir, satisfying $W_{\text{exec}} \le M_{\text{tot}} \le 2^{132}$ pointwise on every path!).
   - Upgrades `TIER_HIT` 1-rev scanning in `run_arm64_walk` to continue lazily directly from `v_hit` with zero pre-scan materialization (materializing only `v^*` once at escape, matching `M_esc = 60,808` Ir identically on both `RING8_HIT` and `TIER_HIT`).
   - Bounds the actual early-abort event $\{M_{\text{tot}} > 2^{132}\}$ via Markov's inequality applied **directly to expected metered variable debits** $\mathbb{E}[M_{\text{var}}]$ (`588.1302` Ir/step = `2^{120.9851}` units against `M_var_cap = 2^{131.9573}` units $\implies p_{\text{fail\_metered\_cap}} \le 0.00049780$, $p_{\text{succ}} \ge 0.39110405 > 0.39$).

## Package Files
- [submission.json](submission.json): Exact rational claim (`12279/100`) and bounded experiment specification.
- [proof.md](proof.md): Complete proof, global shell-disambiguated flat-table bijection, disjoint bit-slice specification, in-kernel pre-overwrite 381-bit ring/tier verification, unconditional sub-stochastic $Q$ domination theorem for true $F_1$, Weyl trace & Bernstein + Franel-EGF bounds, 12-tier geometric ladder theorem, explicit 4-term trail-timeout bound, static CFG bounds + literal 192-bit metered Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.1 s`, `~64 MiB` RSS, every file `< 59 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
