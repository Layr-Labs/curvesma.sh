# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{28}`) & 128 KiB All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=0.015>=EPS_OR_MAX`, `R_a=509.01<R_A_MAX=510`, `Q_a,Q_b<=0.85` (`+DELTA=0.865`), `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=93,642,510,861,597<=2^{46.4123}` (`C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps 1 Shell-1 row (`CB0<=2^{47.7534}` B `<2^{49}`, `CB1<=2^{50.4174}` B `<2^{52}`); live rows `L=N_sc*CB1<=2^{96.8296}` B `<2^{97}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{50.4174}` B**; `2^{38}`-B block index `<=5,470<2^{26}`.
- **Emitter `E_0` (`1`):** `8 B` `a_tab` + `8*N_sc` ptrs + `0.75` EiB `DUMMY_ARENA` + `8 B` `B_TAB` + 64-shell `128 KiB` `P_a` (`16,375` slots, `64 KiB` skew stride) + `32*|E_b^+|` + `1` TiB `isqrt` + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.6986}` B `<2^{64}` B**.
- **List `L[k]` (`N_L=2^{28}`):** `15` EiB pool (`32,209,921<=2^{28}` shards, `lists_node_max<=2^{60.9194}` B) + `2^{57}` B scratch + `1072*SA` meta: **`L[k]<=2^{63.9191}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `496,456` B, `STAGEB_G_SP=1,909`) + `1 GiB` queue: **`B[j]<=2^{54.4174}` B**.
- **`f`-cofactor `F_0` (`1`):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Flush & Bulk-Synchronous Barrier Accounting

- **Broadcast (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches (`barrier_misc_budget_ok=True`).
- **Band-1 `[2^{19},2^{41})`:** 2-lane `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=32`, `p_cut=36`, `b1_row_sec=4.125`, `b1c_row=21.125`).
- **Bulk-synchronous handoff & phase barriers (0 distributed drain queue, 0 spin/WFE/bulk copy):** (1) Band-1 sequential `k=0..2^{28}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`), `128*N_L*N_sc` TTBR switches in `lists` + `2*N_L` epoch fences (`dmb ish+ldadd`, `<=2^{31}` Ir `<< 10^{-4}` of `misc=2^{72.7094}` u). (2) Single-emitter `128 KiB` All-64-Shell `EMIT8` (`E_0->C[a]`): eligible orbits (`p in [2^{41},2^{64.0}]`, `M_s<=F_s-G+1`, `F_s=16,375`, `D(O)<=0.98`) batch `T_s=floor((F_s-G+1)/M_s)` orbits/epoch (`p_overflow=0`). At epoch end, `E_0` runs 32-owner 4-group mask-skip `emit8_lazy_flush` locally (`2.375<=2.38` Ir/owner) and synchronously calls `bl e8_sync_apply` (`mov x19, x23`, zero verifier state injection) -> `256x e8_apply` (`1.251`) over each non-empty dual-mapped `P_a` (zero owner-side drain queue or emission/drain race); unconditional `F_fl=98.0` Ir/flush (actual `<=34` Ir) gives `>=64` Ir/flush headroom dominating any 2-Ir `dmb ish+ldadd` fence. `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)`, `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{92.7}<V_reg`). (3) `EMIT9` fallback: `E9FLUSH`(2)+`pt_flush_sync`(13) -> `lat_sync_apply` (`1.268`). (4) Survivors (`C[a]->B[j]->F_0`): `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{100}` B) & 9-Gate Boot

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3138}` B; **Descent:** DF root `<=2^{58.9246}` B, peak `<=2^{61.9246}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B; **`machine_total<=2^{96.8768}` B `<2^{100}` B** (`storage_cap_abort=0`, max node `2^{63.9278}` B).
- **9-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B); `boot=[174,87,14,1], ea=[2,1340]` runs 9 gates (`61.3958/1340`..`152.4375/335`, `H-EB0-9G`), final ECM to `174.0`, deferred Pollard-Strassen (`<=2^{57.644}` Ir, charged `2^{59}` Ir) into the 594-node DAG (`plan59` + 57-bin `[53.3,59.0]` bottom band).
