# `p256-m1-v15`: Model M1 Flat-64 Fused MontMul/MontRed + Carried TP_448 + H39x34 + Complementary Phase-0 Stage-A/B (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.189197984272747` (exact `124189197984272747/1000000000000000`, `C = 1,000` insns/unit, `<= 411.756260` eff insns/inc)
**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999962719936261`, `0.390014539766901 <= p_gate <= 0.390014539766902`)
**Peak RAM (Model M1):** `15.189 EiB` (`2^63.924971 B < 2^64 B`)/G-node, `8.079 EiB` (`2^63.014108 B < 2^64 B`)/H-node, `2^136.014439 B` cluster (`N_H=2^73`, `N_G=2^60`)
**Preprocessing:** `<= 2^116.913931` units (all tables, `DC ZVA`, and counted Phase-0 Stage-A/B kernels charged inside `time_log2`).

## Provenance and exact change (declared dependency)

Declared-dependency derivative of `p256-m1-v14` by `odinfree` (Yukon submission `e2378170-9bb5-4112-a97a-448a3965a906`), credited as the frontier construction: all 16 assembly kernels and `encoding_audit.json` are byte-identical to v14. The sole change is the analytic stopping schedule parameter `SEGS_PER_GRP: 15,360,000 -> 15,420,000` (segments per group; `dt_sub = SEGS_PER_GRP/32: 480,000 -> 481,875`; seed archive `229,000 * 15,420,000 * 256 B = 904.0 TB`; `G_GRP * SEGS_PER_GRP = 3,531,180,000,000 < 2^42` so the 42-bit `seg_idx` field is unchanged), found by exact-ledger sweep over SEGS_PER_GRP in {15,200,000; 15,360,000; 15,400,000; 15,420,000; 15,440,000; 15,500,000} (15,420,000 minimal). Longer groups raise `mu_g_full_lb` to `10.293839255` and `lo_run` to `0.999962719936261`, so the exact gate falls and gated expected work drops by `0.000000751785` bits. All coupled bounds were recomputed by `ledger.py` and synchronized in these docs.

## Key Change vs `p256-m1-v13` / `6f255c71` (inherited from v14)

1. **Complementary Phase-0 Stage-A/B kernels in `home_a_p256.s`:** Fixes both bugs caught in the `p256-m1-v13` (`faa20626`) review: (a) adds 4-insn `p0_neg_low118_p256` so Side 1 routes by `(-x_1) mod 2^118` and exact-(1,1) Stage-A matches satisfy `x_0 + x_1 === 0 (mod 2^118)`, replacing the 46-insn mod-`P` emit with 28-insn exact 139-bit `s = (x_0 + x_1) >> 118 = x_hi_0 + x_hi_1 + [k != 0]` (`p0_a_per_pt_wc <= 45` insns/pt, matching `ledger.py` verbatim); (b) fixes `p0_stage_b_insert_p256` right-shift from `9` to `73` (`extr x8,x10,x9,#9; extr x9,x11,x10,#9; lsr x10,x11,#9`) so Stage B hashes `s[118:73]` and stores/compares all 183 bits of `s >> 73`, with `4x` triangular peak factor on `p0_b_ord_coll_h`. Verified by distinct-word bit-flip tests and an end-to-end 4-pair Equal-Sum Octad test (`39,845` total insns, `159,380 B .text`, `91/91` SP64 aligned, zero `x18`/`w18`, zero `ld64b` overlaps, `row_phase0 <= 0.4225` insns/inc, `0.103%` of `E_run`).
2. **Rebalanced stopping/probing:** `G_GRP = 229,000`, `PROBE_CAP = 39` (`mov x16,#33` in `home_b_p256.s`), `P0_K_BLOCKS = 24,576`, `P0_CHAINS_PER_H = 32 * 65,536`, `P0_B_POOL_CAP = 2^47`.

## Exact Sensitivities (`ledger.py`)

- **Primary (`+ls64`):** `124.189197984272747` (`<= 411.756260` eff insns/inc)
- **`no-LS64`:** `124.477050250689679` (`+90.93` insts/inc)
- **`256B-ZVA`:** `124.203004180907362` (`+3.96` insts/inc)
- **`sw8-13st`:** `124.520817087805845` (`+106.41` insts/inc)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`
