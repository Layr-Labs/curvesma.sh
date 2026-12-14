# STORAGE.md: Exact-Rational Node RAM (`< 2^64` B), Distributed Drain & Total Storage (`< 2^93` B)

## 1. Exact-Rational Node & Total RAM Certificate (`stor_bound.py`, `ok=True`)

Exact `Fraction` bounds (`DELTA = EPS_OR_MAX = 2.50%`, `R_a = 323.70 < R_a*sqrt(1+DELTA) <= 327.73 < 364`, `Q_a, Q_b <= 0.855`, `max_rows_per_Cs = 1`, `N_sc = 1 + Ha_EXACT = 13,157,303,891,781 <= 2^{43.5810}` with `C[0]` sink):
- **Flat 64-bit VA & `C[a]` (`N_sc`):** Every node `< 2^{64}` B (`1` Ir ld/st). `C[a]` maps Shell-1 `[2^{48}, 2^{48}+CB1)` (`CB1 <= 2^{47.5720} < 2^{52}` B), `1,088 KiB` `P_a`, and `1 MiB` outbox (`C[a] <= 2^{47.5720}` B; live rows `N_sc*CB1 <= 2^{91.1529}` B).
- **Emitter `E_0` (`<= 2^{63.9131} < 2^{64}` B):** `8 B` `a_tab` `(261,243,228,173,173,173)` + `8*N_sc` `owner_head[]` + `2^{57}` B `DUMMY_ARENA` + `2^{61}` B `EMIT9` slab + `8 B` `B_TAB` `(347,323,302,230,230,230)` + `1,088 KiB` `P_a` (`139,255` slots/owner) + `32*|E_b^+|` + `1 TiB` `isqrt` + `2 GiB` `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`.
- **List nodes `L[k]` (`N_L = 2^{27}`, `<= 2^{63.9189} < 2^{64}` B):** `15 EiB` list cap (`1,273,620 <= 2^{27}` shards at `p_lat = 40`, `lists_node_max <= 2^{57.3170}` B) + `2^{57}` B scratch + `1072*SA` + **`PS1 = 2^{38}` B (`275 GiB`) per-node sharded peel stack** (`2^{65}` B aggregate across `2^{27}` nodes for `log_reconstruct` singleton back-substitution on `<= 2^{56.98}` rows).
- **`B[j]` (`N_B = 2^{16}`, `<= 2^{51.5720}` B) & `F_0` (`<= 2^{63.3793} < 2^{64}` B):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g = 8, STAGEB_G_SP = 1,909`) + `1 GiB`; 2-stage `F_0` (`L_1=50, F_NODE_SP=8,316,803,598,542,081`; `F2_KS2=1, L_2=51, F2_CAP=198, F_NODE_SP_S2=33,267,214,200,528,652`).
- **Machine total:** **`machine_total <= 2^{92.0407} < 2^{93}` B** (`storage_cap_abort = 0`).

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup & Band-1 `[2^{19}, 2^{40})` (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125 <= 1.035` Ir/16B) to `N_L+N_B`, `128*|E_a|` `b_init(a)`, `N_L*(4.4*|E_a|+8.4*CR)`, `128*N_L*N_sc` TTBR switches; `list_p1` (`3.2695 <= 3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773 <= 5.78 = C_LIST_B1` (`P_B1_SPLIT=31, p_cut=35, C_B1C_ROW=21.15, C_B1_ROW_RUN=4.13`), `256x b1_apply` (`1.251`).
- **Band-2 `EMIT8` & `EMIT9` (`verify_dist_handoff`):** Phase-1 (`E_0`) emits `T_s = floor((F_s-G+1)/M_s)` orbits (`p_overflow = 0, G in {64..32760}, cap = 69,627`); Phase-2 (`C[a]`) runs `e8_owner_drain` (`4.0` empty; `25.25 <= 26.0` Ir/flush), routing `D(O) = p*J_fix/V_lo + 26/G > 1.02` (`V_lo = 2^{85.05}`) to `EMIT9` (`2^{61}` B slab, `4,089` hits/page, `hooks_used = 0, e0_score_ram_mapped = False`): `e9_spill_push` (`17` Ir) + `apply_page` (`5,148` Ir/pg) + `e8_sync_apply` (`9.82` Ir/pg) = **`(15+17+5,148+9.82)/4,089 = 1.26921 <= 1.272` Ir/hit** (`12,777` hits, `0` leaks). Barriers `<< 2^{48}` Ir in `misc`; forwarding `64*sf` in `cof`.

## 3. LA, Descent & `Cu = 46` Bernstein Boot Working Sets (`< 2^{64}` B/node)

- **Stage-3 LA (`bw=(256,32)` Gram):** `mem_1own <= 2^{59.3497}` B; Stage-2 PT `<= 2^{41.31}` B; ECM `<= 601.97 MiB`.
- **Stage-4 Descent (`6D+6D` `B_1` & Band-2 `EMIT9`):** Aligned 2-pass `B`-bucket footprint `L = 8*J*T + 80*U + 64*T <= 2^{79.99} <= 2^{80.0}` B for `R <= 117` (`max_lnodes = 4,161,083 < 2^{27}`). Band-2 (`kernels_desc.s`) reuses `C[a]`/`E_0` with sign-coupled `EMIT9` (`6.540T < N_sc` queues `<= 2^{58.58} << 2^{61}` B; `CB_desc <= 2^{42.6553} << CB1`; base-`210` `a_tab`/`b_tab` `<= 2^{49.29} << E_0`, `+2^{54}` Ir init in `misc`; `6.0+1.272+1.0 = 8.272 <= 8.3` Ir/hit).
- **`Cu = 46` Bernstein Boot Root (`<= 2^{62.19} < 2^{64}` B):** Holds `P = prod_{p <= 2^{61.4167}} p` (`<= 2^{58.9455}` B), `8*2^{58.9455}` B factor tree, plus **`Cu = 46`-level product/remainder tree** `(46+1)*31*8*2^{46} = 2^{59.51}` B over `2^{46}` `31`-limb (`248`-B, `<= 2^{1975}`) norms (`boot_root_bytes_log2 = 62.19 < 64.0`, `boot_dp_strip_ir = 73.73M`). Two boot+DAG runs on `iota(z), iota(g)` recover `x = VLog(iota(z))*VLog(iota(g))^{-1} mod r`.
