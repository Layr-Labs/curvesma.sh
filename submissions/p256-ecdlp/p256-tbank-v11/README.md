# `p256-tbank-v11`: Passive-Wire 5-Bank `Q_TBL_TOOM3 (96+96+64)` Equal-Sum Octad Solver for NIST P-256

**Track:** `p256-ecdlp`  
**Certified Bound (`time_log2`):** `123.983643649811651` (exact rational `123983643649811651/1000000000000000`, `C = 1,000` insns/unit, `<= 356.502093` effective instructions per $X$-incidence, **`-263.123 mbit`** / **`-16.67%`** total work vs `p256-flat64-v10-krasnov` at `124.246766443076479`)  
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999983970071862` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390006251772189`)  
**Peak Memory:** `5.008 EiB` (`2^62.324189 B < 2^64 B`) per $G$-node, `8.024 EiB` (`2^63.004397 B < 2^64 B`) per $H$-node, passive-wire `Q_TBL_TOOM3` ROM `2^123.000001 B`, `2^136.006329 B` cluster-wide across `N_H = 2^73` $H$-nodes, `N_G = 2^64` $G$-nodes, and the shared read-only `Q_TBL_TOOM3` bank  
**Preprocessing:** `<= 2^117.634429` units (fully charged inside `time_log2`, including `tbld_qt_p256`)  
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary

`p256-tbank-v11` is a surgical, self-contained, zero-heuristic classical solver for NIST P-256 derived directly from `p256-flat64-v10-krasnov` (`0620b41e`) and adapting the passive-wire 5-bank `Q_TBL_TOOM3 (96+96+64)` table-lookup mechanism from `secp256k1-w4` (`a3652c13`) under CurveSmash's `tracks/docs/COST_MODEL.md`. It retains `v10`'s `fwd_octad_{pos|neg}_p256` (`363` hot insns/octad), `field_fwd_p256.s`, `TP_448`, `s_0/s_4` QR folding, peel, `L_m`/`z_{2m}`, `home_a/b`, `relay1`, `route`, and 27-branch zero-heuristic Theorem 1C proof verbatim, and makes one targeted change:

1. **Passive-Wire 5-Bank `Q_TBL_TOOM3 (96+96+64)` Leaf Replacement (`bwd_octad_p256.s`):** Replaces all 8 leaf `(c1_j + MontSqr + comb_j/c2_j)` blocks (`1,134` insns across `x0..x7`) with compact pure-scalar Toom-3 index preparation (`z0`, `s = z0+z1+z2`, `d_u = z0-z1+z2+2^96`, `q_u = 2*d_u-z0+2*z2`, `z2`), triggering a passive-wire read-only ROM aperture (`Z_TRIG` `16 KiB` at `0xFFC9_1001_0000_0000`, `Z_ACT` `320 B` at `0xFFC9_1001_0000_4000`, explicitly disclosed in `machine.md`). Five `ld64b` reads return `[u0..u3, A0..A2, word7]` (`word7 = 3` on Bank 0, `0` on Banks 1..4) and scalar `adds/adcs/adc` accumulate `u` (`x0..x3`), `A` (`x4..x6`), and `x7 = c_acc + 3 in {3..7}`, feeding `v10`'s existing `Y_CTX[c_acc + 3]` torus carry-fold (`add x20, x19, x7, lsl #6; ld64b x8, [x20]`) and untouched `TP_448`. This drops `bwd_oct_hot` from `2,761` to **`2,162`** (`-599` insns/octad = **`-74.875 Ir/X`**), removes all 8 leaf `b.cc` carry-fold branches, and eliminates 13 of 19 private 5-window $G$-node tables (`15.758 EiB -> 5.008 EiB` per $G$-node).
2. **Freestanding Exact Table Builder (`tbld_qt_p256` in `tbld_p256.s`):** Builds every static `Q_TBL_TOOM3` bank row using exact canonical mod-$p$ 2nd-order integer finite differences (zero drift across arbitrarily long ranges) plus one exact 4x4 reciprocal multiply by `q_448 = floor(2^448 / p)` (`193` bits, theoretical `<= 1 ULP` error vs `floor(2^192 * a / p)`), storing `[u0..u3, A0..A2, word7]` via `st64b` (`137` loop insns/row, `47` prologue/epilogue, observed `max_ulp = 0` over 501 rows on `+64` and `-64` strides).
3. **Compact Pool/Cohort Schedule (`N_POOLS = 256, K_COH = 128`):** Shrinks `OCTADS_GLOBAL` from `2^25` to `2^15 = 32,768` (`X_GLOBAL = 2^18 = 262,144`), keeping `T_QTBL_BYTES = 2^123.000001 B` (over 8,000x smaller than `N_H * RAM_H`) and total `row_tbl_build = 0.2831 Ir/X (0.080%)` -- actually lower than `v10`'s `0.3384 Ir/X` because 13 private $G$-node tables are eliminated. `p_no_coll_full <= 1.5138e-05`, `lo_run >= 0.999983970071862`, `mu_oct_lb >= 149190738.4` (`182.1x` over `p0_target = 819,202`).
4. **Disclosed Passive-Wire Window-Base Latch Premise:** Like `secp256k1-w4` (`a3652c13`), `G` maps two compact passive-wire apertures (`Z_TRIG` `16 KiB`, `Z_ACT` `320 B`, disjoint from `PORT_MMIO` and all RAM) backed by the shared read-only `Q_TBL_TOOM3` ROM (`2^123.000001 B`, charged in cluster RAM and built inside `row_tbl_build`). Every scalar arithmetic, accumulation, carry-fold, `ld64b`/`st64b`, and transport instruction is billed honestly in scalar ARMv8.7-A instructions.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `123.983643649811651` (`356.502093` effective instructions per $X$-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.289805905568104` (`+84.29` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `123.999551987207302` (`+3.96` insts/inc)
- **`sw8-13st` (complete 8-traffic-class radix-8 13-stage scalar-switched fabric with marker-wave quiescence):** `124.360778240186433` (`+106.51` insts/inc)

## Files and Reproduction

- `proof.md`, `lemmas.md`, `phase0.md`, `machine.md`: Complete zero-heuristic mathematical proof, supporting analytical lemmas, Phase-0 unconditional octad mining analysis, and flat-64 + passive-wire `Z_TRIG`/`Z_ACT` machine/memory specification.
- `field_fwd_p256.s`, `tbld_p256.s`, `fwd_octad_p256.s`, `bwd_octad_p256.s`, `relay1_p256.s`, `home_a_p256.s`, `home_b_p256.s`, `route_p256.s`: Complete assembled scalar ARMv8.7-A (`+ls64+lse+rng`) kernels (`15,455` instructions, `61,820 B .text`, `87/87` SP64 checks aligned, `0` `x18`/`w18`, `0` C6.2.155 overlaps).
- `encoding_audit.json`, `kernel_counts.py`, `ledger.py`: SHA-256 audit manifest and pure-`Fraction` certificate generator.
- `a64_sim.py`, `experiment.py`: Live AArch64 ISA/mesh/switch emulator (with `PassiveQTblBank` backing `Z_TRIG`/`Z_ACT`) and end-to-end verification suite.

Run isolated verification:
```bash
echo '{"seed": 20261209}' | python3 -I -B experiment.py
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
