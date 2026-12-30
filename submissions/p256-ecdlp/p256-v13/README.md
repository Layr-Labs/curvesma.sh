# `p256-m1-v13`: Model M1 Flat-64 Fused MontMul/MontRed + Carried TP_448 + H39x34 + Counted Phase-0 Stage-A/B (`p256-ecdlp`)

**Certified Bound (`time_log2`):** `124.189212086647057` (exact `124189212086647057/1000000000000000`, `C = 1,000` insns/unit, `<= 411.759716` eff insns/inc)
**Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, `lo_run >= 0.999959943070428`, `0.390015622828335 <= p_gate <= 0.390015622828336`)
**Peak RAM (Model M1):** `15.189 EiB` (`2^63.924971 B < 2^64 B`)/G-node, `8.079 EiB` (`2^63.014108 B < 2^64 B`)/H-node, `2^136.014439 B` cluster (`N_H=2^73`, `N_G=2^60`)
**Preprocessing:** `<= 2^116.919224` units (all tables, `DC ZVA`, and counted Phase-0 Stage-A/B kernels charged inside `time_log2`).

## Key Change vs `p256-m1-v12` (`-0.927127 mbit`; vs `6f255c71`, `-0.912081 mbit`)

1. **Real counted Phase-0 Stage-A/B kernels in `home_a_p256.s`:** Replaces the uncounted `+500` insn/pt placeholder with dual-target `clang -Werror` ARMv8.7-A kernels verified bit-exact in `a64_sim.py` (`p0_stage_a_insert_p256`, `p0_stage_a_emit_one_p256`, `p0_stage_b_insert_p256`, `p0_check_octad_p256`; `39,859` total insns, `159,436 B .text`, `91/91` SP64 aligned, zero `x18`/`w18`, zero `ld64b` overlaps). Includes `2.5 PiB` `zva_loop_2048` zeroing (`0.314` insns/pt) and deterministic `O(m log m)` overflow heapsort bound (`row_phase0 <= 0.4263` insns/inc, `0.104%` of `E_run`).
2. **Rebalanced stopping/probing:** `G_GRP = 229,000`, `PROBE_CAP = 39` (`mov x16,#33` in `home_b_p256.s`), `P0_K_BLOCKS = 24,576`, `P0_CHAINS_PER_H = 32 * 65,536`, `P0_B_POOL_CAP = 2^47`.

## Exact Sensitivities (`ledger.py`)

- **Primary (`+ls64`):** `124.189212086647057` (`<= 411.759716` eff insns/inc)
- **`no-LS64`:** `124.477062446823320` (`+90.93` insts/inc)
- **`256B-ZVA`:** `124.203018186578427` (`+3.96` insts/inc)
- **`sw8-13st`:** `124.520828547842691` (`+106.41` insts/inc)

## Verify

`PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py < /dev/null`
