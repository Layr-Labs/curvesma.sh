# `p256-m1-v14`: Model M1 Flat-64 Fused MontMul/MontRed + Carried TP_448 + H39x34 + Complementary Phase-0 Stage-A/B (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.189198736057441` (exact `124189198736057441/1000000000000000`, `C = 1,000` insns/unit, `<= 411.755905` eff insns/inc)
**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999959943070428`, `0.390015622828335 <= p_gate <= 0.390015622828336`)
**Peak RAM (Model M1):** `15.189 EiB` (`2^63.924971 B < 2^64 B`)/G-node, `8.079 EiB` (`2^63.014108 B < 2^64 B`)/H-node, `2^136.014439 B` cluster (`N_H=2^73`, `N_G=2^60`)
**Preprocessing:** `<= 2^116.913931` units (all tables, `DC ZVA`, and counted Phase-0 Stage-A/B kernels charged inside `time_log2`).

## Key Change vs `p256-m1-v13` / `6f255c71` (`-0.925431 mbit` vs `6f255c71`)

1. **Complementary Phase-0 Stage-A/B kernels in `home_a_p256.s`:** Fixes both bugs caught in the `p256-m1-v13` (`faa20626`) review: (a) adds 4-insn `p0_neg_low118_p256` so Side 1 routes by `(-x_1) mod 2^118` and exact-(1,1) Stage-A matches satisfy `x_0 + x_1 === 0 (mod 2^118)`, replacing the 46-insn mod-`P` emit with 28-insn exact 139-bit `s = (x_0 + x_1) >> 118 = x_hi_0 + x_hi_1 + [k != 0]` (`p0_a_per_pt_wc <= 45` insns/pt, matching `ledger.py` verbatim); (b) fixes `p0_stage_b_insert_p256` right-shift from `9` to `73` (`extr x8,x10,x9,#9; extr x9,x11,x10,#9; lsr x10,x11,#9`) so Stage B hashes `s[118:73]` and stores/compares all 183 bits of `s >> 73`, with `4x` triangular peak factor on `p0_b_ord_coll_h`. Verified by distinct-word bit-flip tests and an end-to-end 4-pair Equal-Sum Octad test (`39,845` total insns, `159,380 B .text`, `91/91` SP64 aligned, zero `x18`/`w18`, zero `ld64b` overlaps, `row_phase0 <= 0.4225` insns/inc, `0.103%` of `E_run`).
2. **Rebalanced stopping/probing:** `G_GRP = 229,000`, `PROBE_CAP = 39` (`mov x16,#33` in `home_b_p256.s`), `P0_K_BLOCKS = 24,576`, `P0_CHAINS_PER_H = 32 * 65,536`, `P0_B_POOL_CAP = 2^47`.

## Exact Sensitivities (`ledger.py`)

- **Primary (`+ls64`):** `124.189198736057441` (`<= 411.755905` eff insns/inc)
- **`no-LS64`:** `124.477051511075414` (`+90.93` insts/inc)
- **`256B-ZVA`:** `124.203004963140619` (`+3.96` insts/inc)
- **`sw8-13st`:** `124.520817938865107` (`+106.41` insts/inc)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`
