# STORAGE.md: S3a-C6 Row-Swapped Direct uint8_t Score Nodes (N_sc = 2^{35}), 3-Plane B_TAB, 64B a_tab, 143 MiB Epoch Buffers & < 2^{99} B Pointwise Storage Bound

Every node stays strictly below `2^{64}` B (`16` EiB binary) and total machine storage stays strictly below `2^{99}` B (`< 2^{100}` B) **pointwise** (`storage_cap_abort = 0.0`), certified in exact rational arithmetic by `stor_bound.py` (re-checked in `audit_bn_cm.py`).

## 1. S3a-C6 Row-Swapped Node Architecture (`N_sc = 2^{35}`, `E_0 <= 15.973` EiB, `C[s] <= 10.03` EiB)

Row ownership is swapped from `v46`: **`a in E_a(C_6)`** (`|E_a| = 2^{47.1753}`, `16.47x` fewer rows than `v46`) owns the score row and **`b in E_b(+-1)`** (`|E_b| = 2^{51.2168}`) is the cell index within each row:
- **Unified 2-shell pow2 row strides (`k_s in {49, 52}`):**
  - Shell 0 (`Q(b) <= 0.455`): `|E_b+(0.455)| = 2^{48.6441}` + guard byte `0` + `423 * 128 B` sector pad `<= 2^{49}` B (`k_s = 49`), active for all `a` with `Q(a) <= 0.85` (`SA(0.85) = 2^{47.3449}`).
  - Shell 1 (`Q(b) in (0.455, 0.855]`): `|E_b+(0.855)| = 2^{51.3537}` + guard byte `0` + `423 * 128 B` sector pad `<= 2^{52}` B (`k_s = 52`), active only for `a` with `Q(a) <= 1 - 0.455 + 0.005 = 0.55` (`SA(0.55) = 2^{45.5847}`).
  - Total live `uint8_t` score rows `L <= 2^{98.2460}` B across `N_sc = 2^{35}` score nodes (`C[0]` is a pure dummy sink with `0` real rows; `C[1..2^{35}-1]` hold `<= 6,849` rows/node via greedy per-stratum sub-band balancing across `K_st = 20` radial `Q(a)` strata, `32.7x` fewer than `v46`).
- **Score nodes `C[s]` (`N_sc = 2^{35}` nodes):** Each `C[s]` holds its assigned `<= 6,849` score rows (`L / (N_sc - 1)` + `2*64*2^{52}` greedy imbalance), one `2^{52}` B guard/sink scratch, `(2^{36} + 1) * 16 KiB` link-page staging, `143 MiB` epoch buffer, `32 MiB` Stage-B `g`-SRT (`L_g = 13`, `21,814,168` B exact), and `17 * |E_b+|` (`b_init` + `b_coord`): **`C[s] <= 2^{63.3269}` B (`10.03` EiB `< 16` EiB)**; `2^{38}`-byte row-block index `<= 2^{25.3269} < 2^{26}` (`row_block_fits_26_bits = True`, `max_rec_addr < 2^{64}`).
- **Lattice emitter node `E_0` (`1` node):** Holds `64 B`-aligned `a_tab[pack_a]` (`64 * Q = 64 * 79,151,674,016,786,875 = 3.752` EiB binary; each entry stores `(x8 = &ptrs[s(canon(a))], x9 = row_byte_base(canon(a)), x10 = &B_TAB[k(a)][0])` loaded in 1 op by `ld64b x8, [x2]`, with OOB `a` routed to dummy sink `(&ptrs[0], 0, &B_TAB[0][0])`), **3-plane `C_3`-rotation `B_TAB[0..2]`** (`3 * 8 * Z = 7.671` EiB binary, saving `2.56` EiB vs `v46`'s 4 planes; `B_TAB[k][pack_b] = b_offset(sigma^{-k}(b))` or `0` guard byte for `Q(b) > 0.85`), `N_sc = 2^{35}` `143 MiB` epoch buffers (`4.469` EiB binary = `18,743,296` slots/node), `32 * |E_b+|` build scratch, `isqrt` Q12 LUT (`1` TiB), and `WHEEL_TABS` (`2` GiB): **`E_0 <= 2^{63.9976}` B (`15.973` EiB `< 16` EiB binary, `0.027` EiB headroom)**.
- **List nodes `L[k]` (`2^{36}` nodes):** Each `L[k]` holds `<= 1` EiB list pool (`lists_node_max_log2 = 58.35 < 60`), `<= 2^{57}` B single-prime build scratch (`b1_build_scratch = 55.39`, `b2_build_1p = 56.24`), `N_sc * 16,400` B link-page staging, and `1,072 * SA(0.85)` metadata: **`L[k] <= 2^{60.1746}` B (`1.13` EiB `< 16` EiB)**.
- **Dedicated `f`-cofactorization node `F_0` (`1` node):** `L_f = 50` product/remainder tree + `N_sc * 16 KiB` link-page staging: **`F_0 <= 2^{62.7916}` B (`6.924` EiB `< 16` EiB)**.

## 2. Data Movement, Broadcast & Link-Page Charges

Every cross-node byte is explicitly charged:
- **Setup & broadcast (`EY` in `lists`):** Table builds for `a_tab` (`8 * Q` words) and 3-plane `B_TAB` (`3 * Z` words) plus `b_coord + b_init` (`16 B/cell` packed) broadcast via assembled `+ls64` `bcast_ls64` (`0.53125` Ir/word = `1.0625 <= 1.10` Ir/16B entry) to all `2^{36}` `L[k]` and `2^{35}` `C[s]` nodes (`1.10 * (2^{36} + 2^{35}) * |E_b|`), plus row metadata to `L[k]`.
- **Split Band-1a/1b `[2^{24}, 2^{39.0})` & Unsectored Lower-B2 `[2^{39.0}, 2^{43.25})`:** 1-hop 16 KiB split-growth link pages (`64 B`-aligned) from `L[k]` to `C[s]`; `C_LIST_B1 = 9.30` (`list_p1 5.50 + list_b1_p2 3.75 = 9.25`), `C_LIST_B2 = 15.05` (`5.50 + 1.23 * 7.75 = 15.0325` with dispatched 7-op `bfi` mirror-offset `list_b2_p2_w{8,4}_k{52,49}` and `B2_PREFIX_MULT = 1.23 >= 1.2221`), `lists <= 2^{78.477635}` u.
- **Lattice B2 `[2^{43.25}, 2^{61.50}]`:** 1-hop `16 KiB` direct pages (`emit9`, `[43.25, 47.0)`) and `143 MiB` (`18,743,296`-slot) epoch buffers (`emit8`, `[47.0, 61.50]`, `EMIT8_P_MIN = 2^{47.0} = 140,737,488,355,328`, `flush_amort = 0.005801 <= 0.006` via exact rational Abel summation over `K_st = 20` radial `Q(a)` strata with `+8` rows/stratum greedy rounding and true `b`-cell radius `R_B_MAX = 756.0`, giving `3 * Abel = 18,690,963 (half-space injectivity: E excludes -x, mapping 6 C_6 rotations {+-u_0,+-u_1,+-u_2} injectively into 3 cosets {+u_0,+u_1,+u_2}) <= 18,743,296` slots -> `s >= 1` on every `0.5`-bit band). Dummy sink `C[0]` is reset every `node_L2` (`<= 709,929` recs/reset `<< 18,743,296` slots in `ep_buf[0]`).

## 3. Other Single-Worker Working Sets (< 2^{64} B)

- **LA (`bw = (768, 32)`):** `mem_1own <= 2^{61.7444}` B `< 2^{64}` B (unchanged from `v46`).
- **Descent DF post-order boot root & ECM:** Retained DF root `|P| <= 2^{60.4664}` B, Karatsuba+sequential-NTT3 peak `4.2714*|P| <= 2^{62.5611}` B `< 2^{64}` B; Stage-2 Kronecker-NTT3 / BLS MPE ECM `<= 601.97 MiB` (unchanged from `v46`).
- **PT tables on `E_0`:** Per-orbit tables `<= 2^{41.31}` B + global tables `<= 2^{29.48}` B sit inside `E_0`'s `0.027` EiB (`2^{57.98}` B) headroom (`2^{-16.7}` of headroom).

## 4. Total Machine Storage (< 2^{99} B, pointwise) and Sensitivity

- Exact-rational `stor_bound.py` certificate: **`machine_total <= 2^{98.6197}` B `< 2^{100}` B** (`storage_cap_abort = 0.0`; max single-node RAM `2^{63.9976}` B `< 2^{64}` B).
- Sensitivity (`part="sensitivity"`): `plain_dickman_rho` `2^{81.812244}` (`exp_run 83.170695`); `conservative_lat_b2_plus10` `2^{82.840538}` (`84.198989`); `conservative_srt_030_cap` `2^{82.011672}` (`83.370123`); `flat_shared_arena_ref` `2^{81.993354}` (`83.351805`); `de_bruijn_tighter_cap` (`cap_scale = 0.80`) `2^{81.990128}` (`83.348579`).
