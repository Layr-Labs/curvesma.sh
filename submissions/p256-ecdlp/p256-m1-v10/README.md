# `p256-m1-v10`: STRICT Legal Model M1 Private Flat-64 Krasnov + 36-Insn `TP_448` + Exact `b.cc` QR-Fold `MontSqr` + Optimal-Bias `f448` + Zero-Insn `d0` Repositioning `G=(21,14,15)` Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.203937983786914` (exact reduced rational `62101968991893457/500000000000000`, `C = 1,000` insns/unit, `<= 415.487541` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999942787117851` and 6-instruction constant-time `gate_p256` opening with `0.390022314300703 <= p_gate <= 0.390022314300704`)
**Peak Memory (STRICT Model M1):** `15.231 EiB` (`2^63.928935 B < 2^64 B`) per G-node, `8.024 EiB` (`2^63.004397 B < 2^64 B`) per H-node, `2^136.004731 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.266008` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, 7 kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-m1-v10` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 16 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`39,346` instructions, `157,384 B .text`, `91/91` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **`umulh`-Init 36-Insn `TP_448` + Exact `b.cc` QR-Fold `MontSqr mod p` + `L23` `ldp` (`bwd_a..f_p256.s`, `2696.3333` hot insns/octad):** Across all 6 unrolled iterations: (a) on all 6 Toom-6 leaves, `umulh x8/9/10` initializes the accumulators directly and absorbs `hi(k*f0), hi(k*f1) in [0, 9]` into `G1/G2` (`36` insns/leaf); (b) on both QR-fold leaves (`j in {0, 4}`), exact `b.cc` subtraction of `P` keeps `red < 2^256` with `k == 0` identically using 5 standard windows only (`33`-insn `TP_448`, certified via a 3-line elementary quadratic Gauss-sum 1D-DFT bound `p_qr_sqr_c1 <= 1/3 + 2^-20`, zero Weil sums); (c) `L23` loads `U_ptrs[3..4]` via a single `ldp x21, x20, [x19, #88]`.
2. **Optimal-Bias `f448` (`alpha = 13/16` in `yprep_octad_p256`, `field_fwd_p256.s`) + Zero-Insn `d0` Bit-Repositioning `G = (21, 14, 15)` (`home_b_p256.s`):** Rounding `f448 = floor((2y << 448)/p + 13/16)` centers `e_{B,0} in (-8.9375, +9.0625)`, tightening Word-0 error to `[-15, +15]` (`BAD0 = 30`, Stage-2 `add x17,x17,#30; cmp x17,#60` at all 8 sites) and Word-1/2 error to `[-19, +19]` (`BAD1 = BAD2 = 38`). Placing `d0` (38b) at `L2[52:15]` with `bfxil x0,x2,#50,#14` and `bic x12,x20,x2,lsr #12` widens `G1/G2` to `(14, 15)` with 0 extra hot instructions (`eta_guard <= 0.003493313`, all 3 constant `d0` bits sit inside `w0[2:0]`, preserving 57 fresh bucket bits in `w0[62:6]`).
3. **Exact Pointwise Conditional Chebyshev (`REQ_BUF`) + `PROBE_CAP = 48` + 4-Bit Windowed Shamir Joint RCB-2016:** Disjoint 4-segment conditional independence eliminates the `(E[X_req])^2` plug on `REQ_BUF` (`delta_req_fixed <= 1.1961e-07`, `CAND_CAP = 2^46`, `PROBE_CAP = 48`), while 4-bit windowed Shamir joint multi-scalar `[a]P + [b]Q` certifies `cand_res_wc = 3,539,036`.
4. **4-Mode `6x` Startup-Symmetry `fwd_octad` + 192-B Zero-Pad-Free `Y_CTX` + `YPKT = 96` + G60 Topology:** Uses 4-mode `6x` `fwd_octad` (`361.500` hot insns/octad), `YPKT = 96` (`288 <= 320` FIFO lines), and `N_G = 2^60` (`15.231 EiB` G-node, `8.024 EiB` H-node, strictly `< 16 EiB` flat-64).

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.203937983786914` (`415.487541` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.489545912900983` (`+90.97` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.217604784256252` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.533161263041441` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
