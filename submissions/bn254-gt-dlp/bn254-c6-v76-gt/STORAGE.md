# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `R_A_MAX=415`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=393.60>393.0` (`<415.0=R_A_MAX<448.0`), `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=26,676,192,731,343=2^{44.6006}`, `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node; `CB1<=2^{48.5973}` B; live rows `N_sc*CB1<=2^{93.1979}` B `<2^{95}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `128 KiB` `P_a` + `1 MiB` outbox `<=2^{48.5973}` B; block idx `<2^{26}`.
- **Emitter `E_0`:** `a_tab` + `1.0` EiB `DUMMY_ARENA` + `B_TAB` + 64/64 `256 KiB` `EMIT8` + `32|E_b^+|` + `isqrt` + `WHEEL_TABS` + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{62.9914}` B**.
- **List `L[k]` (`2^{30}`):** `15.0` EiB pool (`9,496,068<=2^{30}` shards, `lists_node_max_log2<=57.3115`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`2^{16}`):** `16|E_b^+|` + S1 + S2 (`L_g=8, 497,392` B) + `1 GiB` queue -> **`B[j]<=2^{52.5973}` B**.
- **`f`-cofactor `F_0` (`L_f=51, B_f=2^{62.0}`):** `F_NODE_SP=28e15` w (`>=27,974,281,255,485,808`), `2^{51}` `7`-w leaves -> **`F_0<=2^{63.8962}` B**.

## 2. Data Movement, Sync Handoff & Sensitivity

- **Setup/B1 (`[2^{19},2^{41.5})`):** `bcast_ls64` (`1.035`), B1a/1b `6.79`, B1c (`2.50, 7.37`; `lists<=2^{71.259939128}`, `misc<=2^{66.350514633}`). Sync handoff: `L[k]->C[a]` (`1.251`), `EMIT8` (`1.75`), `EMIT9<=1.268`, `C[a]->B[j]->F_0`; zero cross-owner `ls64` polling.
- **LA / Descent / Total:** LA `<=2^{59.1129}` B (`spmv<=2^{59.1110}, pm_basis<=2^{49.5268}`); Descent DF `<=2^{58.8413}` B, peak `<=2^{61.8413}` B, ECM `<=573.84 MiB`; PT `<=2^{41.31}` B; **`machine_total<=2^{94.6030}` B `<2^{95}` B**.
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `75.706205`, `conservative_lat_b2_plus10` `76.650010`, `conservative_srt_030_cap` `75.828504`, `flat_shared_arena_ref` `75.899781`, `de_bruijn_tighter_cap` `75.827512`.
