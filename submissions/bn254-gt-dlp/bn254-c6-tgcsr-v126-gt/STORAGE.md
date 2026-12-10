# STORAGE.md: C47 1-Row-Per-Score-Node, 2-Stage `F_0`, Band-1 (`N_L=2^{27}`) & `448 KiB` `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage (`stor_bound.py`, `ok=True`)

`DELTA=250/10000=EPS_OR_MAX` (`2.50%`), `R_a=313.44<R_A_MAX=330`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=7,376,266,803,617<=2^{42.7461}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Nodes `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps 1 Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{46.7320}` B `<2^{52}`). Live: `L=N_sc*CB1<=2^{89.4780}` B `<2^{92}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual `P_a` + `1 MiB` outbox -> **`C[a]<=2^{46.7320}` B** (`<=426<2^{26}` `2^{38}`-B blocks).
- **`E_0` (`1`):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B (`2^{45}` `64 KiB` pgs) `EMIT9` + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` (`57,335` slots) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP` -> **`E_0<=2^{63.0288}` B**.
- **`L[k]` (`N_L=2^{27}`):** `15` EiB pool (`2,378,617<=2^{27}` shards, `lists_node_max<=2^{58.2071}` B) + `2^{57}` B scratch + `1072*SA` meta -> **`L[k]<=2^{63.9189}` B**.
- **`B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue -> **`B[j]<=2^{50.7320}` B**.
- **2-Stage `F_0` (`1`, `F2_STAGE_ON=True`):** Stage-1 (`p<=2^{62}`, `L_1=50`, `F_NODE_SP=8,316,803,598,542,081`) + `F2_KS2=2` Stage-2 `(2^{62},2^{64}]` (`L_2=51`, `F2_CAP=198`, `F_NODE_SP_S2=23,523,472,752,378,516>=16,633,607,100,263,826`) + `1 GiB` -> **`F_0<=2^{63.2924}` B**.

## 2. Movement, Broadcast & 2-Phase Distributed Drain

- **Setup (`EY` in `lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBRs.
- **Band-1 `[2^{19},2^{41})`:** 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31, p_cut=36, C_B1C_ROW=21.15, C_B1_ROW_RUN=4.13`); sequential `k`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`).
- **`EMIT8` (`448 KiB` `P_a`, `e8_owner_drain`+`e8_sync_apply`):** `C[a]` maps `[2^{48},2^{48}+CB1)` privately and shares `448 KiB` `P_a` (`57,335` slots) with `E_0`. Phase-1: `T_s=floor((F_s-G+1)/M_s)` (`p_overflow=0`, `G in {64..16376}`). Phase-2: `e8_owner_drain` (`4.0` empty; `25.25<=26.0` WC 7-hit tail). `C_flush(O)<=J_fix(O,G)+(26/G)*N_emit(O)`; `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{84.50}<V_reg`) cancels `1/p` (`D(O)>1.02` -> `EMIT9`).
- **`EMIT9` (`64 KiB` Spill-List, `verify_dist_handoff`, `hooks_used=0`, `e0_score_ram_mapped=False`):** `2^{61}` B slab (`65,536` B stride, `4,089` hits/pg, `tbnz x0,#15`); `e9_spill_push` (`17` Ir) + `e9_owner_drain` (`apply_page` `5,148` + `e8_sync_apply` `19.17`) -> **`(15+17+5,148+19.17)/4,089=1.27150<=1.272` Ir/hit** (`12,777` hits, `0` leaks). Barriers `<<2^{48}` Ir (`misc`); survivor fwd `64*sf` (`cof`).

## 3. Working Sets (`<2^{64}` B), Total (`<2^{92}` B) & Boot

- **LA (`bw=(256,32)` Gram+`TG-CSR`):** `<=2^{59.3509}` B. **Descent:** DF root `<=2^{58.9455}` B (peak `<=2^{61.9455}` B), `6D+6D` `B_1` `<=2^{76.14}` B (`<=289,727<2^{27}` nodes), zero-PT pulled-back exact-Q32 12D FP-DFS Band-2 `<2 KiB`, ECM `<=601.97 MiB`. **PT (Stage-1/2 only):** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{91.3713}` B `<2^{92}` B** (`storage_cap_abort=0`, max node `2^{63.9189}` B).
- **Zero-Abort `B[0]`-Only Boot (`BA=6.0`, `ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.4167}} p` (`<=2^{58.9455}` B, peak `<=2^{61.9455}` B). Uncapped Bareiss (`P(Abort)===0`, `_bareiss_swap_gen` `28,998,985,006<=41B`, scalar `40,692,920,651<=41B`, `H-EB3` `1.56B`) inspects `v=B[0]` (`4,028/4,096` prim., `|N_g|<=2^{1975}`), Gate-1 (`<=2^{1320}`), ECM `(24,1100.0)`/`(60,640.0)`, ECM (`<=13` A, `<=1` B `<=2^{175}`), PS (`<=2^{57.997}` chg `2^{59}`), `1,036`-node `plan59`+46-bin (`6D+6D` `B_1` + zero-PT pulled-back exact-Q32 12D FP-DFS Band-2) -> `x=(log_g(z_e)-e) mod r`.
