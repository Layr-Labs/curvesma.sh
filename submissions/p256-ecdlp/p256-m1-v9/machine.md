# Machine Model, Private Flat-64 Memory Layouts, and Scalar Kernels (`p256-m1-v9`)

## 1. Role-Separated STRICT Legal Model M1 Cluster (`grid73_sep`)

The cluster `grid73_sep` consists of `N_tot = N_H + N_G` standard scalar ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) nodes sharing column dimension `H_cols = G_cols = 2^35`:

- **Home/Relay Grid (H-nodes):** `H_rows x H_cols = 2^38 x 2^35 = 2^73` nodes holding private `HH_TABLE` (`8.000 EiB` + `42` tail guards) and executing `relay1_block_p256`, `home_block_p256`, Phase-0 mining, and R4 verification.
- **Generator Grid (G-nodes):** `G_rows x G_cols = 2^25 x 2^35 = 2^60` nodes partitioned into `N_coh = 2^47` cohorts of `K_coh = 8,192` nodes (`N_pools = 4,096` pools, `2^35` cohorts/pool) sharing a common Y-chain delivered explicitly via `ypipe_tx_pkt96_p256` and `y_pipe_step_p256` over `PORT_YPIPE` (`288 <= 320` lines per 96-octad packet).

Every node executes standard scalar ARMv8.7-A instructions over a strictly private flat 64-bit address space `[0, 2^64)` bytes. Zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero MMIO accelerators, and zero remote atomics exist anywhere in the model.

## 2. Architectural Premises and Exact Sensitivities (`ledger.py`)

1. **ISA Extensions (`+ls64+lse+rng`):** 64-byte `ld64b`/`st64b` (strict zero `x18`/`w18`, zero windows crossing `x18`, zero base/dest register overlaps; **ABI precondition:** `sp` is initialized 64-byte aligned at entry and maintained `0 mod 64` across all 57 SP-based `ld64b`/`st64b` sites, verified statically and dynamically), `ldadd`, and `mrs Xd, rndr`. Replacing every `ld64b`/`st64b` with four `ldp`/`stp` pairs (ARMv8.0-A `no-LS64`) raises the bound from `124.223009495976036` to `124.505439388108983` (`+90.96` insts/inc).
2. **Full Contiguous `DC ZVA` (`BS = 9`, 2,048 B):** Reducing to `BS = 6` (256 B) raises the bound to `124.236497787461373` (`+3.96` insts/inc).
3. **Event Wait (`WFE`):** Enforced `wfe_count <= tx_transitions + rx_transitions` in `a64_sim.py`.
4. **Axis-Switched Hardware FIFOs (`107,008 B/node`):** Five channels (`PORT_COL` 257 lines, `PORT_ROW` 257 lines, `PORT_YPIPE` 320 lines carrying 288-line 96-octad blocks, `PORT_BAR_COL` 1 line, `PORT_BAR_ROW` 1 line). Full 8-traffic-class radix-8 13-stage scalar-switched butterfly (`sw8-13st`) raises the bound to `124.548607341219019` (`+106.51` insts/inc).

## 3. Strictly Disjoint Private Flat 64-Bit Memory Maps (`ledger.fixed_layouts()`)

### 3.1 Dedicated G-Node Memory Map (`17,848,322,514,641,523,456 B = 15.481 EiB = 2^63.952423 B < 2^64 B`)

- **5 kept standard 5w tables (`3.750 EiB`):** `U` (`0x0000_...`, piggybacking `c_1_off <= (p-1)/2` on window 0 and `c_3_store <= (p-1)/2` on window 4 in upper 32 B of each 64 B line for Cut V6-2 / W3-1), `L01` (`0x1000_...`), `L23` (`0x2000_...`), `c1_0+Q23` and `c1_4+Ip1` (`0x3000_...` / `0x4000_...`).
- **2 kept carry-guarded 5w tables (`1.750 EiB`):** `c2_0+Ip3` and `c2_4` (`0x3800_...`, `0x5000_...`, carry-1 slabs at `0x0C00_...`).
- **66 rescaled Toom-6 pow2 sub-tables (`8.074 EiB`, `[0x6000_..., 0xE12A_...)`):** `2 x u42` (`j=2,6`, `21,123,817,392,828,498` rows each) + `4 x s43` (`j=1,3,5,7`, `25,794,542,787,620,946` rows each) = `145,425,805,936,140,780` rows * `64 B`.
- **Buffers & Metadata (`1.908 EiB`, `[0xE130_..., 0xFFF0_...)`):** `REQ_BUF` (`1.900 EiB = 3.8 * 2^52` entries at `0xE130_0000_0000_0000`), `SCRATCH_CODE` (`32 GiB` for `B_Y = 2^24` `192 B` `Y_CTX` + `pbuf` + code), `PORT_MMIO`, `HW_FIFOS`, `HOP1_PTRS` (`2 TiB`), `SEED_ARCHIVE` (`442.4 TB` for `225,000 * 15,360,000` segments), `HOP1_STAGE` (`8 PiB`).

### 3.2 Dedicated H-Node Memory Map (`9,244,764,410,231,241,856 B = 8.019 EiB = 2^63.003343 B < 2^64 B`)

`HH_TABLE` (`(2^57 + 42) * 64 B` at `0x0`), `CAND_BUF` (`2 PiB = 2^44` entries at `0x9000_...`), `HOP2_STAGE` (`1 PiB`), `PHASE0_BUF` (`16 PiB`), `HOP2_PTRS` (`256 GiB`), `SCRATCH_CODE`, `PORT_MMIO`, `HW_FIFOS`. Cluster peak RAM: `87334908900652647830017614371330465988608 B` (`<= 2^136.003683 B`).

## 4. Assembled Kernel Inventory (Dual-Target `clang -Werror`, 0 B stderr)

Both `arm64-apple-macos14` and `aarch64-unknown-linux-gnu` compile all 16 units cleanly with `-march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror -c`:

| Unit | Insns | `.text` B | File B | SP64 (checked/viol) |
|---|---:|---:|---:|---:|
| `bwd_a_p256.s` | `2,879` | `11,516` | `48,964` | `1/0` |
| `bwd_b_p256.s` | `2,813` | `11,252` | `47,669` | `0/0` |
| `bwd_c_p256.s` | `2,813` | `11,252` | `47,669` | `0/0` |
| `bwd_d_p256.s` | `2,813` | `11,252` | `47,669` | `0/0` |
| `bwd_e_p256.s` | `2,813` | `11,252` | `47,669` | `0/0` |
| `bwd_f_p256.s` | `2,827` | `11,308` | `47,935` | `1/0` |
| `field_fwd_p256.s` | `2,820` | `11,280` | `45,005` | `18/0` |
| `fwd_na_p256.s` | `2,346` | `9,384` | `38,883` | `2/0` |
| `fwd_ns_p256.s` | `2,346` | `9,384` | `38,883` | `2/0` |
| `fwd_pa_p256.s` | `2,346` | `9,384` | `38,883` | `2/0` |
| `fwd_ps_p256.s` | `2,346` | `9,384` | `38,883` | `2/0` |
| `home_a_p256.s` | `1,868` | `7,472` | `37,702` | `1/0` |
| `home_b_p256.s` | `2,100` | `8,400` | `43,140` | `3/0` |
| `relay1_p256.s` | `1,960` | `7,840` | `41,339` | `2/0` |
| `route_p256.s` | `1,873` | `7,492` | `31,428` | `43/0` |
| `tbld_p256.s` | `2,577` | `10,308` | `41,396` | `14/0` |
| **Total** | **`39,540`** | **`158,160`** | **`683,117`** | **`91/0`** |

## 5. Self-Contained Constant-Time Field Primitives & RCB-2016 Callbacks

- `fe_red_ct` (`15`), `fe_add_ct` (`23`), `fe_sub_ct`/`gfp_sub_mod_p` (`18`), `gfp_mul_p256` (`107`), `gfp_sqr_p256` (`85`), `gfp_inv_p256` (`22,052`), `yprep_frac256_p256` (`309`), inlined `ychain_batch_p256` (`665` insns/lane WC), `yprep_octad_p256` (`1,027`, building zero-pad-free `192 B` 3-line `Y_CTX` storing `f448[0..6]`, `lam*x^2`, `U_ptrs`, `L01_ptrs`, and `L23_ptrs[0..2]` in `[+168..+191]`; inline exact `k * f448(2y)` replaces `cf[0..10]`), `y_pipe_step_p256` (`1,169` insns/96 Ys with fallthrough `L_ypipe_done`), `block_tx_512_p256` (`769` insns with fused `str x1,[x0],#0x40`).
- Complete RCB-2016 Algorithms 4 & 6: `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`, `seg_init_wc = 11,530,001,941` (`B_Y = 2^24`), `cand_res_wc = 9,422,588`.
