# STORAGE.md: C47 Layout (`stor_bound.py`, `ok=True`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=405.27>405.0` (`<420.0=R_A_MAX`), `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=28,635,154,682,663=2^{44.7029}`, `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node; `CB1<=2^{48.7000}` B; live rows `N_sc*CB1<=2^{93.4029}` B `<2^{98}` B.
- **Score `C[a]` (`N_sc`):** `CB1`+`128 KiB` `P_a`+`1 MiB` outbox `<=2^{48.7000}` B; block idx `<2^{26}`.
- **Emitter `E_0`:** `a_tab`+`1.0` EiB `DUMMY_ARENA`+`B_TAB`+64/64 `256 KiB` `EMIT8` (`32,759`, `T_m=8,184`)+`32|E_b^+|`+`isqrt`+`WHEEL_TABS`+`PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{62.998521}` B (`7.9918` EiB)**.
- **List `L[k]` (`2^{30}`):** `15.0` EiB pool (`15,305,257<=2^{30}` shards, `lists_node_max_log2<=57.9373`)+`2^{57}` B scratch+`1072*SA` -> **`L[k]<=2^{63.9190}` B (`15.1257` EiB)**.
- **`B_coord` `B[j]` (`2^{16}`):** `16|E_b^+|`+`22.7 KiB` S1+`32 MiB` S2 (`L_g=8, 497,392` B)+`1 GiB` queue -> **`B[j]<=2^{52.7000}` B**.
- **`f`-cofactor `F_0` (`L_f=51, B_f=2^{62.0}`):** `F_NODE_SP=28,000,000,000,000,000` w, `2^{51}` `7`-w leaves -> **`F_0<=2^{63.8962}` B (`14.8893` EiB)**.
- **Sync Handoff / LA / Descent / Total:** `bcast_ls64` (`1.035`), B1 `6.79`, B1c `[35.0,42.0)` (`2.50/7.37`, `lists<=2^{71.868658}`, `misc<=2^{66.962006}`); `L[k]->C[a]` (`1.251`), `EMIT8` (`1.75`), `EMIT9<=1.268`, zero cross-owner `ls64` polling. LA `<=2^{59.1147}` B (`spmv<=2^{59.1110}, pm_basis<=2^{50.4825}`); Descent DF `<=2^{59.9976}` B, peak `<=2^{62.9976}` B, ECM `<=573.84 MiB`; PT `<=2^{41.31}` B; **`machine_total<=2^{94.6839}` B `<2^{98}` B**.
- **Sensitivity:** `plain_dickman_rho` `76.155578`, `conservative_lat_b2_plus10` `77.120873`, `conservative_srt_030_cap` `76.283425`, `flat_shared_arena_ref` `76.358917`, `de_bruijn_tighter_cap` `76.282381`.
