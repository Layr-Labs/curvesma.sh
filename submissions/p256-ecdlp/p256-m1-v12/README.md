# `p256-krasnov-w6`: STRICT Legal Model M1 Private Flat-64 `D = 11` Quotient-Packed Zero-`x17` Toom-6 + `s^2 = -11` QR Sharing + `4`-Class Asymmetric Guard Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.195908473269419` (exact reduced rational `124195908473269419/1000000000000000`, `C = 1,000` insns/unit, `<= 413.343950` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999941892978250` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390022663055366`)
**Peak Memory (STRICT Model M1):** `15.481 EiB` (`2^63.952441 B < 2^64 B`) per G-node, `8.048 EiB` (`2^63.008604 B < 2^64 B`) per H-node, `2^136.008943 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.279239` units (fully charged inside `time_log2`, including all 66 `D = 11` Toom-6 sub-tables, kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-krasnov-w6` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 16 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`39,886` instructions, `159,544 B .text`, `91/91` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **`D = 11` Quotient-Packed Zero-`x17` Toom-6 + `umulh(R_sum)` + `s^2 = -11` QR Sharing (`field_fwd_p256.s`, `bwd_a..f_p256.s`, `tbld_p256.s`):** Stores `u_k = 11 q_k + r_k` (`q_k = floor(u_k / 11)` in words `0..3`, `r_k in [0..10]` packed into `t_0[6:0]`) in all 66 Toom-6 tables (`sum q_k <= p - 5 < 2^256` deterministically, eliminating all 10 `cset/adc x17` instructions per Toom-6 leaf; `and x17, x4, #0x7F` recovers `R_sum <= 110`). Adding `umulh(R_sum, k_(1,4)/k_(1,5))` cancels the dropped carry on `L_1, L_2` (paired with zero-cost `TP_448` `adds/adcs/adc` hardware carry capture (`504` sites across `bwd_a..f_p256.s`), cutting 16-class-pair average `BAD1, BAD2` to `11.000`). Using `s^2 = -11 (mod p)` on NIST P-256 lets QR leaves (`j in {0, 4}`) share `K_11` with zero extra instructions and keeps `Y_CTX` at `192 B` (`YPKT = 64`), cutting `bwd_hot` to `2683.3333` insns/octad (`-21.0` Ir/octad = `-2.625` insns/inc).
2. **Exact 4-Class Asymmetric `S_guard` + `G = (26, 13, 13)` / `L0_TAG = 3` / `+/-1647` Stage-2 (`ledger.py`, `home_a_p256.s`, `home_b_p256.s`):** Simultaneous 16-class-pair guard concentration over `(QR-, QR+, T6-, T6+)` cuts `eta_guard` to `0.002707416`, with single-immediate Stage-2 matching (`#1647/#3294`, `ubfx #0, #26`, `tst #0x1C000000`).
3. **Conditional-Independence One-Sided Chebyshev `Var(X)` + `192-B` `SEED_ARCHIVE` Caching (`ledger.py`):** Exact zero-covariance 4-distinct-segment `Var(X)/(K-mu)^2` bounds on `CAND_BUF` (`CAND_CAP = 2^48`, `PROBE_CAP = 36`, H-node `8.048 EiB`, exact early-`x`-match termination in `W_opened_wc`) and `REQ_BUF` (`1.90 EiB`), paired with `192-B` `SEED_ARCHIVE` start/step caching (`24` RCB dbl+add) and early 256-bit `x`-coordinate filtering (`cand_res_fp_wc = 364,844` insns, `row_sync_res <= 0.0199` insns/inc).

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.195908473269419` (`413.343950` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.482855319002482` (`+90.96` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.209651218120769` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.526671091168958` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
