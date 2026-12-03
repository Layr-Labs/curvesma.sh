# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v7)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `6139/50 = 122.78` (exact 50-digit ledger: `122.775732` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, **including explicit outer-loop dispatch, shell-disambiguated global flat-table addressing, in-kernel pre-overwrite 381-bit ring/tier verification, in-kernel rollback, and flush/escape wrappers**; `+0.004268` bits rounding headroom; full-run expected `124.128648`; literal pointwise 192-bit metered hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39112861 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00094864$ including Markov early-abort `0.00043507` & DP overflow `0.00051357`, under explicitly disclosed heuristics H1–H2).

## What Changed in v7 (Closing the Single v6 Pre-Overwrite Verification Finding)
- **In-Kernel Pre-Overwrite 381-Bit Ring & 12-Tier Verification (`L_rv_loop` + `L_tv_loop`):** In v6, `L_tier_upd` overwrote `tier_K0[ti]` and `tier_full[ti]` before returning `TIER_HIT` to the cold handler, so a 64-bit `K[0]` false positive landing on an overwrite step $s_{\text{det}} = P_k$ (e.g., $s_{\text{det}} = 16$) would see the overwritten `tier_full[0] == K` and falsely declare a cycle. In v7:
  1. `hex_step_glue_kernel` runs cold full 381-bit verification **strictly inside assembly before any state overwrite**: `L_rv_loop` verifies lags $1\dots\min(8, s_{\text{det}})$ against `ring16_full` before writing the current vertex and stores the verified lag at `out_ring_lag` (`[x0, #624]`); `L_tv_loop` verifies all 12 pre-overwrite entries of `tier_full[0..11]` **strictly before** `L_tier_upd` overwrites any tier slot.
  2. Hot-path overhead when no `K[0]` matches is only **`+4` Ir** (two `AND + CBZ` guards): hot-path worst case is **`583` Ir** (still strictly below **`590` Ir** charged!), while forced all-20-`K[0..4]`-collision deterministic worst case is **`1,058` Ir** (explicitly charged **`1,100` Ir** in `ir_normal_det_wc` and the 192-bit meter step charge `4,766` Ir, plus `ir_esc_wrap = 900` Ir including the full `510` Ir cold-verify worst-case delta — keeping **`6139/50 = 122.78`** unchanged with `+0.004268` bits headroom!).
  3. `experiment.py` adds direct ARM64 tests for 64-bit `K[0]` FP rejection and exact 381-bit matching on 8-ring `L=8`, the exact `s_det = P_0 = 16` Tier-0 overwrite boundary, and `T0`/`T2`/`T5`, PLUS an end-to-end **ARM64 `TIER_HIT` (`L_tv_loop`) + 1-revolution lazy scan + 736 B `mem`-backed `argmin K_ord` materialization + `cyclotomic_sqr_kernel` escape** on a genuine BLS12-381 cycle (`targeted_real_tier_1rev_escape`, verified bit-exact against `canon((v^*)^2)` and `ref_F1`).

## Package Files
- [submission.json](submission.json): Exact rational claim (`6139/50`) and bounded experiment specification.
- [proof.md](proof.md): Complete proof, global shell-disambiguated flat-table bijection, disjoint bit-slice specification, in-kernel pre-overwrite 381-bit ring/tier verification, unconditional sub-stochastic $Q$ domination theorem for true $F_1$, Weyl trace & Bernstein + Franel-EGF bounds, 12-tier geometric ladder theorem, explicit 4-term trail-timeout bound, literal 192-bit pointwise cap + Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture, exact 23-instruction outer walk loop listing, and audit of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.1 s`, `~64 MiB` RSS, every file `< 57 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
