# Machine Model, Private Flat-64 Memory Layouts, and Scalar Kernels (`p256-m1-toom6-v6`)

## 1. Role-Separated STRICT Legal Model M1 Cluster (`grid73_sep`)

The cluster `grid73_sep` consists of `N_tot = N_H + N_G` standard scalar ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) nodes sharing column dimension `H_cols = G_cols = 2^35`:

- **Home/Relay Grid (H-nodes):** `H_rows x H_cols = 2^38 x 2^35 = 2^73` nodes holding private `HH_TABLE` (`8.000 EiB` + `43` tail guards) and executing `relay1_block_p256`, `home_block_p256`, Phase-0 mining, and R4 verification.
- **Generator Grid (G-nodes):** `G_rows x G_cols = 2^28 x 2^35 = 2^63` nodes partitioned into `N_coh = 2^50` cohorts of `K_coh = 8,192` nodes (`N_pools = 4,096` pools, `2^38` cohorts/pool) sharing a common Y-chain delivered explicitly via `ypipe_tx_pkt32_p256` and `y_pipe_step_p256` over `PORT_YPIPE` (`288 <= 320` lines per 32-octad packet).

Every node executes standard scalar ARMv8.7-A instructions over a strictly private flat 64-bit address space `[0, 2^64)` bytes. Zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero MMIO accelerators, and zero remote atomics exist anywhere in the model.

## 2. Architectural Premises and Exact Sensitivities (`ledger.py`)

1. **ISA Extensions (`+ls64+lse+rng`):** 64-byte `ld64b`/`st64b` (strict zero `x18`/`w18`, zero windows crossing `x18`, zero base/dest register overlaps), `ldadd`, and `mrs Xd, rndr`. Replacing every `ld64b`/`st64b` with four `ldp`/`stp` pairs raises the bound from `124.230565777427552` to `124.530277357534907` (`+97.75` insts/inc).
2. **Full Contiguous `DC ZVA` (`BS = 9`, 2,048 B):** Reducing to `BS = 6` (256 B) raises the bound to `124.243983409507576` (`+3.96` insts/inc).
3. **Event Wait (`WFE`):** Enforced `wfe_count <= tx_transitions + rx_transitions` in `a64_sim.py`.
4. **Axis-Switched Hardware FIFOs (`107,008 B/node`):** Five channels (`PORT_COL` 257 lines, `PORT_ROW` 257 lines, `PORT_YPIPE` 320 lines carrying 288-line 32-octad blocks, `PORT_BAR_COL` 1 line, `PORT_BAR_ROW` 1 line). Full 8-traffic-class radix-8 13-stage scalar-switched butterfly (`sw8-13st`) raises the bound to `124.554325102081330` (`+106.51` insts/inc).

## 3. Strictly Disjoint Private Flat 64-Bit Memory Maps (`ledger.fixed_layouts()`)

### 3.1 Dedicated G-Node Memory Map (`16,233,847,056,511,937,792 B = 14.081 EiB = 2^63.815639 B < 2^64 B`)

- **5 kept standard 5w tables (`3.750 EiB`):** `U` (`0x0000_...`), `L01` (`0x1000_...`), `L23` (`0x2000_...`), `c1_0+Q23` and `c1_4+Ip1` (`0x3000_...` / `0x4000_...`).
- **2 kept carry-guarded 5w tables (`1.750 EiB`):** `c2_0+Ip3` and `c2_4` (`0x3800_...`, `0x5000_...`, carry-1 slabs at `0x0C00_...`).
- **66 Toom-6 pow2 sub-tables (`8.073 EiB`, `[0x6000_..., 0xF282_...)`):** `2 x u41` (`j=2,6`, `21,123,817,392,828,498` rows each) + `4 x s42` (`j=1,3,5,7`, `25,794,542,787,620,946` rows each) = `145,425,805,936,140,780` rows * `64 B`.
- **Buffers & Metadata (`0.508 EiB`, `[0xF400_..., 0xFFF0_...)`):** `REQ_BUF` (`0.500 EiB`), `SCRATCH_CODE` (`32 GiB` for `B_Y = 2^24` `Y_CTX` + `pbuf` + code), `PORT_MMIO`, `HW_FIFOS`, `HOP1_PTRS` (`2 TiB`), `SEED_ARCHIVE` (`51.856 TiB = 57,016,320,000,000 B` for `116,000 * 3,840,000` segments), `HOP1_STAGE` (`8 PiB`).

### 3.2 Dedicated H-Node Memory Map (`9,251,519,809,672,297,664 B = 8.024 EiB = 2^63.004397 B < 2^64 B`)

`HH_TABLE` (`(2^57 + 43) * 64 B` at `0x0`), `CAND_BUF` (`8 PiB` at `0x9000_...`), `HOP2_STAGE` (`1 PiB`), `PHASE0_BUF` (`16 PiB`), `HOP2_PTRS` (`256 GiB`), `SCRATCH_CODE`, `PORT_MMIO`, `HW_FIFOS`. Cluster peak RAM: `87527864940593645047057063993281005748224 B` (`<= 2^136.006867 B`).

## 4. Assembled Kernel Inventory (Dual-Target `clang -Werror`, 0 B stderr)

Both `arm64-apple-macos14` and `aarch64-unknown-linux-gnu` compile all 13 units cleanly with `-march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror -c`:

| Unit | Insns | `.text` B | File B | SP64 (checked/viol) |
|---|---:|---:|---:|---:|
| `bwd_octad_0_p256.s` | `2,862` | `11,448` | `54,741` | `2/0` |
| `bwd_octad_1_p256.s` | `2,800` | `11,200` | `53,361` | `0/0` |
| `bwd_octad_2_p256.s` | `2,800` | `11,200` | `53,361` | `0/0` |
| `bwd_octad_3_p256.s` | `2,803` | `11,212` | `53,420` | `0/0` |
| `bwd_octad_4_p256.s` | `2,806` | `11,224` | `53,384` | `0/0` |
| `field_fwd_p256.s` | `2,953` | `11,812` | `53,425` | `18/0` |
| `fwd_octad_neg_p256.s` | `3,629` | `14,516` | `64,390` | `2/0` |
| `fwd_octad_pos_p256.s` | `3,584` | `14,336` | `63,554` | `2/0` |
| `home_a_p256.s` | `1,868` | `7,472` | `43,065` | `1/0` |
| `home_b_p256.s` | `2,101` | `8,404` | `49,418` | `3/0` |
| `relay1_p256.s` | `1,960` | `7,840` | `48,784` | `2/0` |
| `route_p256.s` | `1,874` | `7,496` | `39,951` | `43/0` |
| `tbld_p256.s` | `2,571` | `10,284` | `48,688` | `14/0` |
| **Total** | **`34,611`** | **`138,444`** | **`679,542`** | **`87/0`** |

## 5. Self-Contained Constant-Time Field Primitives & RCB-2016 Callbacks

- `fe_red_ct` (`15`), `fe_add_ct` (`23`), `fe_sub_ct`/`gfp_sub_mod_p` (`18`), `gfp_mul_p256` (`107`), `gfp_sqr_p256` (`85`), `gfp_inv_p256` (`22,052`), `yprep_frac256_p256` (`309`), `yprep_octad_p256` (`4,575`, building `576 B` `Y_CTX` with `carry_fold[0..10]`).
- Complete RCB-2016 Algorithms 4 & 6: `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`, `seg_init_wc = 13,711,038,835` (`B_Y = 2^24`), `cand_res_wc = 9,422,588`.
