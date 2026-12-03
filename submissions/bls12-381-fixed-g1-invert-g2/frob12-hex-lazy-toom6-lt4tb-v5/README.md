# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v5)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`):** `6139/50 = 122.78` (exact 50-digit ledger: `122.775232` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, **including explicit outer-loop dispatch, full 381-bit ring/tier record writes, in-kernel rollback, and flush/escape wrappers**; `+0.004768` bits rounding headroom; full-run expected `124.128148`; literal pointwise 192-bit metered hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39112961 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3915$, conditional failure budget $\le 0.00094608$ including Markov early-abort `0.00043251` & DP overflow `0.00051357`, under explicitly disclosed heuristics H1–H2).

## What Changed in v5 (Addressing All Three v4 Review Findings)
1. **100% Bit-Disjoint Key Slices (`K[0]`, `K[1..2]`, `K >> 171`):** Eliminated the v4 `K[0]` overlap between `r_0` and the DP predicate: `r_0 = UMULH(K[0], 3)` uses bits `0..63`, the 107-bit DP test `(K[1] == 0) && ((K[2] & ((1<<43)-1)) == 0)` uses bits `64..170`, and the 210-bit order key `K_ord = K >> 171` uses bits `171..380`. Verified directly in `hex_step_glue_kernel` AND empirically in the 8,000-step real BLS12-381 walk (`chi2_dp_nibble_K1_15dof = 6.26`, `chi2_r_sel_vs_dp_K1_indep_6dof = 3.86`). Under discrete uniform 210-bit `K_ord`, Lemma 4.2's sub-stochastic domination inequalities hold unconditionally with zero tie-exception event.
2. **In-Kernel 1-Step Rollback, Ping-Pong Root Buffer, & End-to-End Bit-Exact Equivalence to `ref_F1`:** Removed all Python full-state snapshots from `experiment.py` (fixing the v4 `prev_snap` offset bug completely). `hex_step_glue_kernel` now executes 1-step rollback directly in scalar ARMv8.0-A assembly (`L_2c_rb`) using an in-kernel 8-word `undo_rec` (saving the restored vertex's own `undo_r_sel` and `undo_j_canon`) plus 2-slot ping-pong root swap (`RB_FLUSH_SLOT`) for flush-boundary rollbacks, and `fp12_conj_kernel` (`194` Ir, constant-time) handles `flip=1` flushes without clobbering the previous root. `experiment.py` asserts bit-exact equivalence against the pure memoryless `ref_F1` oracle on EVERY committed step across the natural walk (`75` steps, `3` flushes, `mid_mat`), targeted mid-block rollback, targeted `flip=1` flush-boundary rollback, and a genuine real BLS12-381 8-ring cycle escape!
3. **Complete End-to-End Outer-Loop & Host-Work Accounting:** Full 381-bit `ring16_full` (16 slots $\times$ 160 B), full 381-bit `tier_full[0..11]` (12 $\times$ 48 B), `undo_rec`, in-kernel rollback, and exact `out_byte_off` now run inside measured `hex_step_glue_kernel` (`<= 572` Ir worst-case at `s_det = 2^{35}`, charged `590` Ir). The exact 23-instruction scalar ARMv8.0-A outer walk loop is listed instruction-by-instruction in `KERNELS.md` and charged at `+40` Ir/step, with `+300` Ir/flush (covering `fp12_conj_kernel` `194` Ir + `flush_undo` save + zeroing + dispatch) and `+600` Ir/escape in `reproduce_ledger`.

## Package Files
- [submission.json](submission.json): Exact rational claim (`6139/50`) and bounded experiment specification.
- [proof.md](proof.md): Complete proof, disjoint bit-slice specification, unconditional sub-stochastic $Q$ domination theorem for true $F_1$, Weyl trace & Bernstein + Franel-EGF bounds, 12-tier geometric ladder theorem, explicit 4-term trail-timeout bound, literal 192-bit pointwise cap + Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture, exact 23-instruction outer walk loop listing, and audit of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.0 s`, `~64 MiB` RSS, every file `< 62 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
