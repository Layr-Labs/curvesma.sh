# Machine Model, Private Flat-64 Memory Layouts, and Scalar Kernels (`p256-m1-v18`)

## 1. Role-Separated STRICT Legal Model M1 Cluster (`grid73_sep`, `H39x34`)

The cluster `grid73_sep` consists of `N_tot = N_H + N_G` standard scalar ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`, `-ffixed-x18`) nodes sharing column dimension `H_cols = G_cols = 2^34`:

- **Home/Relay Grid (H-nodes):** `H_rows x H_cols = 2^39 x 2^34 = 2^73` nodes holding private `HH_TABLE` (`8.000 EiB` + `39` tail guards) and executing `relay1_block_p256`, `home_block_p256`, Phase-0 mining, and R4 verification.
- **Generator Grid (G-nodes):** `G_rows x G_cols = 2^26 x 2^34 = 2^60` nodes partitioned into `N_coh = 2^48` cohorts of `K_coh = 4,096` nodes (`N_pools = 8,192` pools, `2^35` cohorts/pool) sharing a common Y-chain delivered explicitly via `ypipe_tx_pkt96_p256` and `y_pipe_step_p256` over `PORT_YPIPE` (`288 <= 320` lines per 96-octad packet) and 256-byte affine segment seeds delivered via two 128-byte calls to `seed_send_p256`/`seed_recv_p256`.

Every node executes standard scalar ARMv8.7-A instructions over a strictly private flat 64-bit address space `[0, 2^64)` bytes. Zero remote shared lookup tables, zero passive-wire decoders, zero `>64-bit` address decoding, zero MMIO accelerators, and zero remote atomics exist anywhere in the model.

## 2. Architectural Premises and Exact Sensitivities (`ledger.py`)

1. **ISA Extensions (`+ls64+lse+rng`):** 64-byte `ld64b`/`st64b` (strict zero `x18`/`w18`, zero windows crossing `x18`, zero base/dest register overlaps; **ABI precondition:** `sp` is initialized 64-byte aligned at entry and maintained `0 mod 64` across all 91 SP-modifying ops, verified statically and dynamically), `ldadd`, and `mrs Xd, rndr`. Replacing every `ld64b`/`st64b` with four `ldp`/`stp` pairs (ARMv8.0-A `no-LS64`) raises the bound from `124.187821758199543` to `124.475910191554915` (`+90.93` insts/inc).
2. **Full Contiguous `DC ZVA` (`BS = 9`, 2,048 B):** Reducing to `BS = 6` (256 B) raises the bound to `124.201641062267238` (`+3.96` insts/inc).
3. **Event Wait (`WFE`):** Enforced `wfe_count <= tx_transitions + rx_transitions` in `a64_sim.py`.
4. **Axis-Switched Hardware FIFOs (`107,008 B/node`):** Five channels (`PORT_COL` 257 lines, `PORT_ROW` 257 lines, `PORT_YPIPE` 320 lines carrying 288-line 96-octad blocks, `PORT_BAR_COL` 1 line, `PORT_BAR_ROW` 1 line). Full 8-traffic-class radix-8 13-stage scalar-switched butterfly (`sw8-13st`) raises the bound to `124.519705437117852` (`+106.41` insts/inc).

## 3. Strictly Disjoint Private Flat 64-Bit Memory Maps (`ledger.fixed_layouts()`)

### 3.1 Dedicated G-Node Memory Map (`17,558,031,916,254,194,176 B = 15.229 EiB = 2^63.928765 B < 2^64 B`)

- **7 kept standard 5w tables (`5.250 EiB`, 5 windows each, zero carry-1 slab):** `U` (`0x0000_...`, piggybacking `c_1_off <= (p-1)/2` on window 0 and `c_3_store <= (p-1)/2` on window 4 in upper 32 B of each 64 B line), `L01` (`0x1000_...`), `L23` (`0x2000_...`), `c1_0+Q23`, `c1_4+Ip1`, `c2_0+Ip3`, and `c2_4` (`0x3000_...` / `0x4000_...`, 5 standard windows each because exact `b.cc` `MontSqr mod p` eliminates `c = 1`).
- **66 rescaled Toom-6 pow2 sub-tables (`8.073 EiB`, `[0x6000_..., 0xE12A_...)`):** `2 x u42` (`j=2,6`, `21,123,817,392,828,498` rows each) + `4 x s43` (`j=1,3,5,7`, `25,794,542,787,620,946` rows each) = `145,425,805,936,140,780` rows * `64 B`.
- **Buffers & Metadata (`1.906 EiB`, `[0xE130_..., 0xFFF0_...)`):** `REQ_BUF` (`1.890 EiB = 1.89 * 2^53` entries = `2,179,021,643,706,940,672 B` at `0xE130_0000_0000_0000`, strictly below `0xFF80_...`), `HOP1_STAGE` (`16 PiB` at `0xFF80_0000_0000_0000` for `H_rows = 2^39` 32 KiB staging slots), `SCRATCH_CODE` (`32 GiB` for `B_Y = 2^24` `192 B` `Y_CTX` + `pbuf` + code), `PORT_MMIO`, `HW_FIFOS`, `HOP1_PTRS` (`4 TiB` at `0xFFD0_0000_0000_0000`), `SEED_ARCHIVE` (`901.962532454 TB` at `0xFFD8_0000_0000_0000`, `256 B/seg` holding affine `(Y_0, Delta_Y, b_s, c_s, s_s)` for `685,350 * 5,140,864 = 3,523,291,142,400` segments).

### 3.2 Dedicated H-Node Memory Map (`9,268,971,120,789,404,608 B = 8.040 EiB = 2^63.007115 B < 2^64 B`)

`HH_TABLE` (`(2^57 + 39) * 64 B` at `0x0`), `CAND_BUF` (`24 PiB = 3 * 2^45` entries * `256 B` = `27,021,597,764,222,976 B` at `0x9000_...`, holding full 256-bit `x(Z_e)`, status bit, and `(a_e, b_e)` for both endpoints), `HOP2_STAGE` (`512 TiB` for `H_cols = 2^34` slots), `PHASE0_BUF` (`16 PiB`), `HOP2_PTRS` (`128 GiB`), `SCRATCH_CODE`, `PORT_MMIO`, `HW_FIFOS`. Cluster peak RAM: `87563200135579970971441599212760556634112 B` (`<= 2^136.007449 B`).

## 4. Assembled Kernel Inventory (Dual-Target `clang -Werror`, 0 B stderr)

Both `arm64-apple-macos14` and `aarch64-unknown-linux-gnu` compile all 16 units cleanly with `-march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror -c` (`0` unresolved externals across all 16 objects, `ld -r` clean):

| Unit | Insns | `.text` B | File B | SP64 (checked/viol) |
|---|---:|---:|---:|---:|
| `bwd_a_p256.s` | `2,820` | `11,280` | `48,150` | `1/0` |
| `bwd_b_p256.s` | `2,754` | `11,016` | `46,855` | `0/0` |
| `bwd_c_p256.s` | `2,754` | `11,016` | `46,855` | `0/0` |
| `bwd_d_p256.s` | `2,754` | `11,016` | `46,855` | `0/0` |
| `bwd_e_p256.s` | `2,754` | `11,016` | `46,855` | `0/0` |
| `bwd_f_p256.s` | `2,768` | `11,072` | `47,121` | `1/0` |
| `field_fwd_p256.s` | `2,836` | `11,344` | `45,274` | `18/0` |
| `fwd_na_p256.s` | `2,310` | `9,240` | `38,253` | `2/0` |
| `fwd_ns_p256.s` | `2,310` | `9,240` | `38,253` | `2/0` |
| `fwd_pa_p256.s` | `2,310` | `9,240` | `38,253` | `2/0` |
| `fwd_ps_p256.s` | `2,310` | `9,240` | `38,253` | `2/0` |
| `home_a_p256.s` | `2,027` | `8,108` | `40,371` | `1/0` |
| `home_b_p256.s` | `2,690` | `10,760` | `53,760` | `3/0` |
| `relay1_p256.s` | `1,960` | `7,840` | `41,339` | `2/0` |
| `route_p256.s` | `1,875` | `7,500` | `31,459` | `43/0` |
| `tbld_p256.s` | `2,577` | `10,308` | `41,396` | `14/0` |
| **Total** | **`39,809`** | **`159,236`** | **`689,302`** | **`91/0`** |

## 5. Self-Contained Constant-Time Field Primitives & RCB-2016 Callbacks

- `fe_red_ct` (`15`), `fe_add_ct` (`23`), `fe_sub_ct`/`gfp_sub_mod_p` (`18`), `gfp_mul_p256` (`107`), `gfp_sqr_p256` (`85`), `gfp_inv_p256` (`22,052`), `yprep_frac256_p256` (`309`), inlined `ychain_batch_p256` (`665` insns/lane WC), `yprep_octad_p256` (`1,043`, building zero-pad-free `192 B` 3-line `Y_CTX` with optimal-bias `f448 = floor((2y<<448)/p + 13/16)`), `y_pipe_step_p256` (`1,169` insns/96 Ys), `block_tx_512_p256` (`769` insns).
- Complete RCB-2016 Algorithms 4 & 6 (4-bit windowed Shamir joint multi-scalar & 24-bit `u` scalar mult from affine `SEED_ARCHIVE`): `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`, `rcb_joint4_wc = 916,320`, `rcb_single4_wc = 725,668`, `rcb_u24_wc = 102,212`, `seg_init_wc = 11,528,205,509` (`B_Y = 2^24`), `res_1endpt_wc = 174,209`, `cand_res_wc = 353,488`, `res_final_verify_wc = 1,562,406`.
