# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v6)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `6139/50 = 122.78` (exact 50-digit ledger: `122.775232` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, **including explicit outer-loop dispatch, shell-disambiguated global flat-table addressing, full 381-bit ring/tier record writes, in-kernel rollback, and flush/escape wrappers**; `+0.004768` bits rounding headroom; full-run expected `124.128148`; literal pointwise 192-bit metered hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39112961 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00094608$ including Markov early-abort `0.00043251` & DP overflow `0.00051357`, under explicitly disclosed heuristics H1–H2).

## What Changed in v6 (Closing the Single v5 Table-Addressing Finding)
- **Shell-Disambiguated Global Flat-Table Addressing (`ShellByteOff[L]`):** In v5, `hex_step_glue_kernel` computed `out_byte_off = out_rank * 672` without adding the cumulative byte offset of shell $L \in \{1..12\}$, causing distinct shells with the same local `out_rank` (such as `L=1, rank=0` and `L=2, rank=0`) to alias in the flat lazy table. In v6:
  1. A 14-entry (`112` B) table `ShellByteOff[0..13]` at `tbl_ptr + 34528` stores `ShellByteOff[L] = sum_{m=1}^{L-1} (W[6][m] // 2) * 672` for $L \in \{1..12\}$ (`0` for $L \in \{0, 13\}$), satisfying `ShellByteOff[12] + (W[6][12] // 2) * 672 == 1,022,922,810 * 672 == 687,404,128,320` B.
  2. `hex_step_glue_kernel` (`+7` Ir at `L_hex_done`) loads `L = total_norm` and adds `ShellByteOff[L]` to `out_rank * stride`, producing the globally unique flat-table byte offset `out_byte_off` directly in `[x0, #616]`. Absolute worst-case `hex_step_glue_kernel` Ir is now **`579` Ir**, still strictly below our **`590` Ir** ledger charge (`+11` Ir headroom; zero change to the 23-instruction outer loop, storage, or `6139/50 = 122.78` ledger).
  3. `experiment.py` verifies global cross-shell injectivity across all `29,070` canonical states of shells $L=1..4$, runs an explicit ARM64 cross-shell `rank=0` fetch test on `[(0,0)]*5+[(1,0)]` (`L=1, off=0`) vs `[(0,0)]*5+[(2,0)]` (`L=2, off=12,096`) populated simultaneously in `mem`, and routes **every** emulated walk lookup in `run_arm64_walk` directly through write-once production addresses `lazy_tbl_base + out_byte_off` and `flush_tbl_base + out_byte_off` (`production_table_addressing_exact: true`).

## Package Files
- [submission.json](submission.json): Exact rational claim (`6139/50`) and bounded experiment specification.
- [proof.md](proof.md): Complete proof, global shell-disambiguated flat-table bijection, disjoint bit-slice specification, unconditional sub-stochastic $Q$ domination theorem for true $F_1$, Weyl trace & Bernstein + Franel-EGF bounds, 12-tier geometric ladder theorem, explicit 4-term trail-timeout bound, literal 192-bit pointwise cap + Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture, exact 23-instruction outer walk loop listing, and audit of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~6.9 s`, `~64 MiB` RSS, every file `< 60 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
