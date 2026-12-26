# `p256-krasnov-bwd`: STRICT Legal Model M1 Private Flat-64 Krasnov + 6x-Unrolled `bwd_octad` + 8x Cut V6-1/V6-2 `fwd_octad` + Tightened `+/-20` Lemma-1 + Rescaled Toom-6 + G60 Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.225693233739569` (exact reduced rational `124225693233739569/1000000000000000`, `C = 1,000` insns/unit, `<= 421.915895` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999962083699503` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390014787917897`)
**Peak Memory (STRICT Model M1):** `15.481 EiB` (`2^63.952424 B < 2^64 B`) per G-node, `8.019 EiB` (`2^63.003343 B < 2^64 B`) per H-node, `2^136.003683 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.266511` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-krasnov-bwd` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 14 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`36,857` instructions, `147,428 B .text`, `87/87` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **8x-Unrolled `fwd_octad_{pos|neg}` Stacking Cut V6-1 + Cut V6-2 (`fwd_pos_p256.s` + `fwd_neg_p256.s`, `361.375` hot insns/octad):** Fuses `PBUF` stride advancement into pre-indexed `stp x24,x25,[x28,#192]!` (Cut V6-1, `-1.000` Ir/octad) and piggybacks `c_1_off`/`c_3_off` into the unused upper 32 B of `G_U_5W` windows 0 and 4 via 6-arg `tbld_u_p256` (Cut V6-2, `-2.000` Ir/octad and `-3.000` no-LS64 insns/octad), atop unchecked `v01`/`Q23` 5w `efold`s, symmetric 4-insn `Q01` (`E[Q01_cold] <= 2`), and 26-insn Krasnov `MontRed` (`88`-insn hot `MontMul`).
2. **6x-Unrolled Mach-O-Clean `bwd_octad` (`bwd_a..f_p256.s`, `2728.3333` hot insns/octad):** Exact reciprocal-multiply `n % 6` Duff dispatch (`0xAAAAAAAAAAAAAAAB`, `umulh`, `lsr #2`) with local trampolines `L_bo_go1..4` (zero `b.cond external`), cutting `-0.6667` Ir/octad vs `2x`, atop 128-bit-aligned rescaled Toom-6 (`bs = (42,43,43,43,43,42)`, `139` insns/leaf, `29`-op DAG) and `S1e` `x15` chaining.
3. **Tightened Lemma 1 `[-10,+10]/[-6,+6]/[-6,+6]` & Stage-2 `+/-20` Matching (`#20/#40` in `home_b_p256.s`):** Zero-hot-cost truncation on Toom-6 `k = 0` + nearest-rounded `carry_fold[0..10]` word 0, plus fused post-indexed `block_tx_512_p256` (`769` insns) and fallthrough `y_pipe_step_p256` (`1034` insns/32 Ys).
4. **G60 Topology & Phase-0 Tuning (`N_G = 2^60`, 25-bit `r_src`, 42-bit `seg_idx`, `REQ_CAP_NODE = 1.90 EiB` at `0xE130_...`, `CAND_CAP = 2^44`, `P0_BATCH = 65,536`, `P0_CHAIN_LEN = 2^22`):** Halves `row_tbl_build` (`0.0490` insns/inc) and trims `row_phase0` (`0.7085` insns/inc) while keeping both G-node (`15.481 EiB`) and H-node (`8.019 EiB`) strictly `< 16 EiB` flat-64.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.225693233739569` (`421.915895` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.523083486540784` (`+96.59` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.239156181539035` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.550421777006388` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
