# Storage and Addressing

Every node is a flat 64-bit scalar machine (`< 2^64 B = 16.00 EiB` RAM), addressed by unit-cost scalar ARMv8.7-A `+ls64` + disclosed `STADDB`/`STADD` and 64B-aligned `LD64B`/`ST64B` instructions under `COST_MODEL.md` (memory-system scope: slab-local `S_b1`, `S_b2`, 64B-aligned `rx_buf`, `P64`-padded `L_1a`, 64B-aligned Band-2 `tx_tbl[s]` / `tx_bulk` [`9` x `512 KiB` = `4.5 MiB` + `4.5 MiB` `tx_tail` = `9.0 MiB` TX scratch], 64B-aligned replay `pos[]`, 512B-aligned 16-vec LA `X[]`, and 64B-aligned Signed-Shoup NTT3 scratch arrays reside in unified ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory supporting both `FEAT_LS64` and `FEAT_LSE`; Tier-2b `W_B=8` uses scalar `stp`/`str`; zero MMU remapping), with every cross-owner byte transfer priced in `KERNELS*.md`.

## 1. Relation Collection (`Arch4-K2-Lq075-ColdNP2D-NoDir1-Rot560-2D56bNTT3-M7-W1W8-Bit57-U8Fused-LS64Scan-SS49NTT3-Hex6`)

- **Sequential `K = 2` Equal-`V_a` Radial Shells (`bp = 1`, `2^55` bank stride):** 8D `a`-ellipsoid (`R_2(a) = 276,956.84, A^2 = 254,700.31, r_ab = 1.087383`, 2-adic radii `s = (1.0, 1.40, 1.82)`) splits at `u_cut = 0.5` into `V_{a,k} = 0.9382 * 2^55 < 0.95 * 2^55` canonical `a`-orbits/shell (`N_{a,k} = 4 V_{a,k} = 2^{56.908}`), with all 4 Galois banks `m in 0..3` in ONE slab owner (bits `[56:55]=m, [54:0]=oid`). Static 2-adic classes `c(a) in {0, 1, 2}` use `4.00`b `round` weights on `g, f`, adaptive `T_g_lo(b, c) in [30, 115]` (`sl_g_tgt = 428.0`, `bias_g = 128 - T_g_lo`, no-overflow `S_b1 + S_b2 <= 248 <= 255` on `g`, `<= 190 <= 240` on `f`), and cold-path 2D-NP `T_jw = T_g_lo + 55`.
- **Collision-Free `M = 7` Full-Chord Slab Owners (`9.125 EiB` Main + `<= 0.0581 EiB` Model Max-Bin `G_val` `<= 9.184 EiB`, or `<= 13.126 EiB << 16.000 EiB` with Fixed `4.000 EiB` `G_val` + `25.0 MiB` Scratch):** Under Complex-Place `L_{3/4}(b)` (`R_{q,0} = 985.89, L_{max,0} = 391.25`), slab owner `s in 0..6` owns 64 chord cols (`7 * 64 = 448 > 398.25`, zero ring collisions). Guard bit `57` partitions each 64-bit space cleanly (`slab_map_disjoint`, `74` intervals):
  - `S_b2[0..63]` (`8.000 EiB`): `(col_local << 58) | (0 << 57) | (m << 55) | oid`; adding `x_t0 = (delta << 58) | (c << 55)` wraps `col_local` mod 64 and rotates `m` mod 4 with carry absorbed by bit 57 and cleared via `and x0, x0, #0xfdffffffffffffff`.
  - `S_b1` (`0.125 EiB`): `(0 << 58) | (1 << 57) | (m << 55) | oid`, shared across Pass 1 (`g`) and Pass 2 (`f`).
  - `M_g[0..63]` (`1.000 EiB`): `bits [63:57] in {(c<<1)|1 : c in 1..8}`.
  - `G_val[0..63]`: at `sga_mean = 2.0358e-04`, expected `0.001528 EiB`, model max-bin `<= 0.0581 EiB`; fixed `4.000 EiB` buffer keeps total slab RAM `<= 13.126 EiB < 16.000 EiB`.
  - `rx_buf` (`16 MiB`, 64B-aligned in bit-57 hole `H_9`) + `18` `512 KiB`-aligned TX buffers (`9.0 MiB` TX scratch, drained by `LD64B` `rev_b2_rx_drain_u128`): total **`9.125 EiB` + `<= 0.0581 EiB` + `25.0 MiB` `<= 9.184 EiB` (`<= 13.126 EiB` with fixed `4.000 EiB` `G_val`)**.
- **Prime-Owner Build Peak (`<= 7.209 EiB < 16.000 EiB`) & Global Tables (`2^{116.016} B < 2^{120} B`; Active `<= 2^{61.3}`):**
  - Precomputed `sub_chords[]` + `fib_carry[]` (`<= 0.055 EiB`) included in every peak. In-place `uint64_t pos[]/STADD` (`8 * N_{a,k} < 2^{61} << 2^{64}`) + `LD64B`/`ST64B` `memset_ff_u64` (`0.28125 <= 0.29`) + `prefix_u64_8x` (`1.40625`; sum `1.6875 <= 1.70 = c_lbkt`) eliminate separate `hist[]`.
  - Band-1a (`[2^{33}, 2^{51.5})`, `P64`-padded): **`2.727 EiB`**; Tier 2a-rot (`[2^{51.5}, 2^{56.0})`, 4-table split): **`3.931 EiB`**; Tier 2a `W_B=1` (`[2^{56.0}, 2^{59.4})`): **`7.209 EiB`** (max 1-owner build); Tier 2b `W_B=8` (`[2^{59.4}, 2^{61.3})` `g`, `[2^{59.4}, 2^{60.0})` `f`): **`4.394 EiB`**; Tier 2c Direct-1 inactive (`p_g = [61.3, 61.3]`). Peak global sequential-shell tables: `2^{116.016} B` (`build_u = 102.4205 <= 102.4206` u).
- **Distributed `16,384`-Owner Product Trees:** Single-tier `[74.4]` 2D-56b Signed-Shoup NTT3 root workspace + `P_f = 2^{74.40}` / `P_g = 2^{74.76}` trees: **`0.3432 * 2^{64} B = 5.491 EiB << 16.00 EiB`** per owner (all `L - 14` local subtrees `<= 2^{61.103} B < 2^{62} B`).

## 2. Linear Algebra Storage (All `< 16.00 EiB`, `nl_cap = 0.0000460`, `sw_cap = 0.0001050`, `texc = 6`, `t_mid_lo = 0.70`, `nonunit_ub = 0.170`, `W_max = 4,096`)

`16` 256-bit vectors/bundle (`512 B/slot`, 64B-aligned) over `N_sw = 2^{53.126}` slots and `N = 2^{51.935}` cols (`16` bundles for `n = 256`):
- **Dense-vector owner (`1`):** `2 * N_sw * 512 B = 8.730 EiB < 16.00 EiB` (`0.546 EiB` reused for 1-vec Horner).
- **Projection owners (`32`):** `1.956 EiB/owner`; **Krylov owners (`2,048`):** `1.460 EiB/owner`; **PM-Basis owners (`2^{22}` + `1`):** `0.355 EiB/owner` (`0.122 EiB` final `F(z)`).
- **Filtering (`N_rels <= 2^{65.800}`, 9-byte ideal ids during filtering charged in `<= 2^{82}` u, renumbered `< N_sw < 2^{54}` 8-byte ids in Stage-3):** **Purge (`16,384` owners):** `4.076 EiB`; **Merge (`65,536` owners):** `3.354 EiB`.
- **Read-only sparse-matrix shards (`16` owners, incl. `16 B/row` pre-drawn 60-bit CB `(r_{i,0}, r_{i,1})` headers):** **`0.922 EiB/owner`**. Explicit streaming: `w_row_avg = 216.146` words -> `253.655 <= 253.70 = c_stream_mat_1vec`, amortized `/16 = 15.853 <= 15.90 = c_stream_mat`.

## 3. Peak Memory & 2-Adic Class Rule

- **Peak Memory:** `< 2^{120.0} B` (`2^{116.016} B` tables + `<= 91.88 EiB` slabs during collection; `< 2^{105.0} B` descent — `<= 2^{36}`-cell tiles `<= 128 GiB`, NTT3 Stage-2 ECM `<= 1.463 GiB`; wrapper `< 2^{30} B`).
- **2-Adic Class Rule `c(a)` (`w_cls = (225/256, 225/2048, 23/2048)`):** `<sigma, omega>`-invariant (`s = (1.0, 1.40, 1.82)` -> `v_2(N_g) = 0, 12, >= 24`), verified live in `sigmaB_exactness` and `pool_2adic_live`.
