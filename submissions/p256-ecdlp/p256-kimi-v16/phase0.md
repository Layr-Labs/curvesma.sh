# Phase-0 Unconditional Equal-Sum Octad Mining and Counted Stage-A/B Kernels (`p256-m1-v16`)

## 1. Objective and Parameters

Phase 0 assigns each of `N_pools = 4,096` pools of `K_coh = 8,192` G-nodes one Equal-Sum Octad (`O_glob = 33,554,432` octads, `X_glob = 268,435,456` distinct points) satisfying extended Sidon `E_sidon` (no nontrivial signed relation with `sum |c_i| <= 4`, `max |c_i| <= 2`, pairwise distinct `x_j`). On `N_H = 2^73` H-nodes (`H_rows x H_cols = 2^39 x 2^34`):
- `P0_BATCH = 65,536`, `P0_CHAINS_PER_H = 32 * 65,536 = 2,097,152` chains/H-node (`1,048,576` per side `L_0, L_1`), `P0_CHAIN_LEN = 2^22`, inlined `ychain_batch_p256` (`665.33` insns/lane WC), `p0_chain_init_exact = 2 * rcb_single4_wc + 5,000 = 1,456,336` insns.
- `P0_LOW_BITS = 118` (`B_low = 2^118`), `P0_RECV_CAP = 2^48`, `P0_B_POOL_CAP = 2^47`, `P0_K_BLOCKS = 19,000`, `P0_SID_SLACK = 2^18`, `P0_RECV_SLACK = 8,192`, `P0_TAKE = 33,816,576`, `p0_target = 33,824,770`.

## 2. Counted Scalar ARMv8.7-A Stage-A/B Kernels (`home_a_p256.s`, `PHASE0_BUF = 16 PiB`)

Disjoint 64B-aligned layout inside private `PHASE0_BUF` (`0xB000_0000_0000_0000`, `16 PiB`): Side 0 routes by `k_0 = x_0 mod 2^118`, while Side 1 applies `p0_neg_low118_p256` to route by `k_1 = (-x_1) mod 2^118` (leaving `x_hi_1 = x_1 >> 118` unnegated), so exact-(1,1) matches at `(h, idx)` satisfy complementary `x_0 + x_1 === 0 (mod 2^118)` matching `ledger.py` verbatim. `P0_A_TBL` (`2 PiB`, `2^45` direct-mapped 64-B lines indexed by `k[117:73]`, Side 0/1 in 32 B each holding `x_hi[137:0] + id[115:0] + count[1:0]`), `P0_MATCH_LIST` (`256 TiB`, `<= min(2^45, recv/2)` deterministically), `P0_B_HEAD` (`512 TiB`, `2^46` head pointers indexed by `s_rem[45:0] = s[118:73]`), `P0_B_POOL` (`8 PiB`, `2^47` 64-B linked-list nodes `(s_rem[182:0], id0, id1, prev[47:0])`). Zeroing `2.5 PiB` (`P0_A_TBL + P0_B_HEAD`) via `zva_loop_2048` costs `2,759,516,422,144` insns/H-node (`0.314` insns/pt, charged in `row_phase0` and `W_opened_wc`).

- `p0_neg_low118_p256` (`p0_neg_wc = 4`): pure-leaf Side-1 negation `(-x_1) mod 2^118` (`subs/sbc/and #0x003fffffffffffff/ret`).
- `p0_stage_a_insert_p256` (`p0a_ins_wc = 29` parsed WC, `<= 20` sim): exact-(1,1) multiplicity rejection (`0->1->2` poison) + `P0_MATCH_LIST` push.
- `p0_stage_a_emit_one_p256` (`p0a_emit_wc = 28`): verifies `count0 == count1 == 1`, computes exact 139-bit integer `s = (x_0 + x_1) >> 118 = x_hi_0 + x_hi_1 + [k != 0]` (`in [0, 2*q_p + 1]`, no mod-`P` subtraction since `2^118` is odd-coprime and `|s_A - s_B|*2^118 < 2P`), emits 64-B Stage-B record `(s_w0, s_w1, s_w2, 0, id0, id1)`. Amortized WC `<= 29 + 28/2 + 4/2 = 45` insns/pt.
- `p0_stage_b_insert_p256` (`p0b_ins_wc = 26`, `p0b_loop_wc = 19`, `p0b_ovf_wc = 8`): shifts `s` right by `73` (`extr x8,x10,x9,#9; extr x9,x11,x10,#9; lsr x10,x11,#9`) to form `s_rem = s >> 73`, hashes bucket `s_rem[45:0] = s[118:73]`, `O(1)` linked-list insert with `P0_B_POOL_CAP = 2^47` check, exact 183-bit `s_rem` scan up to `16` links, overflow push for deterministic `O(m log m)` heapsort (zero dropped octads; `p0_b_ord_coll_h` includes a `4x` triangular peak-density factor over `p0_b_mean_h^2/2^46 + p0_B_var/2^46`).
- `p0_check_octad_p256` (`p0c_oct_wc = 423` WC): deterministic 28-pair 94-bit distinct-chain check (`delta_p0_samechain_oct = 0`).

## 3. Certified Phase-0 Summary (`ledger.py`, `P0_K_BLOCKS = 19,000`)

| Quantity | Certified Pure-`Fraction` Bound |
|---|---:|
| Surviving 8-chain octads `mu_oct_lb` | `>= 105140565.8` (vs `p0_target = 33,824,770`) |
| `delta_p0_f0` | `<= 5.0099e-09` |
| `delta_p0_count` | `<= 1.6624e-06` |
| `delta_p0_samechain_oct` | `= 0` |
| `p0_chain_share_ub` | `<= 1.6965e-08` |
| `delta_p0_recv_loss` | `<= 6.4543e-10` |
| `delta_p0_sidon` | `<= 1.6965e-08` |
| **Total Phase-0 failure `delta_phase0`** | **`<= 1.6801e-06`** |
| **Total Phase-0 work (`row_phase0 / E_inc_open`)** | **`<= 0.4225` insns/inc (`0.103%` of `E_run`)** |
