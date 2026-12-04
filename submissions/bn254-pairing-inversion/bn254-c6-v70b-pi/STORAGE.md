# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

- **Exact `Fraction` Proof (`stor_bound.py`):** `DELTA=1/200>=EPS_OR_MAX, R_a=449.07<465=R_A_MAX, Q_a,Q_b<=0.855, N_sc=52,318,164,377,909=2^{45.5724}, N_SEC=744`. Flat 64b RAM `<2^{64}` B/node (`1` Ir/ld/st), `ROW_VBASE=2^{48}`, `CB1<=2^{49.5738}` B (`N_sc*CB1<=2^{95.1462}` B).
  - **Score `C[a]` (`N_sc`):** `CB1` + `128 KiB` sync `P_a` + `1 MiB` outbox `<=2^{49.5738}` B (`<2^{26}` blocks).
  - **Emitter `E_0`:** `a_tab` + `1` EiB `DUMMY_ARENA` + `B_TAB` + 64x`256 KiB` `EMIT8` (`cp=32,759, T_m=8,184`) + `32|E_b^+|` + `isqrt` + `WHEEL_TABS` + `PT<=2^{42}` -> **`E_0<=2^{63.785963}` B**.
  - **List `L[k]` (`2^{30}`):** `15` EiB pool (`80,369,129<=2^{30}` shards, `lists_node_max<=60.2360`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9190}` B**.
  - **`B_coord` `B[j]` (`2^{16}`):** `<=2^{53.5738}` B (`L_g=8, 497,392` B S2). **`F_0` (`L_f=51, B_f=2^{63.50}`):** `<=2^{63.8689}` B.
- **Sync Handoff (Zero Cross-Owner `ls64` Polling):** `L[k]->C[a]` disjoint VA (`b1_apply`/`b1c_apply` `1.250977<=1.251`, `bcast_ls64` `1.03125<=1.035`); `EMIT8` (`p_overflow=0, <=1.75`); `EMIT9` (`<=0.008` + `<=1.268`); `C[a]->B[j]->F_0` (`64*sf`).
- **Total & Sensitivity:** Normal-Eq LA (`bw=(64,8)`) `<=2^{59.1348}` B (`spmv<=2^{59.1129}, pm_basis<=2^{53.0775}`); Descent DF `<=2^{59.9663}` B (`peak<=2^{62.9663}` B, ECM `<=573.84 MiB`); PT `<=2^{41.31}` B. **`machine_total<=2^{95.6593}` B `<2^{98}` B**. Sensitivity (`part="sensitivity"`): `plain_dickman_rho 77.751707`, `conservative_lat_b2_plus10 78.787949`, `conservative_srt_030_cap 77.895125`, `flat_shared_arena_ref 77.982069`, `de_bruijn_tighter_cap 77.876420`.
