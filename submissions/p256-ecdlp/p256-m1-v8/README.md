# `p256-m1-v8`: STRICT Legal Model M1 Private Flat-64 Krasnov + 4-Mode `6x` Startup-Symmetry `fwd_octad` + `6x` `bwd_octad` + `G=(21,13,13)` Rescaled Toom-6 + G60 Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.222589735471191` (exact reduced rational `124222589735471191/1000000000000000`, `C = 1,000` insns/unit, `<= 420.544403` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999942265637535` and 6-instruction constant-time `gate_p256` opening with `0.390022517701406 <= p_gate <= 0.390022517701407`)
**Peak Memory (STRICT Model M1):** `15.481 EiB` (`2^63.952423 B < 2^64 B`) per G-node, `8.019 EiB` (`2^63.003343 B < 2^64 B`) per H-node, `2^136.003683 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.266511` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-m1-v8` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 16 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`39,540` instructions, `158,160 B .text`, `91/91` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **4-Mode `6x`-Unrolled Startup-Symmetry `fwd_octad_{pa|ps|na|ns}` (`fwd_{pa,ps,na,ns}_p256.s`, `361.500` hot / `366.370` total expected insns/octad):** Deterministic startup symmetry (`select_octad_symmetry` on `(X, lam_p)` only) exploits `swap(0,1)` (`c_1_off <= (p-1)/2`, `-1.000` Ir/octad), `sig_Q` via the exact `p = 3 (mod 4)` QR-to-interval bijection (`-1.000` Ir/octad, zero Weil sums), and non-degenerate pairing + `swap(2,3)` + `uc3_sub` (`-1.130` Ir/octad gross via exact 1D-DFT tent-rearrangement and 2-triangle Wiener Banach algebra, `-1.005` Ir/octad net after `6x` unroll), cutting `-3.005` Ir/octad (`-1.285 mbit`) atop Cut V6-1 (`[x28,#192]!`), Cut V6-2 (`G_U_5W` upper-32B `c_1_off`/`c_3_store` piggyback), and 26-insn Krasnov `MontRed`.
2. **6x-Unrolled Mach-O-Clean `bwd_octad` (`bwd_a..f_p256.s`, `2741.3333` hot insns/octad) + Zero-Pad-Free 192-B 3-line `Y_CTX` + `YPKT = 96` (`288 <= 320` FIFO lines):** Eliminates the 320-B `cf[0..10]` table and `L_yp_cf` loop via inline exact `k * f448(2y)` carry-fold (5 insns Toom-6, 3 insns QR-fold) and packs `L23_ptrs[0..2]` into the free 24-B slot `[+168..+191]` (zero extra bytes/FIFO lines, saving 2 `orr` insns/octad, `-0.8573 mbit`), holding `perY = 1.5721` insns/inc.
3. **Analytical Exact Error Envelope `[-23,+23]/[-10,+10]/[-11,+11]` with `G = (21, 13, 13)`, `L0_TAG = 8`, `PROBE_CAP = 42` (`home_a_p256.s`, `home_b_p256.s`):** Widens Stage-2 matching to `+/-46` (`add x17,x17,#46; cmp x17,#92`) with `ubfx #0,#21`, `tst #0x1FE00000`, `G_GRP = 225,000`, `L_LAG = 47`, and `PROBE_CAP = 42`.
4. **G60 Topology & Phase-0 Tuning (`N_G = 2^60`, 25-bit `r_src`, 42-bit `seg_idx`, `REQ_CAP_NODE = 1.90 EiB` at `0xE130_...`, `CAND_CAP = 2^44`, `P0_BATCH = 65,536`, `P0_CHAIN_LEN = 2^22`):** Keeps both G-node (`15.481 EiB`) and H-node (`8.019 EiB`) strictly `< 16 EiB` flat-64.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.222589735471191` (`420.544403` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.505076472008183` (`+90.96` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.236081803778005` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.548265140105219` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
