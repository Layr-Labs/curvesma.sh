# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)
`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=376.11>369.0` (`<385.0=R_A_MAX`), `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=17,116,761,932,243=2^{43.9605}`, `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node; `CB1<=2^{47.9537}` B; live rows `N_sc*CB1<=2^{91.9142}` B `<2^{98}` B.
- **Score `C[a]` (`N_sc`):** `CB1`+`128 KiB` sync `P_a`+`1 MiB` outbox `<=2^{47.9537}` B; block idx `<2^{26}`.
- **Emitter `E_0`:** `a_tab`+`1.0` EiB `DUMMY_ARENA`+`B_TAB`+64x`256 KiB` `EMIT8`+`32|E_b^+|`+`isqrt`+`WHEEL_TABS`+`PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{62.5297}` B (`5.7744` EiB)**.
- **List `L[k]` (`2^{30}`):** `15.0` EiB pool (`5,568,232<=2^{30}` shards)+`2^{57}` B scratch+`1072*SA` -> **`L[k]<=2^{63.9189}` B**.
- **`B_coord` `B[j]` (`2^{16}`):** `16|E_b^+|`+S1+S2 (`L_g=8, 497,392` B)+`1 GiB` queue -> **`B[j]<=2^{51.9537}` B**.
- **`f`-cofactor `F_0` (`L_f=51, B_f=2^{63.25}`):** `F_NODE_SP=28e15` w, `2^{51}` `7`-w leaves -> **`F_0<=2^{63.8962}` B**.
- **Setup/B1 (`[2^{19},2^{41.0})`):** `bcast_ls64` (`1.03125`), B1a/1b `6.79`, B1c (`2.4955/7.3696`; `lists<=2^{70.551463135}`, `misc<=2^{67.307679878}`). Sync handoff: `L[k]->C[a]` (`1.251`), `EMIT8` (`1.6719`), `EMIT9<=1.268`, `C[a]->B[j]->F_0` (`64*sf`); zero cross-owner `ls64`.
- **LA / Descent / Total:** Normal-eq LA `<=2^{59.1151}` B (`spmv<=2^{59.1112}, pm_basis<=2^{50.5724}`); Descent DF `<=2^{58.8413}` B, peak `<=2^{61.8413}` B, ECM `<=573.84 MiB`; PT `<=2^{41.31}` B; **`machine_total<=2^{94.2399}` B `<2^{98}` B**.
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `75.827474`, `conservative_lat_b2_plus10` `76.454520`, `conservative_srt_030_cap` `75.903561`, `flat_shared_arena_ref` `75.941989`, `de_bruijn_tighter_cap` `75.898786`.
