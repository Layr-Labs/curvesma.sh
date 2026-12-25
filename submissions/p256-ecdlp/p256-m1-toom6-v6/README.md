# `p256-m1-toom6-v6`: STRICT Legal Model M1 Private Flat-64 Toom-6 + QR-Fold Equal-Sum Octad Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree`
**Certified Bound (`time_log2`):** `124.230565777427552` (exact rational `3882205180544611/31250000000000`, `C = 1,000` insns/unit, `<= 423.330451` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999969860011125` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390011754949956`)
**Peak Memory (STRICT Model M1):** `14.081 EiB` (`2^63.815639 B < 2^64 B`) per G-node, `8.024 EiB` (`2^63.004397 B < 2^64 B`) per H-node, `2^136.006867 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^63` G-nodes
**Preprocessing:** `<= 2^117.680806` units (fully charged inside `time_log2`, including all 66 Toom-6 sub-tables and kept 5-window tables)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-m1-toom6-v6` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 13 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`34,611` instructions, `138,444 B .text`, `87/87` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **Uniform-Limb Toom-6 Pow2 Leaf Evaluators on Non-Folded Leaves (`j in {1,2,3,5,6,7}`):** Replaces `c1 + MontSqr + comb` on all 6 non-folded octad leaves with exact 11-point 128-bit-aligned Toom-6 squaring (`bs = (42, 43, 43, 43, 43, 42)`, `B = 2^43`, evaluation points `{0, inf, +/-1, +/-2, +/-1/2, +/-4, +1/4}`, `139` insns and `11` `ld64b`s per leaf, proved minimal 29-op evaluation DAG). Each 64-byte row stores `(u[0..3], torus192[0..2], next_base)` with exact nearest-rounding (`+(1<<127)` in 320-bit second-order finite-difference builder `tbld_toom6_p256`) and Word-7 pointer chaining across all 11 sub-tables and adjacent leaves.
2. **Branchless Signed-d5 `s42` Odd Leaves (`j in {1,3,5,7}`):** Evaluates odd leaves directly on the unreduced signed 257-bit difference `z_odd = z_even - I_{p,m}` (`subs/sbcs/sbcs/sbcs/sbc` + `extr x25, x14, x30, #22`, `5` insns total, zero `+p` branch and zero double-borrow path), executing odd leaves before even leaves to preserve `x14` without spilling.
3. **QR-Folded Leaves (`j in {0,4}`) + Half-Row Interleaved 5-Window Tables:** Retains the faster `129`-insn QR-folded `c1 + MontSqr + c2` path on `j = 0, 4`, packing `Q_23` in `c1_0[32..63]`, `I_{p,1}` in `c1_4[32..63]`, and `I_{p,3}` in unused `c2_0[0..31]`, with Word-7 chaining of `&c1_0_ptrs` and `&c1_4_ptrs` from `j = 1, 5`.
4. **9-Line (`576 B`) `Y_CTX` with `carry_fold[0..10]` and Straight-Line `288`-Line `PORT_YPIPE`:** Stores `t2_mont` at `Y_CTX[192..223]` and all 11 `carry_fold[0..10]` entries at 32-byte stride (`Y_CTX[224..575]`), transferring 32 octads in `288 <= 320` lines over existing `PORT_YPIPE` FIFOs (zero hardware FIFO expansion). Fully unrolling `L_ypipe_fwd32` in `field_fwd_p256.s` trims `ypipe_pkt32_wc` from `1,172` to `1,163` (`-0.28125` insns/octad).
5. **Explicitly Billed Leaf-Local Unchecked 5w `efold`:** Removes the 6 leaf-local carry-fold branches (`I_{p,1}, I_{p,3}, L_0..L_3`, `-6` hot insns/octad) and explicitly bills the exact worst-case wrap defect `p_efold_oct_def = 12*eps/(p-1) + 32*eps/(r-1) <= 1.0245e-08` directly in `p_pair_lb`.
6. **128-Bit-Aligned Toom-6 Split `bs = (42,43,43,43,43,42)` with `s = (2,1,1,1,1,1)`:** Eliminates the `d_2` mask across all 6 Toom-6 leaves while shrinking `TOOM6_ROWS_TOT` to `145,425,805,936,140,780` (`row_tbl_build <= 0.3914`, `G_RAM = 14.081 EiB`).
7. **Segment-Constant `w2`/Stride-16 `w3` Elimination + Split 4x-Unrolled Backward Loop (`bwd_octad_{0..4}_p256.s`, `2,728.5` hot insns/octad):** Production records carry segment-constant `w2 = ((r_src & (2^29-1)) << 35) | (seg & (2^35-1))` and stride-16 `w3 = 2^63 | ((c_src & (2^35-1)) << 28) | ((u & (2^24-1)) << 4) | ((seg >> 35) & 15)`. Holding `w2_seg` at `[sp, #8]`, `w3_stop = w3_seg0 - 16` at `[sp, #16]`, and `(buf, w3)` at `[sp, #48..56]` removes all 5 top-of-loop `w2/w3` instructions (`2,733 -> 2,729` in `v4`). Splitting the backward loop into four Mach-O-clean unrolled units (`bwd_octad_{0..3}_p256.s`: `u0..u2` ending in unconditional `b`, `u3` checking `cmp x27,x22; b.eq L_bo_u3_exit; b bo_y_loop`) plus a prefix tail unit (`bwd_octad_4_p256.s` for `n % 4 != 0`, zero executions on production `B_Y = 2^24`) further cuts `bwd_oct_hot` from `2,729` to `10,914/4 = 2,728.5` (`-0.50` insns/octad = `-0.2128` mbit).
8. **Split 8x-Unrolled `fwd_octad_{pos,neg}_p256.s` with `G_U_5W` Payload-Packed `c_1_off`/`c_3_off` + Pre-Indexed `P_A` Store (`364.375` hot insns/octad, `-3.000` insns/octad over `v5`):** `tbld_u_p256` fills the previously unused words 4..7 of `G_U_5W` window 0 with `c_1_off` and window 4 with `c_3_off` at zero loop cost (`-2` prologue insns), so `ld64b x20, [x0]` and `ld64b x8, [x4]` deliver both offsets for free in `x24..x27` and `x12..x15` (deleting `sub x12,x30,#128` + `ld64b x0,[x12]`, `-2.000` hot insns/octad and `-3` `no-LS64` insns/octad). Storing `P_A_0` once in the prologue and fusing `add x28,x28,#192` into `stp x24,x25,[x28,#192]!; stp x26,x27,[x28,#16]` saves another `-1.000` hot insn/octad, cutting `fwd_oct_hot` from `2,939/8 = 367.375` to `2,915/8 = 364.375` (`-1.277429` mbit vs `v5`, `fwd_octad_pos_p256.s` `63,554 B`, `fwd_octad_neg_p256.s` `64,390 B`).
9. **Updated Lemma 1 Box (`[-11,+11]/[-6,+6]/[-6,+6]`), `PROBE_CAP = 43`, `N_G = 2^63`, `B_Y = 2^24`, `P0_K_BLOCKS = 16,384`:** `home_b_p256.s` enforces exact `+/-22` Stage-2 matching (`#22/#44`) and `PROBE_CAP = 43`; `N_G = 2^63` (`G_ROWS = 2^28`, `SEGS_PER_GRP = 3,840,000`, `G_GRP = 116,000`) keeps total cold table-build work at `<= 0.3914` insns/inc (`0.093%`).

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `124.230565777427552` (`423.330451` effective instructions per X-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.530277357534907` (`+97.75` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.243983409507576` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.554325102081330` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification (live `AArch64Sim` execution of all kernels, all 6 table builders including `tbld_toom6_p256`, 4-trial Vandermonde Toom-6 + QR-fold NIST P-256 octad E2E across `n in {3,3,8,9}` with `368/368` exact leaves, `home_block_p256` `+/-22` & `PROBE_CAP=43`, `MeshClusterSim` R1-R4, `SwitchedAxisClusterSim`, strict M1 scan, and exact pure-`Fraction` certificate reproduction):
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
