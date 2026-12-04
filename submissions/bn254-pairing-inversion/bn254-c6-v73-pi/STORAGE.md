# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=423.49>423.0` (`<465.0=R_A_MAX`), `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=52,318,164,377,909=2^{45.5724}`, `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node; `CB1<=2^{49.5738}` B; live rows `N_sc*CB1<=2^{95.1462}` B `<2^{98}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `128 KiB` sync `P_a` + `1 MiB` outbox `<=2^{49.5738}` B; block idx `<2^{26}`.
- **Emitter `E_0`:** `a_tab` + `1.0` EiB `DUMMY_ARENA` + `B_TAB` + 64/64 `256 KiB` `EMIT8` (`32,759` slots, `T_m=8,184`) + `32|E_b^+|` + `isqrt` + `WHEEL_TABS` + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.785963}` B (`13.7939` EiB)**.
- **List `L[k]` (`2^{30}`):** `15.0` EiB pool (`28,924,449<=2^{30}` shards, `lists_node_max_log2<=58.8205`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9190}` B (`15.1257` EiB)**.
- **`B_coord` `B[j]` (`2^{16}`):** `16|E_b^+|` + `22.7 KiB` S1 + `32 MiB` S2 (`L_g=8, 497,392` B) + `1 GiB` queue -> **`B[j]<=2^{53.5738}` B**.
- **`f`-cofactor `F_0` (`L_f=51, B_f=2^{63.75}`):** `F_NODE_SP=28,000,000,000,000,000` w (`>=27,974,281,255,485,808`), `2^{51}` `7`-w leaves -> **`F_0<=2^{63.8962}` B (`14.8893` EiB)**.

## 2. Data Movement, Sync Handoff & Sensitivity

- **Setup/B1 (`[2^{19},2^{42.50})`):** `bcast_ls64` (`1.03125<=1.035`), B1a/1b `6.79`, B1c `[36.0,42.50)` (`2.4955<=2.50`, `7.3696<=7.37`; `lists<=2^{72.785032}`, `misc<=2^{69.116796}`). Sync handoff: `L[k]->C[a]` (`256x`, `1.251`), `EMIT8` (`1.6719<=1.75`), `EMIT9<=1.268`, `C[a]->B[j]->F_0` (`64*sf`); zero cross-owner `ls64` polling.
- **LA / Descent / Total:** Normal-eq LA `<=2^{59.1324}` B (`spmv<=2^{59.1123}, pm_basis<=2^{52.9523}`); Descent DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, ECM `<=573.84 MiB`; PT `<=2^{41.31}` B; **`machine_total<=2^{95.6593}` B `<2^{98}` B**.
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `77.107775`, `conservative_lat_b2_plus10` `78.010678`, `conservative_srt_030_cap` `77.226471`, `flat_shared_arena_ref` `77.292868`, `de_bruijn_tighter_cap` `77.209557`.
