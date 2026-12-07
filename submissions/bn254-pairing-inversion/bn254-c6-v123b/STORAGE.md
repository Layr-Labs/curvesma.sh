# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{27}`), `512 KiB` `EMIT8`/`EMIT9` & Stage-4 (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX`, `R_a=385.63<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5432}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{93.0899}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `512 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.5432}` B**; block index `<=1,493<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{60}` B `EMIT9` spill slab + `64 KiB` `e8_out_q` + `8 B` `B_TAB` + 64-shell `512 KiB`-aligned `P_a` + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9929}` B**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`lists_node_max<=2^{59.6824}` B) + `2^{57}` B scratch + metadata: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`) + `1 GiB` queue: **`B[j]<=2^{52.5432}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31`, `p_cut=36`, 16B-desc 2-row `b1c_row` `15.13<=15.15`, `C_B1_ROW_RUN=4.13`), sequential disjoint VA `256x b1_apply`/`b1c_apply` (`1.251`).
- **Band-2 `EMIT8` (`512 KiB`-aligned `P_a`) & `EMIT9` (`64 KiB` spill-list, `0` hooks, `e0_score_ram_mapped=False`):** `E_0` scans `a_tab` via `ld64b` 16-owner `e8_scan16_trigger` (`1.4375` Ir/empty); triggered `C[a]` run `e8_owner_drain+e8_sync_apply` (`110.25<=112.0` Ir/flush). `EMIT9`: `e9_spill_push` (`17` Ir) + `e9_owner_drain` (`1.27619<=1.277` Ir/hit, `0` leaks).

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & Stage-4 4D-Owner/8D-Payload FP DAG

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3440}` B; **PT (Stage-1/2 only):** `<=2^{41.31}` B; **ECM:** `<=601.97 MiB`; **Boot DF root (`x_EA=61.4167`):** `<=2^{58.9455}` B retained (peak `<=2^{61.9455}` B `<2^{64}` B; all 7 `used_lbs|{x_ea}` product trees built sequentially in `By`).
- **`stor_bound.py`:** **`machine_total<=2^{93.3793}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9929}` B).
- **Stage-4 Multi-LB Band-D1 `6D+6D` & Table-Free 4D-Owner / 8D-Payload 12D FP (`exact_levels.py::verify_band_d1`, `R in [44..103]`, `0` PT tables):** Low primes `P<=2^{P_1}` run Band-D1 `6D+6D` radial prefix-slices (`ram_1p<=2^{45.843}` B at `R=103`). High primes `P in (2^{P_1},2^{lb_n}]` (`lb_n<=62.0`) run table-free 12D Euclidean FP over `L_P cap B_{12}(R)` with 4D-owner/8D-payload mixed-radix addressing (`S=2R+1<=207`): half-ball owners `<=9.18e8<2^{36}`, `a_tab<=2^{32.77}` B, 32 KiB buffers `<=2^{44.74}` B, per-owner 8D score array `<=207^8=2^{61.5479}` B `<2^{64}` B, total score RAM `<=2^{91.3218}` B `<2^{93.3793}` B machine cap, zero PT tables. Zero-abort `B[0]`-only 9-gate `4,096`-lattice boot feeds the 504-node Multi-LB FP DAG to recover `x=(log_g(z_e)-e) mod r`.
