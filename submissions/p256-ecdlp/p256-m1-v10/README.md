# `p256-krasnov-w4`: STRICT Legal Model M1 Private Flat-64 Krasnov + 192-B `Y_CTX` / Inline `x17` `TP_448` + 4-Mode `6x` `fwd_octad` + `6x` `bwd_octad` + Rescaled Toom-6 Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree` (Oli Freuler)
**Certified Bound (`time_log2`):** `124.209830872712474` (exact reduced rational `62104915436356237/500000000000000`, `C = 1,000` insns/unit, `<= 416.071090` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999934766602969` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390025442684555`)
**Peak Memory (STRICT Model M1):** `15.481 EiB` (`2^63.952423 B < 2^64 B`) per G-node, `8.019 EiB` (`2^63.003343 B < 2^64 B`) per H-node, `2^136.003683 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^60` G-nodes
**Preprocessing:** `<= 2^117.266507` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-krasnov-w4` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 16 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`39,604` instructions, `158,416 B .text`, `91/91` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **Zero-Pad-Free `192-B` `Y_CTX` (`YPKT = 64`, `192`-line `ypipe`) + Inline `x17` `TP_448` (`field_fwd_p256.s`, `bwd_a..f_p256.s`, `home_b_p256.s`):** Eliminates the 352-B `carry_fold[0..10]` table from `Y_CTX`, shrinking `Y_CTX` from `512 B` (8 lines) to `192 B` (3 lines: `K_Y[0..6]`, `L23_ptrs[0]` | `U_ptrs[0..4]`, `lam_p*x_Y^2[0..2]` | `L01_ptrs[0..4]`, `L23_ptrs[1..2]`, `lam_p*x_Y^2[3]`), cutting `perY` from `4.1900` to `1.5812` insns/inc (`-2.6088` insns/inc) and `yprep_wc` from `4,559` to `1,028` insns. Inside `bwd_a..f_p256.s`, initializing `x8, x9, x10` directly via `umulh` and folding `x17*(k_0,k_1,k_2)` via `madd` saves `3` instructions per leaf across all `8` leaves (`-24.0` Ir/octad = `-3.000` insns/inc, `bwd_hot = 2704.3333` insns/octad) with zero extra branches, paired with carry-propagating 192-bit emit (`subs/sbcs/sbc`, `adds/adcs/adc`), exact Lemma 1 envelope `[-24,+24]/[-18,+18]/[-18,+18]` (`BAD0=48`, `BAD1=BAD2=36`), programmatic `G0` thickening (`194/386/486`), `home_b_p256.s` Stage-2 `+/-48` (`#48/#96`), and dead `ldr x25,[x1,#0x80]` removal.
2. **4-Mode `6x`-Unrolled Startup-Symmetry `fwd_octad_{pa|ps|na|ns}` (`fwd_{pa,ps,na,ns}_p256.s`, `361.500` hot / `366.370` total expected insns/octad):** Deterministic startup symmetry (`select_octad_symmetry` on `(X, lam_p)` only) via exact finite 2D-DFT Wiener algebra and 1D-DFT tent-rearrangement (zero Weil sums), atop Cut V6-1 (`[x28,#192]!`), Cut V6-2 (`G_U_5W` upper-32B `c_1_off`/`c_3_store` piggyback), and 26-insn Krasnov `MontRed`.
3. **6x-Unrolled Mach-O-Clean `bwd_octad` (`bwd_a..f_p256.s`):** Exact reciprocal-multiply `n % 6` Duff dispatch (`0xAAAAAAAAAAAAAAAB`) with local trampolines `L_bo_go1..4` atop 128-bit-aligned rescaled Toom-6 (`bs = (42,43,43,43,43,42)`, `139` insns/leaf, `29`-op DAG) and `S1e` `x15` chaining.
4. **G60 Topology (`N_G = 2^60`, `G_GRP = 225,000`, `L_LAG = 47`, `PROBE_CAP = 42`, `REQ_CAP_NODE = 1.90 EiB`, `CAND_CAP = 2^44`):** Keeps both G-node (`15.481 EiB`) and H-node (`8.019 EiB`) strictly `< 16 EiB` flat-64.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.209830872712474` (`416.071090` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.495094699722757` (`+90.97` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.223442403606279` (`+3.95` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.538642613509949` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
