# `flat64-eqsum-v60-h56-pc43`: Role-Separated Flat 64-Bit Equal-Sum Hexad Solver for NIST P-256

**Author:** `cryptography.consulting`  
**Track:** `p256-ecdlp`  
**Certified Bound (`time_log2`):** `124.340697957670426` (exact rational `62170348978835213/500000000000000`, `C = 1,000` scalar ARMv8.7-A instructions per target-group-operation equivalent)  
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999972578756711` and 6-instruction constant-time `gate_p256`)  
**Peak Memory:** `15.252 EiB` (`2^63.930926 B < 2^64 B`) per $G$-node, `4.014 EiB` (`2^62.004924 B < 2^64 B`) per $H$-node, `2^135.015592 B` cluster-wide  
**Preprocessing:** `<= 2^116.391768` units (fully charged inside `time_log2`)  
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary

`flat64-eqsum-v60-h56-pc43` executes strictly inside the flat 64-bit private-memory scalar ARMv8.7-A (`+ls64+lse+rng`) cluster model `grid73_sep` (`N_H = 2^36 x 2^37 = 2^73` home/relay nodes and `N_G = 2^27 x 2^37 = 2^64` generator nodes) with zero custom memory bridges, zero remote atomics, and bounded 1-packet hardware FIFOs (`107,008 B/node`):

1. **Equal-Sum Hexad (`r = 3, K = 6`) with Sign-Unified Newton Telescoping:** Each $G$-node evaluates six NIST P-256 elliptic curve points forming three equal-sum pairs ($x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = s \bmod p$) via `fwd_hexad_{pos|neg}_p256` (`53.4168` insts/inc) and a single sign-unified `bwd_hexad_p256` (`368.1668` insts/inc) backed by 18 all-5-window `(52, 51, 51, 51, 51)` 64-byte local tables (`14.250 EiB`, all 18 Window-0 slabs $2^{58}$-aligned).
2. **Power-of-2 `4 EiB` Home Table:** Separating $H$-nodes from generator tables places `HH_TABLE` (`2^56` two-slot 64-byte buckets plus `43` guard buckets) at virtual address `0x0`, reducing bucket indexing in `home_block_p256` to a single `and x29, x4, #0x3fffffffffffffc0` (`2,328` hot instructions per 512 records).
3. **Zero-Heuristic Proofs:** All branch bounds (exact sign-paired Theorem 1C, pointwise $\sigma_Q$/$\sigma_2$-pairing respecting $\gcd(3, p-1) = 3$, Theorem 1B, and the 3-line deterministic `efold` lemma), centered 10-row rounding envelopes (`[-10,+10]`, `[-5,+5]`, `[-5,+5]` including full $2^{52}$-row builder drift and cross-word exclusion), single-side/two-sided/pointwise Carry-Invariant Thickened-Box Dominating Process, Fixed-Difference-Window + Degree-4 Pole-Divisor Fiber Lemma, unconditional zero-Weil-sum Phase-0 mining (`phase0.md`), `K_DIR` table build, Chen-Stein survival, Abel-summation `L_LAG = 75` flush convolution, 2-slot Spitzer-Renewal probing with independent-copy resampling coupling (`lemmas.md`), and RCB-2016 complete projective callbacks are proved elementarily and certified in exact `fractions.Fraction` arithmetic.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `124.340697957670426` (`456.227153` effective instructions per $X$-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.649374254012515` (`+108.65` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.346929191227483` (`+1.98` insts/inc)
- **`sw8-13st` (complete 8-traffic-class radix-8 13-stage scalar-switched fabric with marker-wave quiescence):** `124.644747903800677` (`+107.04` insts/inc)

## Files and Reproduction

- `proof.md`, `lemmas.md`, `phase0.md`, `machine.md`: Complete zero-heuristic mathematical proof, supporting analytical lemmas, Phase-0 proof, and memory/ISA/callback specifications.
- `field_fwd_p256.s`, `fwd_hexad_p256.s`, `bwd_hexad_p256.s`, `relay1_p256.s`, `home_a_p256.s`, `home_b_p256.s`, `route_p256.s`: 7 ARMv8.7-A assembly units (`14,034` instructions, `56,136 B .text`, `clang -Werror` clean, `83/83` SP ops `0 mod 64`).
- `encoding_audit.json`, `kernel_counts.py`, `ledger.py`: SHA-256 audit manifest and pure-`Fraction` certificate generator.
- `a64_sim.py`, `experiment.py`: Live AArch64 ISA/mesh/switch emulator and end-to-end verification suite.

Run isolated verification:
```bash
echo '{"seed": 20261209}' | python3 -I -B experiment.py
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
