# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=432.55<433.0<465.0=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=52,318,164,377,909=2^{45.5724}`, `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node; `CB1<=2^{49.5738}` B; live rows `<=2^{95.1462}` B `<2^{98}` B; `C[a]<=2^{49.5738}` B (`blk<2^{26}`).
- **Emitter `E_0`:** `a_tab`+`1 EiB` `DUMMY`+`B_TAB`+`64x256 KiB` `EMIT8` (`32,759` slots, `T_m=8,184`)+`32|E_b^+|`+`isqrt`+`WHEEL`+`PT` (`2^{42}` B): **`E_0<=2^{63.785963}` B (`13.7939` EiB)**.
- **List `L[k]` (`2^{30}`):** `15 EiB` (`32,279,095` shards, `lists_node_max<=58.9760`)+`2^{57}` B+`1072*SA` -> **`L[k]<=2^{63.9190}` B**.
- **`B[j]` (`2^{16}`) & `F_0` (`L_f=51`):** **`B[j]<=2^{53.5738}` B** (S2 `L_g=8, 497,392` B); `F_NODE_SP=19,780,804,000,000,000` w -> **`F_0<=2^{63.8456}` B**.

## 2. Data Movement, Sync Handoff & Sensitivity

- **Setup/B1 (`[2^{19},2^{42.50})`):** `bcast_ls64` (`1.03125<=1.035`), B1a/1b `6.79`, B1c `[36.0,42.50)` (`2.4955<=2.50`, `7.3696<=7.37`; `lists<=2^{72.946015}`, `misc<=2^{68.891552}`). Sync handoff: `L[k]->C[a]` (`256x`, `1.251`), `EMIT8` (`1.6719<=1.75`), `EMIT9<=1.268`, `C[a]->B[j]->F_0` (`64*sf`); zero cross-owner `ls64` polling.
- **LA / Descent / Total:** Normal-eq LA `<=2^{59.1384}` B (`spmv<=2^{59.1129}, pm_basis<=2^{53.3048}`); Descent DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, ECM `<=573.84 MiB`; PT `<=2^{41.31}` B; **`machine_total<=2^{95.6593}` B `<2^{98}` B**.
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `77.301405`, `conservative_lat_b2_plus10` `78.271816`, `conservative_srt_030_cap` `77.429294`, `flat_shared_arena_ref` `77.503604`, `de_bruijn_tighter_cap` `77.404177`.
