# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=389.44<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=24,830,205,366,346<=2^{44.4972}`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `CB1<=2^{48.4933}` B (`<2^{52}`); live rows `L=N_sc*CB1<=2^{92.9904}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.4933}` B**; block index `<=1,444<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** `8 B` `a_tab`, `8*N_sc` ptrs, `0.75` EiB `DUMMY_ARENA`, `8 B` `B_TAB`, 64-shell `128 KiB` `P_a`, `32*|E_b^+|`, `1` TiB `isqrt` LUT, `2` GiB `WHEEL_TABS`, `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{62.5986}` B**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B) + `2^{57}` B scratch + `1072*SA`: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909`) + `1 GiB` queue: **`B[j]<=2^{52.4933}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32`, `p_cut=36`, `C_B1C_ROW=25.7`).
- **Sync handoff (0 spin/WFE/bulk copy):** Band-1 disjoint VA `256x b1_apply` (`1.251`); All-64-Shell `EMIT8` (`M_s<=F_s-G+1`, `D(O)<=0.98`, `emit8_lazy_flush` `2.75` -> `e8_sync_apply` + `256x e8_apply` `1.251`, `V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`); `EMIT9` fallback (`<=0.008` -> `lat_sync_apply` `1.268`). Survivor forwarding `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & Adaptive Local-Slab Descent

- **LA (`bw=(384,32)` Gram):** `<=2^{59.4014}` B; **Descent boot:** DF root `<=2^{58.9246}` B, peak `<=2^{61.9246}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **Adaptive Local-Slab Descent (`fd_bounds.py::verify_v77_local_slab_sieve`):** For every `R in plan59` (`R<=104`), exact `theta_3^d` counts certify adaptive `(k_fix,m_s)` slabs (`k_fix=0` for `R<=40`, `k_fix in {1,2,3}` for `42<=R<=104`) with per-slab node RAM `<=2^{63.500}` B `<2^{64}` B (cell array + `a_tab` + `b_tab`) and total machine RAM across all slabs `<=2^{79.824}` B `<<2^{93.2984}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.2984}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9278}` B).
- **3-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.3958}} p` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B). Kept vectors (`|N_g|<=2^{1975}`) run Gate-1 (`P mod |N_g|`, abort `>2^{1340}`), Gate-1.5 ECM to `b_mid1=88.9479` (abort `>2^{1090}`), Gate-2 ECM to `b_mid2=130.875` (abort `>2^{620}`), final ECM to `n_A=163.2188` (`<=13` A-primes, `<=1` B-prime `<=2^{174}`), then deferred Pollard-Strassen (`<=2^{58.092}` Ir, charged `2^{59}` Ir) into 250-node `plan59` to recover `x=(log_g(z_e)-e) mod r`.
