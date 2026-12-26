# `p256-krasnov-w3`: STRICT Legal Model M1 Private Flat-64 Krasnov + 4-Mode `6x` Startup-Symmetry `fwd_octad` + `6x` `bwd_octad` + `G=(21,13,13)` Rescaled Toom-6 + G60 Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.224377015362686` (exact reduced rational `62112188507681343/500000000000000`, `C = 1,000` insns/unit, `<= 421.533130` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999943445978260` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390022057315909`)
**Peak Memory (STRICT Model M1):** `15.481 EiB` (`2^63.952423 B < 2^64 B`) per G-node, `8.019 EiB` (`2^63.003343 B < 2^64 B`) per H-node, `2^136.003683 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.266511` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-krasnov-w3` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 16 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`40,031` instructions, `160,124 B .text`, `91/91` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **4-Mode `6x`-Unrolled Startup-Symmetry `fwd_octad_{pa|ps|na|ns}` (`fwd_{pa,ps,na,ns}_p256.s`, `361.500` hot / `366.370` total expected insns/octad):** Deterministic startup symmetry (`select_octad_symmetry` on `(X, lam_p)` only) exploits `swap(0,1)` (`c_1_off <= (p-1)/2`, `-1.000` Ir/octad), `sig_Q` via the exact `p = 3 (mod 4)` QR-to-interval bijection (`-1.000` Ir/octad, zero Weil sums), and non-degenerate pairing + `swap(2,3)` + `uc3_sub` (`-1.130` Ir/octad gross via exact 1D-DFT tent-rearrangement and 2-triangle Wiener Banach algebra, `-1.005` Ir/octad net after `6x` unroll), cutting `-3.005` Ir/octad (`-1.285 mbit`) atop Cut V6-1 (`[x28,#192]!`), Cut V6-2 (`G_U_5W` upper-32B `c_1_off`/`c_3_store` piggyback), and 26-insn Krasnov `MontRed`.
2. **6x-Unrolled Mach-O-Clean `bwd_octad` (`bwd_a..f_p256.s`, `2728.3333` hot insns/octad):** Exact reciprocal-multiply `n % 6` Duff dispatch (`0xAAAAAAAAAAAAAAAB`, `umulh`, `lsr #2`) with local trampolines `L_bo_go1..4` (zero `b.cond external`), atop 128-bit-aligned rescaled Toom-6 (`bs = (42,43,43,43,43,42)`, `139` insns/leaf, `29`-op DAG) and `S1e` `x15` chaining.
3. **Tightened Lemma 1 `[-10,+10]/[-6,+6]/[-6,+6]` with `G = (21, 13, 13)`, `L0_TAG = 8`, `PROBE_CAP = 42` (`home_a_p256.s`, `home_b_p256.s`):** Widens `GUARD0` from 20 to 21 bits (`ubfx #0,#21`, `tst #0x1FE00000`) to cut `eta_guard` with zero hot cost, paired with `G_GRP = 225,000`, `L_LAG = 47`, and `PROBE_CAP = 42` (`-0.031 mbit`).
4. **G60 Topology & Phase-0 Tuning (`N_G = 2^60`, 25-bit `r_src`, 42-bit `seg_idx`, `REQ_CAP_NODE = 1.90 EiB` at `0xE130_...`, `CAND_CAP = 2^44`, `P0_BATCH = 65,536`, `P0_CHAIN_LEN = 2^22`):** Keeps both G-node (`15.481 EiB`) and H-node (`8.019 EiB`) strictly `< 16 EiB` flat-64.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.224377015362686` (`421.533130` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.522010253422627` (`+96.59` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.237852441122924` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.549369224553474` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
