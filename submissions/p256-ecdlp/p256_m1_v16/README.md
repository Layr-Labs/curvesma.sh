# `p256-m1-v16`: STRICT Legal Model M1 Private Flat-64 Fused 86-Insn `MontMul` + 25-Insn `MontRed` + Carried `TP_448` + `H39x34` `G=(21,14,15)` `L0_TAG=9` Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.189174554582813` (exact reduced rational `124189174554582813/1000000000000000`, `C = 1,000` insns/unit, `<= 411.749015` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999960867221612` and 6-instruction constant-time `gate_p256` opening with `0.390015262380830 <= p_gate <= 0.390015262380831`)
**Peak Memory (STRICT Model M1):** `15.234 EiB` (`2^63.929191 B < 2^64 B`) per G-node, `8.079 EiB` (`2^63.014108 B < 2^64 B`) per H-node, `2^136.014439 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.219973` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, 7 kept 5-window tables, `DC ZVA`, and live-simulated scalar ARMv8.7-A p0_stage_ab.s Phase-0 (ceil(E[18+9*occ])=23) Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-m1-v16` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 16 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`39,686` instructions, `158,744 B .text`, `91/91` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) compile cleanly under dual-target `clang -Werror` (`aarch64-unknown-linux-gnu` and `arm64-apple-macos14`), are parsed verbatim by `kernel_counts.py`, and are certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **Fused 86-Insn `MontMul` (`montmul_86_c3`) & 25-Insn `MontRed` (`montred_25_v2`) (`fwd_{pa,ps,na,ns}_p256.s`, `356.5000` hot insns/octad; `bwd_a..f_p256.s`, `2674.3333` hot insns/octad):** Fusing the Krasnov low-word elimination directly into the 4x64 schoolbook product eliminates redundant carry chains (`86` insns/MontMul across all 12 sites, `25` insns/MontRed across all 3 MontSqr sites). Every call site is unconditionally certified with zero heuristics (exact `ov_c2=ov_f1=ov_c4=ov_c6=ov_fin=0` for `a < 2^256 - 2^193`, exact `V2_hi >= V1_hi` for all `m3 >= 1`, exact `MontSqr` counting equality `2^192 + 2^128`, fresh rejection-sampled per-batch `(r_a, r_b)` canceling identically in `ip2_a/b`, strict `2x` unreduced-operand lift factor, and exact 15-site union bound `p_m86_def <= 2.096e-11 = 0.360 * 2^-34 < 2^-34` folded into `p_efold_oct_def <= 2.1479e-08`).
2. **Zero-Cost Hardware Carry Capture in `TP_448` + Emit + Optimal-Bias `f448` (`alpha = 13/16`):** Replacing 720 uncarried `add/sub` ops across `bwd_a..f_p256.s` with `adds/adcs/adc` and `subs/sbcs/sbc` (zero extra instructions) tightens the Word-1/Word-2 error envelope to `[-1, +15]` (`+` sign) / `[-15, +1]` (`-` sign) on Toom-6 and `[-1, +5]` / `[-5, +1]` on QR-fold, certifying exact 16-class-pair `BAD1_EFF = BAD2_EFF = 323/16 = 20.1875` and `eta_guard <= 0.001862528`.
3. **`H39x34` Grid (`2^39 x 2^34`) + `L0_TAG = 9` + `L_LAG = 24` + 6-Step Unrolled `PROBE_CAP = 39` (`home_a/b_p256.s`, `relay1_p256.s`):** Widening `d0` to 39 bits (`L2_SUB_CNT = 1,024`, `BKT_FREE_MULT = 8`, `G = (21, 14, 15)`) and narrowing `d1` to 34 bits unlocks a 9-bit `L0_TAG` (`tst x17,#0x3FE00000`), cuts `L_LAG` to `24` (`E_factor <= 0.276200019`), and pairs with 6-step pure-leaf unrolling of `hb_full_A/B` (`hb_cold_full_init = 3`, `8` insns/step for `L = 1..6`, `PROBE_CAP = 39`, `row_home_cold <= 1.2994`).
4. **Conservative Phase-0 Billing + `256 B` Affine `SEED_ARCHIVE` + `256 B` `CAND_BUF` Early-`x`-Match (`route_p256.s`):** Phase-0 uses conservative `500` insns/pt local record handling (`row_phase0 <= 0.6675`, `0.162%` of `E_run`). Storing affine `(Y_0, Delta_Y, b_s, c_s, s_s)` in `256 B/seg` `SEED_ARCHIVE` (delivered via 2 calls to `seed_send_p256/seed_recv_p256`) reduces R2 endpoint reconstruction to a 24-bit `u` scalar multiplication (`res_1endpt_wc = 174,209`), while `res_rx_row_p256` stores full 256-bit `x(Z_e)` alongside `(a_e, b_e)` in `256 B` `CAND_BUF` (`CAND_CAP = 2^48`) so zero false positives ever invoke `res_final_verify_wc = 1,562,406` (`cand_res_wc = 353,488`, `row_cap_tail <= 0.0826`).

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.189174554582813` (`411.749015` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.477087462598718` (`+90.95` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.202981012705673` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.520796511990369` (`+106.41` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
