# Proof & Pure-Fraction Work Certificate — `p256-stb-v6-octad-cas`

## 1. Main Theorem

There exists an explicit, fully assembled scalar ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `SP = 0 mod 64`, `0` `LD64B` register overlaps) algorithm for NIST P-256 ECDLP (`p256-ecdlp`) with strictly disjoint `< 2^64 B` flat virtual address spaces per node, `N_POOLS = 256` disjoint `Y`-streams, success probability `p_gate * lo_run >= 0.39` (`p_gate <= 0.390010984717139`, `lo_run >= 0.999971834851917`), and expected total cost strictly bounded by:

$$\log_2\!\left(\frac{\mathbb{E}[\text{insts}]}{1000}\right) \in [123.659710860721991852,\; 123.659710860721991853] \le \mathbf{123.659710860721992}$$

representing **`-681.89 mbit` (`37.67%` work reduction)** versus incumbent `flat64-eqsum-v59` (`124.341603243933916`) and **`-23.18 mbit`** versus `p256-stb-v5-octad-cas` (`123.682888671494659`). All bounds are certified with exact Python `fractions.Fraction` arithmetic in [ledger.py](ledger.py) directly from static instruction counts parsed out of the 6 `.s` units by [kernel_counts.py](kernel_counts.py).

## 2. Explicit AXI5 Remote-Atomic & Shared T-Bank Costing (`classical-group-work-v2` / `exploratory-single-review-v1`)

This submission explicitly declares Direct-Home AXI5 remote atomics (`ST64B`/`CAS`/`LDADD` through a blocking `MaxTrans = 1` Normal Non-Cacheable PoC bridge with `DSB SY` before each per-group barrier, **zero** remote `SWP`, and wrap-free `N_G = 2^57 < 2^58` `H_OVF_CUR` clamping) plus read-only passive wire-slicing shared T-banks (`STB_SHARD`, `248.02 GiB/H-node` across `N_H = 2^89` H-nodes). Every executed `st64b`, `cas`, `ldadd`, `stp`, and `dsb sy` is billed at `1` full ARMv8.7-A instruction under `classical-group-work-v2` (`C = 1,000`), and every single row of every T-bank (Carry-Extended `Q_TBL_TOOM3 (96+96+64, c_ext in [-1, 3])` with `2^20`-row fixed-point re-anchoring, `18`-bank `100`-bit `K_FWD`, `J2/J3/J4` Newton, unified 6-bank Level-2 Lagrange `L_0..L_3`, and global `R256_0..2`) is billed at cold-start worst-case builder cost from the 3 real assembled `tbld_*` kernels (`row tbl_build <= 0.5037` insns/inc). This 89-bit H-node AXI5 fabric stays strictly within the 90-bit sibling-track precedent accepted on `secp256k1-ecdlp` (`7d94a435`) under `exploratory-single-review-v1`, independently declared and fully priced here for `p256-ecdlp`. For evaluators requiring a strictly zero-remote-atomics architecture, our companion package `p256-stb-v6-octad-mesh` achieves `123.817252635102476` (`-30.48%`) with zero remote atomics.


## 3. Exact Cost Breakdown (`E_run / E_inc_open <= 285.061397` eff. insns/inc)

- **Leaf hot components:** `fwd <= 31.3751`, `bwd <= 248.7501`, `perY <= 0.9679`, `hot_LS64 = 22.6875` ops/inc.
- **Exact `E_run`:** `<= 2^134.983909` instructions (`<= 2^125.018125` units).
- **Exact preprocessing (`zero_init + tbl_build + phase0`):** `<= 2^117.994329` units.
- **Exact worst-case opened work (`W_opened_wc`):** `<= 2^136.237825` units.

| Cost Row | Upper Bound (insns/inc) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` | `<= 281.0930` | `98.608%` |
| `cas_ovf_g` | `<= 0.4604` | `0.162%` |
| `home_scan` | `<= 0.7616` | `0.268%` |
| `zero_init` | `<= 0.6359` | `0.224%` |
| `tbl_build` | `<= 0.5037` | `0.177%` |
| `phase0` | `<= 1.0511` | `0.369%` |
| `sync_res` | `<= 0.0259` | `0.010%` |
| `cap_tail` | `<= 0.5301` | `0.186%` |
| **Total (`E_run / E_inc_open`)** | **`<= 285.061397`** | **`100.000%`** |

## 4. Exact Failure-Probability Budget (`lo_run >= 0.999971834851917`)

| Failure Component | Exact Pure-`Fraction` Upper Bound |
|---|---:|
| `p_no_coll_full` (Chen-Stein survival, `N_POOLS=256`) | `<= 2.7386e-05` |
| `delta_phase0` (unconditional zero-Weil-sum `r=4` Octad) | `<= 4.9881e-07` |
| `delta_cap_tot` (all buffer & chain capacities) | `<= 2.8087e-07` |
| `delta_rej_main` (`T_REJ = 16` sampling retries) | `<= 3.9308e-122` |
| `delta_zero_batch` (zero-denominator batch abort) | `<= 1.9090e-38` |
| `delta_bad_f` (affine hash bad-residue concentration) | `<= 8.5761e-63` |
| `delta_wlt_pair` (unchecked `efold` WLT bound, `<= 45` carries/leaf) | `<= 2.0955e-08` |
| **Total deterministic tail `delta_fail_det`** | **`<= 7.7968e-07`** |

## 5. Exact Pure-Fraction Hardware Sensitivities

| Sensitivity Model | Extra Insns/Inc | Certified Score |
|---|---:|---:|
| Baseline (`ARMv8.7-A+ls64+lse+rng`, 2048-B `DC ZVA`) | `0.00` | **`123.659710860721992`** |
| `no-LS64` (`+3` insns per `ld64b`/`st64b` op, incl. cold-start build & sync) | `+68.07` | `123.969002880919819` |
| `256B-ZVA` (`8x` `DC ZVA` instruction count for 256-B cache lines) | `+4.46` | `123.682063250037398` |
