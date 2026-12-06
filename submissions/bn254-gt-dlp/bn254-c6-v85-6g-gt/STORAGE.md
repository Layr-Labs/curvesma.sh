# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=389.44<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=24,830,205,366,346<=2^{44.4972}` (`C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.4933}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{92.9904}` B `<2^{94}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.4933}` B**; `2^{38}`-B block index `<=1,444<2^{26}`.
- **Emitter `E_0` (`1`):** `8 B` `a_tab` + `8*N_sc` ptrs + `0.75` EiB `DUMMY_ARENA` + `8 B` `B_TAB` + 64-shell `128 KiB` `P_a` (`16,375` slots) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{62.5986}` B**.
- **List `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B) + `2^{57}` B scratch + `1072*SA` meta: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.4933}` B**.
- **`f`-cofactor `F_0` (`1`):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Broadcast & Flush Charges

- **Broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32`, `p_cut=36`, `C_B1C_ROW=25.7`).
- **Sync handoff (0 spin/WFE/bulk copy):** (1) Band-1 sequential `k=0..2^{27}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`). (2) All-64-Shell `EMIT8` (`E_0->C[a]`): eligible orbits (`p in [2^{41},2^{63.5}]`, `M_s<=F_s-G+1`, `D(O)<=0.98`) batch `T_s=floor((F_s-G+1)/M_s)` orbits/epoch (`p_overflow=0`), `emit8_lazy_flush` (`2.75`) -> `e8_sync_apply` + `256x e8_apply` (`1.251`), deterministic `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)`, `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{88.25}<V_reg`, `e8_denom_le_current_pop_ok=True`). (3) `EMIT9` fallback: `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008`) -> `lat_sync_apply` (`1.268`). (4) Survivors (`C[a]->B[j]->F_0`): `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & 6-Gate Boot

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3440}` B; **Descent:** DF root `<=2^{58.9246}` B, peak `<=2^{61.9246}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.2984}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9278}` B).
- **6-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.3958}} p` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B); kept vectors run Gate-1 (`>2^{1340}` abort) + 5 progressive 1-rung T2 ECM gates (`72.1771/1278`, `79.3646/1203`, `94.9375/1058`, `110.5104/855`, `129.6771/615`, `H-EB0-6G`), final ECM to `163.2188`, deferred Pollard-Strassen (`<=2^{58.092}` Ir, charged `2^{59}` Ir) into 250-node `plan59`.