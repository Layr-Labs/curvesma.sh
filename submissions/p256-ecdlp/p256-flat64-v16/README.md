# `p256-flat64-v16`: Packed-5W Register-Resident Private Flat-64 Equal-Sum Octad Solver for NIST P-256

**Track:** `p256-ecdlp`  
**Certified Bound (`time_log2`):** `124.243048307654151` (exact rational `124243048307654151/1000000000000000`, `C = 1,000` insns/unit, `<= 427.137579` effective instructions per $X$-incidence)  
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999983540789357` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390006419197806`)  
**Peak Memory:** `15.758 EiB` (`2^63.978001 B < 2^64 B`) per $G$-node, `8.024 EiB` (`2^63.004397 B < 2^64 B`) per $H$-node, `2^136.007161 B` cluster-wide across `N_H = 2^73` $H$-nodes and `N_G = 2^63` $G$-nodes  
**Preprocessing:** `<= 2^117.500876` units (fully charged inside `time_log2`)  
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary

`p256-flat64-v16` is a self-contained, zero-heuristic classical solver for NIST P-256 on the strictly private flat-64 `grid73_sep` Equal-Sum Octad architecture (`< 2^64 B` per-node RAM, zero remote atomics, zero `>64-bit` lookup accelerators, zero 6-window tables), assembling 8 ARMv8.7-A units (`15,867` instructions, `63,468 B .text`, `fwd_oct_hot = 362`, `bwd_oct_hot = 2,755`, `<= 427.137579` effective instructions per $X$-incidence):

1. **Half-Row Interleaved 5-Window Packing (`c1_0+Q_23`, `c1_1+I_01`, `c1_2+I_23`):** Packs the three 256-bit mod-$p$ linear tables (`Q_23`, `I_01`, `I_23`) directly into the `[32..63]` half-rows of `c1_0`, `c1_1`, and `c1_2` via the 64-unrolled Dirichlet-stride builder `tbld_c1_modp_p256` (`tbld_p256.s`), eliminating all 6-window tables and certifying `p_efold_5w_modp <= 6*eps/(p-1)`.
2. **Zero-`x18` Full Register Permutation + Prologue `[sp, #0]` Hoist in `fwd_octad_{pos|neg}_p256` (`362` hot insns/octad):** Eliminates all `x18`/`w18` references and all `ld64b x12` windows across all 8 units (no `ld64b`/`st64b` window ever crosses `x18`; `field_fwd`, `fwd_octad`, and `bwd_octad` use strictly `{x0, x8, x20}`), and hoists `[c'_1 - m_01, c'_3 - m_01]` into the unused `[sp, #0..63]` stack line once in the prologue so `L_fop_loop`/`L_fon_loop` reads `ld64b x0, [sp]` without per-iteration `sub x12, x30, #128` (`-1` hot insn/octad).
3. **Register-Resident `P_{A,prev}, P_{B,prev}` Across `B_prev` `MontRed` (Zero `x18`):** Remaps Krasnov `MontRed` scratch registers onto dead non-`x18` GPRs (`x4..x7, x16, x17, x29, x30`), keeping `P_{A,prev}/P_{B,prev}` live in `x0..x3` across `B_prev` reduction in `bwd_octad_p256.s`.
4. **Exact Zero-Heuristic Outer-Expectation Theorem 1C on `I_01, I_23, I_{p,0}, I_{p,2}`:** Uses the exact uniformity of $s_0$ over $(M, \sigma_0)$ (and $s_4$ over $(M, \sigma_4)$) at fixed $(r_A, r_B, \lambda_p)$ followed by outer sign-pairing over $r_A \mapsto -r_A$, $r_B \mapsto -r_B$, and $\lambda_p \mapsto -\lambda_p$ to certify `<= 1/4 + 16*eps/r` carry rates on all four chain-peel `MontMul`s with zero $\lambda_p$-cancellation.
5. **Dual Pre-Sliced `L01` & `L23` Pointers Inside 512-Byte `Y_CTX`:** `yprep_octad_p256` packs both `L01[0..4]` (`[56..95]`) and `L23[0..4]` (`[96..127, 216]`) into free words of `Y_CTX` (zero extra `PORT_YPIPE` traffic), loaded pairwise via `ldp/ldp/ldr` into `x20, x21` in `bwd_octad_p256.s`.
6. **Register-Resident `I_{p,1}, I_{p,3}` Across `(L_0, L_1)` / `(L_2, L_3)`:** Routes `I_01/I_23` into `x16, x17, x29, x30` and keeps `I_{p,1}/I_{p,3}` live in `x22, x23, x26, x27` across the paired `L` lookups by processing Pairs 1 and 3 first.
7. **Batch `w2/w3` Recurrence + `st64b x20, [sp]` Tail Writeback + 6-Leaf Word-7 `next_c1_ptrs` Chaining + 2D Carry-Fold Table (`2,755` hot insns/octad):** Computes `w2 = w2_g | w2_y` and initial `w3 = w3_g | w3_y` once in the `bwd_octad_p256` prologue, removes all 5 per-`Y` `w2/w3` merge instructions at `L_bo_y_loop`, and updates `w3 -= 16`, `pbuf -= 192`, `cnt -= 1` via a single `st64b x20, [sp]` (`-4` hot insns/octad). Extends Word-7 `next_c1_ptrs` chaining (`ld64b x8, [x7]`) to 6 of 8 leaves (`c2_0->c1_1`, `comb_2->c1_3`, `comb_3->c1_0`, `c2_4->c1_5`, `comb_6->c1_7`, `comb_7->c1_4`) by preserving `x7` across `x3`/`x7` `TP_448` (`add x20, x19, x13, lsl #6`) and `z_0`/`z_4` `MontMul` (swapping `x7 -> x27`, `-2` hot insns/octad, zero `LD64B` overlaps), alongside the 40-line 2D carry-fold table at `meta_bwd = meta_fwd + 512` and `B_Y = 16,777,216`.
8. **Halved `G`-Grid (`N_G = 2^63`) & Tightened Phase-0 Holder Partition:** Sets `G_ROWS = 2^28`, `SEGS_PER_GRP = 3,840,000` (keeping `G_ROWS * SEGS_PER_GRP`, `S_MAX`, `L_LAG = 25`, and 39-bit `seg_idx` invariant while doubling `mu_fl_1 >= 3,614.236` and halving `tbl_build` to `<= 0.1692` insns/inc), together with `P0_K_BLOCKS = 16,384`, `P0_BATCH = 4,096`, `P0_CHAINS_PER_H = 8,634,368` (`mu_oct_lb >= 142.87M`, `4.16x` margin, `phase0 <= 0.8217` insns/inc), `K_COH = 8,192`, `N_POOLS = 4,096`, `G_GRP = 119,500`, and exact 128-bit ceil `K_gate`.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `124.243048307654151` (`427.137579` effective instructions per $X$-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.553764038547709` (`+102.63` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.256413551408781` (`+3.96` insts/inc)
- **`sw8-13st` (complete 8-traffic-class radix-8 13-stage scalar-switched fabric with marker-wave quiescence):** `124.564919411715773` (`+106.74` insts/inc)

## Files and Reproduction

- `proof.md`, `lemmas.md`, `phase0.md`, `machine.md`: Complete zero-heuristic mathematical proof, supporting analytical lemmas, Phase-0 unconditional octad mining analysis, and flat-64 machine/memory specification.
- `field_fwd_p256.s`, `tbld_p256.s`, `fwd_octad_p256.s`, `bwd_octad_p256.s`, `relay1_p256.s`, `home_a_p256.s`, `home_b_p256.s`, `route_p256.s`: Complete assembled scalar ARMv8.7-A (`+ls64+lse+rng`) kernels (`15,867` instructions, `63,468 B .text`).
- `encoding_audit.json`, `kernel_counts.py`, `ledger.py`: SHA-256 audit manifest and pure-`Fraction` certificate generator.
- `a64_sim.py`, `experiment.py`: Live AArch64 ISA/mesh/switch emulator and end-to-end verification suite.

Run isolated verification:
```bash
echo '{"seed": 20261209}' | python3 -I -B experiment.py
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
