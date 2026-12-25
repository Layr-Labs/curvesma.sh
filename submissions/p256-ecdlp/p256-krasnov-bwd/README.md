# `p256-krasnov-bwd`: STRICT Legal Model M1 Private Flat-64 Krasnov + 2x-Unrolled `bwd_octad` + 6x-Unrolled `fwd_octad` + Rescaled Toom-6 Solver for NIST P-256

**Track:** `p256-ecdlp`
**Author:** `odinfree`
**Certified Bound (`time_log2`):** `124.228622298747497` (exact rational `124228622298747497/1000000000000000`, `C = 1,000` insns/unit, `<= 422.769986` effective instructions per X-incidence)
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999963932952863` and 6-instruction constant-time `gate_p256` opening with `p_gate <= 0.390014066655726`)
**Peak Memory (STRICT Model M1):** `15.081 EiB` (`2^63.914638 B < 2^64 B`) per G-node, `8.021 EiB` (`2^63.003694 B < 2^64 B`) per H-node, `2^136.004356 B` cluster-wide across `N_H = 2^73` H-nodes and `N_G = 2^61` G-nodes
**Preprocessing:** `<= 2^117.346984` units (fully charged inside `time_log2`, including all 66 rescaled Toom-6 sub-tables, kept 5-window tables, `DC ZVA`, and Phase-0 Octad mining)
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary (STRICT Legal Model M1)

`p256-krasnov-bwd` is a self-contained, zero-heuristic classical solver for NIST P-256 operating strictly inside legal Model M1 (every byte of every lookup table resides in strictly private `< 2^64 B` per-node RAM; zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero remote atomics). All 10 ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) assembly units (`24,301` instructions, `97,204 B .text`, `87/87` SP64 ops aligned, zero `x18`/`w18`, zero `ld64b`/`st64b` overlaps) are parsed verbatim by `kernel_counts.py` and certified with exact Python `fractions.Fraction` arithmetic in `ledger.py`:

1. **Krasnov 26-Insn Solinas `MontRed` (`88`-Insn Hot `MontMul`) + Inlined `ychain_batch_p256`:** Uses the exact 26-instruction Krasnov P-256 Montgomery reduction across all forward/backward/Phase-0 hot paths and inlines all 5 `MontMul`, 1 `MontSqr`, and 6 `sub_mod_p` operations inside `ychain_batch_p256` (`665` insns/lane WC vs `795`), cutting Phase-0 work to `<= 0.7354` insns/inc.
2. **128-Bit-Aligned Rescaled Toom-6 (`TOOM6_BS = (42, 43, 43, 43, 43, 42)`) on Non-Folded Leaves (`j in {1,2,3,5,6,7}`):** Encodes `2*z = 2*d_0 + sum_{i=1}^5 d_i B^i` (`B = 2^43`), aligning `d_2` to `[127:85]` and `d_3` to `[170:128]` for `8`-instruction limb extraction (`-6` insns/octad, `139` insns/leaf, `29`-op rescaled evaluation DAG), shrinking `TOOM6_ROWS_TOT` by `11.8%` (`145,425,805,936,140,780` rows, freeing `1.163 EiB` of G-node RAM).
3. **`2x`-Unrolled `bwd_octad` (`bwd_a_p256.s` + `bwd_b_p256.s`, `2729.0` hot insns/octad):** Stacks `MINOR-1` duplicate-`stp` removal (`-4` insns/octad), `S1e` Word-7 `x15` chaining across re-colored `a_z0_mul`/`b_z4_mul` (`-2` insns/octad), segment-constant `w2` + adjacent decrementing `w3` (`stp x26, x27` + `cmp x27, x22`, `-4` insns/octad), and Duff's-device odd-`n` dispatch directly into `bwd_iter1`.
4. **`6x`-Unrolled `fwd_octad_{pos|neg}` (`fwd_pos_p256.s` + `fwd_neg_p256.s`, `366.50` hot insns/octad):** Piggybacks `t2_mont[0..2]` for free inside `ld64b x0, [x19]`, pins `x29 = META + 3072`, and uses exact magic-reciprocal `n % 6` Duff's-device entry (`-3.50` insns/octad).
5. **Compact 8-Line (`512 B`) `Y_CTX` + Straight-Line `256`-Line `PORT_YPIPE` (`1035` insns/32 Ys):** Packs `frac_y[0..6]`, `U_ptrs[0..4]`, `t2_mont[0..3]`, `L01_ptrs[0..4]`, `L23_ptrs[0..4]`, and all 11 `carry_fold[0..10]` into `8` cache lines (`512 B`), saving `-4.28` insns/octad on `+ls64` and `-13.28` insns/octad on `no-LS64`.
6. **Tighter Flat-64 Role-Separated Schedule (`N_G = 2^61`, `REQ_CAP_NODE = 1.50 EiB`, `CAND_CAP = 2^45`, `L_LAG = 24`, `G_GRP = 115,000`):** Keeps `H_ROWS x H_COLS = 2^38 x 2^35` (`G = (20, 13, 13)`, proved strictly superior to `H37x36 / (19, 14, 13)` under exact Abel-summation flush lag), packs all 126 provenance bits into `(w2[62:0], w3[62:0])` with `w3[63]=1`, and cuts `row_tbl_build` to `<= 0.0979` insns/inc and `row_cap_tail` to `<= 0.0740` insns/inc.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound (`+ls64`):** `124.228622298747497` (`422.769986` effective instructions per X-incidence)
- **`no-LS64` (ARMv8.0-A scalar `4x ldp/stp` per `ld64b`/`st64b`):** `124.526523957003251` (`+96.97` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.242058018097233` (`+3.96` insts/inc)
- **`sw8-13st` (8-traffic-class radix-8 13-stage scalar-switched butterfly):** `124.552766827042736` (`+106.51` insts/inc)

## Verification

Run isolated end-to-end verification:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
