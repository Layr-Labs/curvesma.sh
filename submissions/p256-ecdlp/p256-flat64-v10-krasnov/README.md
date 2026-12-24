# `p256-flat64-v10-krasnov`: Packed-5W Register-Resident Private Flat-64 Equal-Sum Octad Solver for NIST P-256

**Track:** `p256-ecdlp`  
**Certified Bound (`time_log2`):** `124.246766443076479` (exact rational `124246766443076479/1000000000000000`, `C = 1,000` insns/unit, `<= 428.220867` effective instructions per $X$-incidence)  
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999983504170257` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390006433479726`)  
**Peak Memory:** `15.758 EiB` (`2^63.977998 B < 2^64 B`) per $G$-node, `8.024 EiB` (`2^63.004397 B < 2^64 B`) per $H$-node, `2^136.009919 B` cluster-wide across `N_H = 2^73` $H$-nodes and `N_G = 2^64` $G$-nodes  
**Preprocessing:** `<= 2^117.680186` units (fully charged inside `time_log2`)  
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary

`p256-flat64-v10-krasnov` is a self-contained, zero-heuristic classical solver for NIST P-256 on the strictly private flat-64 `grid73_sep` Equal-Sum Octad architecture (`< 2^64 B` per-node RAM, zero remote atomics, zero `>64-bit` lookup accelerators, zero 6-window tables), assembling 8 ARMv8.7-A units (`15,866` instructions, `63,464 B .text`, `fwd_oct_hot = 363`, `bwd_oct_hot = 2,761`, `<= 428.220867` effective instructions per $X$-incidence):

1. **Half-Row Interleaved 5-Window Packing (`c1_0+Q_23`, `c1_1+I_01`, `c1_2+I_23`):** Packs the three 256-bit mod-$p$ linear tables (`Q_23`, `I_01`, `I_23`) directly into the `[32..63]` half-rows of `c1_0`, `c1_1`, and `c1_2` via the 64-unrolled Dirichlet-stride builder `tbld_c1_modp_p256` (`tbld_p256.s`), eliminating all 6-window tables and certifying `p_efold_5w_modp <= 6*eps/(p-1)`.
2. **Zero-`x18` Full Register Permutation in `fwd_octad_{pos|neg}_p256` (`363` hot insns/octad):** Eliminates all `x18`/`w18` references and all `ld64b x12` windows across all 8 units (no `ld64b`/`st64b` window ever crosses `x18`; `field_fwd`, `fwd_octad`, and `bwd_octad` use strictly `{x0, x8, x20}`), remaps masks to `x16/x17`, node pointer to `x19`, table base to `x30`, `V` to `x20..x23`, and `q01/pa` to `x24..x27` for a third legal `ld64b` window.
3. **Register-Resident `P_{A,prev}, P_{B,prev}` Across `B_prev` `MontRed` (Zero `x18`):** Remaps Krasnov `MontRed` scratch registers onto dead non-`x18` GPRs (`x4..x7, x16, x17, x29, x30`), keeping `P_{A,prev}/P_{B,prev}` live in `x0..x3` across `B_prev` reduction in `bwd_octad_p256.s`.
4. **Exact Zero-Heuristic Outer-Expectation Theorem 1C on `I_01, I_23, I_{p,0}, I_{p,2}`:** Uses the exact uniformity of $s_0$ over $(M, \sigma_0)$ (and $s_4$ over $(M, \sigma_4)$) at fixed $(r_A, r_B, \lambda_p)$ followed by outer sign-pairing over $r_A \mapsto -r_A$, $r_B \mapsto -r_B$, and $\lambda_p \mapsto -\lambda_p$ to certify `<= 1/4 + 16*eps/r` carry rates on all four chain-peel `MontMul`s with zero $\lambda_p$-cancellation.
5. **Dual Pre-Sliced `L01` & `L23` Pointers Inside 512-Byte `Y_CTX`:** `yprep_octad_p256` packs both `L01[0..4]` (`[56..95]`) and `L23[0..4]` (`[96..127, 216]`) into free words of `Y_CTX` (zero extra `PORT_YPIPE` traffic), loaded pairwise via `ldp/ldp/ldr` into `x20, x21` in `bwd_octad_p256.s`.
6. **Register-Resident `I_{p,1}, I_{p,3}` Across `(L_0, L_1)` / `(L_2, L_3)`:** Routes `I_01/I_23` into `x16, x17, x29, x30` and keeps `I_{p,1}/I_{p,3}` live in `x22, x23, x26, x27` across the paired `L` lookups by processing Pairs 1 and 3 first.
7. **Word-7 `next_c1_ptrs` Chaining + 2D Carry-Fold Table (`2,761` hot insns/octad, `450` `ls64`):** Stores `&G_CTX.c1_{odd}_ptrs` in Word 7 (`[56..63]`, `x7`) of `c2_0, comb_2, c2_4, comb_6` Win-4 slabs, preserves `x7` across `TP_448` (zero `x18`) and flushes (`st64b x0`), and fuses each pair `(c_a, c_b)` of `L01`/`L23` carry-fold loads into one 64-byte `ld64b x0, [x16]` from a 40-line 2D table at `meta_bwd = meta_fwd + 512` (row `c_a + 8*c_b` for `0 <= c_a, c_b <= 4`, plus row `5` at `meta_bwd + 320` = `meta_fwd + 832` holding `(5 * EPS) % P` for the 5-carry `I_{p,1}`/`I_{p,3}` fold; `c1/cb` shifted to `meta_fwd + 3072/+3584`, `k0/k2` in unused line 38 at `meta_fwd + 2944/+2976`), saving 2 hot insns and 2 `ld64b` per octad with `B_Y = 262,144`.
8. **Exact Global Schedule & Anti-Snipe Gate:** `K_COH = 8,192`, `N_POOLS = 4,096`, `G_GRP = 119,500`, `SEGS_PER_GRP = 1,920,000`, `L_LAG = 25`, `P0_CHAINS_PER_H = 9,175,040`, with exact 128-bit ceil `K_gate` and `9.3e-16`-bit rounding reserve.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `124.246766443076479` (`428.220867` effective instructions per $X$-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.555833902102269` (`+102.31` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.260034750061219` (`+3.96` insts/inc)
- **`sw8-13st` (complete 8-traffic-class radix-8 13-stage scalar-switched fabric with marker-wave quiescence):** `124.567222194480554` (`+106.51` insts/inc)

## Files and Reproduction

- `proof.md`, `lemmas.md`, `phase0.md`, `machine.md`: Complete zero-heuristic mathematical proof, supporting analytical lemmas, Phase-0 unconditional octad mining analysis, and flat-64 machine/memory specification.
- `field_fwd_p256.s`, `tbld_p256.s`, `fwd_octad_p256.s`, `bwd_octad_p256.s`, `relay1_p256.s`, `home_a_p256.s`, `home_b_p256.s`, `route_p256.s`: Complete assembled scalar ARMv8.7-A (`+ls64+lse+rng`) kernels (`15,866` instructions, `63,464 B .text`).
- `encoding_audit.json`, `kernel_counts.py`, `ledger.py`: SHA-256 audit manifest and pure-`Fraction` certificate generator.
- `a64_sim.py`, `experiment.py`: Live AArch64 ISA/mesh/switch emulator and end-to-end verification suite.

Run isolated verification:
```bash
echo '{"seed": 20261209}' | python3 -I -B experiment.py
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
