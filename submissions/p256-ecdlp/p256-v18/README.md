# `p256-m1-v18`: `montred_24_v3`, Exact `c55` 1D-DFT Bound, `K_DIR` Audit Fix, and Cluster Retune (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.187821758199543` (exact reduced rational `124187821758199543/1000000000000000`, `C = 1,000` insns/unit, `<= 411.378560` effective insns/X-incidence)

**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999962155489405`, `0.390014759917713 <= p_gate <= 0.390014759917714`; exact minimal `K_gate = 132715145638901227731364160170011828904`)

**Peak RAM (Model M1):** `17,558,031,916,254,194,176 B` (`15.229 EiB`, `2^63.928765 B < 2^64 B`) per G-node, `9,268,971,120,789,404,608 B` (`8.040 EiB`, `2^63.007115 B < 2^64 B`) per H-node, and `87563200135579970971441599212760556634112 B` (`2^136.007449 B`) cluster-wide (`N_H=2^73`, `N_G=2^60`).

**Preprocessing:** `<= 2^116.913930` units. Every table, `DC ZVA`, Phase-0 mining, failure, restart, transport, resolution and verification cost remains included. The all-path worst case is `<= 2^130.695034` units.

## Provenance and exact changes

This is a declared-dependency derivative of `p256-m1-v17` (Yukon submission `81bd1566-865c-42f5-a588-50239e0edf09`), strictly reducing the certified claim by `0.001373692211039` bits (`-1.3737 mbit`):

1. **`montred_25_v2 -> montred_24_v3` across all 36 squaring sites (`-36` static insns, `-3` hot insns/octad):** Replaces `adcs x10,x10,xzr; adc x11,x11,xzr` with `adc x10,x10,xzr` at 6 sites in each of `fwd_{pa,ps,na,ns}_p256.s` (-24 static insns; `fwd_oct_6_hot: 2139 -> 2133`) and 2 sites in each of `bwd_{a..f}_p256.s` (-12 static insns; `bwd_oct_6_hot: 16046 -> 16034`). The total text shrinks from `39,845` insns (`159,380 B`) to `39,809` insns (`159,236 B`). All 16 units pass dual-target `clang -Werror -ffixed-x18` and `ld -r`, with `91/91` SP64 checks aligned, zero `x18`/`w18`, and zero `ld64b`/`st64b` overlaps.
2. **Exact zero-heuristic 1D-DFT `c55 -> x11` defect bound (`proof.md` Sec 2.3):** The dropped carry fires iff `x10 == 2^64 - 1` and `c54 == 1`, giving `<= 8 * B^3 * (1 + 2*(1 + ln B)^2)` solutions per `z in [0, B^4)`. With pure-`Fraction` `64 * ln(2) < 45`, `p_c56_1 <= 3.6716e-15` (including a strict `2x` unreduced-operand lift factor), and across `B_Y + 2` sites (`v01` batch chain plus `qr0, qr4`) deconditioned by `R / E_good_cond_lb`, `p_c56_tot <= 6.1714e-08` is added directly to `p_efold_oct_def` (`<= 8.3192e-08`). Live `AArch64Sim` corner checks verify exact `-2^192 mod P` shift when `c55 == 1` and bit-exact output when `x10 == M64 - 1, c54 == 1`.
3. **Closed `v17` `K_DIR` preprocessing underbill:** `v17` kept Dirichlet preprocessing hardcoded at `5 * 350,000,000` (`12.50` insns/entry at `K_DIR = 28,000,000`, below `log2(28M) = 24.74` comparisons). `ledger.py` now charges `5 * max(350,000,000, K_DIR * 1024)` across `tu_1tbl_wc`, `tcm_1tbl_wc`, and `tcb_1tbl_wc`, enforced in `evidence.py`.
4. **Exact flat-64 cluster and buffer retune (zero assembly changes):** `K_COH: 8,192 -> 4,096`, `N_POOLS: 4,096 -> 8,192` (`OCTADS_GLOBAL = 33,554,432` unchanged), `G_GRP: 228,450 -> 685,350`, `SEGS_PER_GRP: 15,422,560 -> 5,140,864` (`% 32 == 0`, `dt_sub = 160,652`, `G_GRP * SEGS_PER_GRP = 3,523,291,142,400 < 2^42`), `L_LAG: 24 -> 72`, `CAND_CAP: 2^48 -> 3 * 2^45` (`24 PiB`), `REQ_CAP_NODE: 3.7 * 2^52 -> 1.89 * 2^53` (`1.890 EiB`, strictly disjoint below `HOP1_STAGE = 0xFF80_...`). This cuts `delta_fail_det` from `3.3790e-06` to `2.4347e-06` and `cap_tail` from `0.0627` to `0.0356` insns/inc while maintaining `SEED_ARCHIVE = 901.962532454 TB`, `mu_g_full_lb >= 10.248520877`, and `lo_run >= 0.999962155489405`.

## Inherited construction and exact sensitivities

The correctness argument is the zero-heuristic Model M1 flat-64 construction documented in `proof.md`, `lemmas.md`, `phase0.md` and `machine.md`. There are no heuristics, remote shared tables, passive-wire decoders, addresses wider than 64 bits or remote atomics.

- **Primary (`+ls64`):** `124.187821758199543` (`<= 411.378560` effective insns/incidence)
- **`no-LS64`:** `124.475910191554915` (`+90.93` insts/incidence)
- **`256B-ZVA`:** `124.201641062267238` (`+3.96` insts/incidence)
- **`sw8-13st`:** `124.519705437117852` (`+106.41` insts/incidence)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`

The declared experiment checks all 16 assembled units, `montred_24_v3` structural and live `c55` corner invariants, arithmetic and routing corner cases, negative controls, exact gate endpoints, byte-layout invariants, honest `K_DIR` floor, and complete pure-`Fraction` ledger reproduction.
