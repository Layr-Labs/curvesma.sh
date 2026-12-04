# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX, R_a=449.07<450.0<465.0=R_A_MAX, Q_a,Q_b<=0.855, N_sc=52,318,164,377,909=2^{45.5724}, N_SEC=744`:
- **Flat 64b RAM (`ROW_VBASE=2^{48}`, `<2^{64}` B/node):** Each `C[a]` maps 1 Shell-1 row `CB1<=2^{49.5738}` B (`N_sc*CB1<=2^{95.1462}` B `<2^{98}` B); `C[a]<=2^{49.5738}` B.
- **Emitter `E_0`:** `a_tab` + `1.0` EiB `DUMMY_ARENA` + `B_TAB` + 64/64 `256 KiB` `EMIT8` (`32,759` slots, `T_m=8,184`) + `32*|E_b^+|` + `isqrt` + `WHEEL_TABS` + `PT_TABLES_CAP` (`2^{42}` B) -> **`E_0<=2^{63.785963}` B (`13.7939` EiB, `2.2061` EiB spare)**.
- **List `L[k]` (`N_L=2^{30}`):** `15.0` EiB pool (`83,974,228<=2^{30}` shards, `lists_node_max_log2<=60.3117`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9190}` B (`15.1257` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + S1 + S2 (`L_g=8, 497,392` B) + queue -> **`B[j]<=2^{53.5738}` B**.
- **`F_0` (`L_f=51, B_f=2^{63.50}`):** `KH_F_CAP=0.080, J=F_NODE_SP=23,523,473,000,000,000>=23,523,472,833,794,388` w -> **`F_0<=2^{63.8689}` B (`14.6097` EiB, `1.3903` EiB spare)**.
- **Sync Handoff (0 cross-owner `ls64` polling):** `L[k]->C[a]` (`bcast_ls64<=1.035`, `b1_apply=1.251`, `b1c=2.3975/7.3696`); `EMIT8` (`p_overflow=0, emit8_lazy_flush_ls64<=1.75`, flush `<=95.0` in `C_LAT_EMIT`); `EMIT9` (`<=0.008` + `128x lat_apply<=1.268`); `C[a]->B[j]->F_0` (`64*sf` in `cof`).
- **Total & Sensitivity:** LA `<=2^{59.4806}` B; Descent DF `<=2^{60.4663}` B, peak `<=2^{63.4663}` B, ECM `<=573.84 MiB`; PT `<=2^{41.31}` B. **`machine_total<=2^{95.6593}` B `<2^{98}` B**. Sensitivity: `plain_dickman_rho=78.490044`, `conservative_lat_b2_plus10=79.195445`, `conservative_srt_030_cap=78.578622`, `flat_shared_arena_ref=78.632961`, `de_bruijn_tighter_cap=78.577727`. Single-gate 12D boot (`BOOT_2GATE_ON=False`): `surv_per_lat=7.2306e-7`, Step B `<=2^{58.136}` charged `2^{59}` Ir once/win, `plan59` (`BA=2, D2=2, p0_floor=0.001, R_bot=74`).
