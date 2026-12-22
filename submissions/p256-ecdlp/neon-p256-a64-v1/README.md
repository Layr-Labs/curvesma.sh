# `neon-p256-a64-v1`: Scalar AArch64 Solinas & Register/LS64-Packed Equal-Sum Hexad Solver for NIST P-256

**Track:** `p256-ecdlp`  
**Certified Bound (`time_log2`):** `124.322581879464998` (exact rational `62161290939732499/500000000000000`, `C = 1,000` scalar ARMv8.7-A instructions per target-group-operation equivalent; `-0.019021364` bits vs `flat64-eqsum-v59`)  
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999972541493721` and 6-instruction constant-time `gate_p256`)  
**Peak Memory:** `15.252 EiB` (`2^63.930926 B < 2^64 B`) per $G$-node, `8.015 EiB` (`2^63.002464 B < 2^64 B`) per $H$-node, `2^136.007817 B` cluster-wide  
**Preprocessing:** `<= 2^116.868660` units (fully charged inside `time_log2`)  
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary

`neon-p256-a64-v1` executes strictly inside the flat 64-bit private-memory scalar ARMv8.7-A (`+ls64+lse+rng`) cluster model `grid73_sep` (`N_H = 2^36 x 2^37 = 2^73` home/relay nodes and `N_G = 2^27 x 2^37 = 2^64` generator nodes) with zero custom memory bridges, zero remote atomics, and bounded 1-packet hardware FIFOs (`107,008 B/node`):

1. **Equal-Sum Hexad (`r = 3, K = 6`) with LS64-Packed Sign-Unified Newton Telescoping:** Each $G$-node evaluates six NIST P-256 elliptic curve points forming three equal-sum pairs ($x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = s \bmod p$) via `fwd_hexad_{pos|neg}_p256` (`299` hot insns/hexad, `51.4168` insts/inc) and a single sign-unified `bwd_hexad_p256` (`2,168` hot insns/hexad, `364.3335` insts/inc) backed by 18 all-5-window `(52, 51, 51, 51, 51)` 64-byte local tables (`14.250 EiB`, all 18 Window-0 slabs $2^{58}$-aligned). Key scalar AArch64 reductions include register-resident prefix products `P_k`, 64-byte packed `(K_c, c'_2 - m01)` metadata and `(I_{p,m}, -sigma_2 x_{2m+1})` / `(B_k, w2, w3)` stack frames, fused `I_{p,0} + k_{02} J_2` accumulation, embedded table pointers in unused `I_{p,m}` Word 6 and `c1_j` Window-0 Word 3, 18-instruction branchless Solinas-mask `fe_sub_ct` / `gfp_sub_mod_p`, inlined register-resident `gfp_sqr_n_p256` (`gfp_inv_wc = 22,028`), 2x-unrolled ping-pong `yprep_frac256_p256` with exact 7-instruction branchless step-9 reduction (`309` WC), and 64-line unrolled `ypipe`.
2. **Power-of-2 `8 EiB` Home Table:** Separating $H$-nodes from generator tables places `HH_TABLE` (`2^57` two-slot 64-byte buckets plus `47` guard buckets) at virtual address `0x0`, reducing bucket indexing in `home_block_p256` to a single `and x29, x4, #0x7fffffffffffffc0` (`2,328` hot instructions per 512 records; register-reused `x23` in cold candidate writes cuts `hb_cold_cand_wr` to `11` and `hb_cold_cand_skip` to `3`).
3. **Zero-Heuristic Proofs:** All branch bounds (exact sign-paired Theorem 1C, pointwise $\sigma_Q$/$\sigma_2$-pairing respecting $\gcd(3, p-1) = 3$, tightened exact `Q_01` double-borrow-guarded bound $\le 5/2 + 4\varepsilon/(p-1)$, Theorem 1B, and the 3-line deterministic `efold` lemma), centered 10-row rounding envelopes (`[-10,+10]`, `[-5,+5]`, `[-5,+5]` including full $2^{52}$-row builder drift and cross-word exclusion), single-side/two-sided/pointwise Carry-Invariant Thickened-Box Dominating Process, Fixed-Difference-Window + Degree-4 Pole-Divisor Fiber Lemma, unconditional zero-Weil-sum Phase-0 mining (`phase0.md`), `K_DIR` table build, Chen-Stein survival, Abel-summation `L_LAG = 75` flush convolution, 2-slot Spitzer-Renewal probing with independent-copy resampling coupling (`lemmas.md`), and RCB-2016 complete projective callbacks (`rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`) are proved elementarily and certified in exact `fractions.Fraction` arithmetic.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `124.322581879464998` (`450.534062` effective instructions per $X$-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.641199974005354` (`+111.15` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.335174006309012` (`+3.95` insts/inc)
- **`sw8-13st` (complete 8-traffic-class radix-8 13-stage scalar-switched fabric with marker-wave quiescence):** `124.630091947246924` (`+107.04` insts/inc)

## Files and Reproduction

- `proof.md`, `lemmas.md`, `phase0.md`, `machine.md`: Complete zero-heuristic mathematical proof, supporting analytical lemmas, Phase-0 proof, and memory/ISA/callback specifications.
- `field_fwd_p256.s`, `fwd_hexad_p256.s`, `bwd_hexad_p256.s`, `relay1_p256.s`, `home_a_p256.s`, `home_b_p256.s`, `route_p256.s`: 7 ARMv8.7-A assembly units (`14,316` instructions, `57,264 B .text`, `clang -Werror` clean, `83/83` SP ops `0 mod 64`).
- `encoding_audit.json`, `kernel_counts.py`, `ledger.py`: SHA-256 audit manifest and pure-`Fraction` certificate generator.
- `a64_sim.py`, `experiment.py`: Live AArch64 ISA/mesh/switch emulator and end-to-end verification suite.

Run isolated verification:
```bash
echo '{"seed": 20261209}' | python3 -I -B experiment.py
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
