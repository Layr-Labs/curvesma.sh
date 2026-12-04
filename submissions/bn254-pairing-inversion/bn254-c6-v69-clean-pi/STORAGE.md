# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=449.07<450.0<465.0=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=52,318,164,377,909=2^{45.5724}` (`C[0]` sink), `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node (`1` Ir/ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{49.5738}` B `<2^{52}<2^{64}` B); live rows `N_sc*CB1<=2^{95.1462}` B `<2^{98}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + 0 B1 inbox + `128 KiB` sync handoff `P_a` + `1 MiB` outbox `<=2^{49.5738}` B; block idx `<2^{26}`.
- **Emitter `E_0` (1 node):** `a_tab` + `1.0` EiB `DUMMY_ARENA` + `B_TAB` + 64/64 `256 KiB` `EMIT8` `P_a` (`32,759` slots, `T_m=8,184`) + `32*|E_b^+|` + `isqrt` (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.785963}` B (`13.7939` EiB)**.
- **List `L[k]` (`N_L=2^{30}`):** `15.0` EiB pool (`80,369,129<=2^{30}` shards, `lists_node_max_log2<=60.2360`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9190}` B (`15.1257` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `22.7 KiB` S1 + `32 MiB` S2 (`L_g=8`, `STAGEB_G_SP=2,026`, `497,392` B) + `1 GiB` queue -> **`B[j]<=2^{53.5738}` B**.
- **`f`-cofactor `F_0` (`L_f=51`, `B_f=2^{63.50}`):** `KH_F_CAP=0.080`, `J=F_NODE_SP=23,523,473,000,000,000` w, `2^{51}` `7`-w leaves -> **`F_0<=2^{63.8689}` B (`14.6097` EiB)**.

## 2. Data Movement & Synchronous Handoff

- **Setup (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) + `128*|E_a|` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` switches.
- **Direct-Apply B1 `[2^{19},2^{43.50})`:** B1a/1b (`P_B1_SPLIT=32.0`) `6.79`; B1c `[36.5,43.50)` `b_0`-chord (`2.3975<=2.50` Ir/pt, `7.3696<=7.45` Ir/res, `C_B1C_ROW=25.7`; `lists<=2^{74.149878}`, `misc<=2^{69.550549}`).
- **Sync handoff:** (1) `L[k]->C[a]`: disjoint VA, 1 switch/`(k,a)`, `256x b1_apply/b1c_apply` (`1.251`). (2) `EMIT8`: `p_overflow=0`, `256 KiB` mask (`0x30000/~0x3FFFF`, `T_m=8,184`), `emit8_lazy_flush_ls64` (`1.6719<=1.75`) + `emit8_epoch_flush`. (3) `EMIT9`: bit-15 (`4,089` slots), `<=0.008` + `128x lat_apply` (`<=1.268`). (4) `C[a]->B[j]->F_0`: `64*sf` in `cof`. Zero cross-owner `ls64` polling.

## 3. Total Storage, Sensitivity & `48D O_48` Boot Root

- **Zero-Schur `M_sw`-Direct Normal-Eq LA (`bw=(64,8)`, CSR `M_sw` + CSC `M_sw^T` + `S_sw` + `D_L, D_R` + dense `X`):** `<=2^{59.1348}` B (`spmv<=2^{59.1129}`, `pm_basis<=2^{53.0775}`); **Descent:** DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, ECM `<=573.84 MiB`; **PT:** `<=2^{41.31}` B (`<=2^{42}` B).
- **`stor_bound.py`:** **`machine_total<=2^{95.6593}` B `<2^{98}` B `<2^{100}` B** (`F_0<=2^{63.8689}`, `L[k]<=2^{63.9190}`, `E_0<=2^{63.785963}` B `<2^{64}` B).
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `77.849958`, `conservative_lat_b2_plus10` `78.837508`, `conservative_srt_030_cap` `77.985834`, `flat_shared_arena_ref` `78.067948`, `de_bruijn_tighter_cap` `77.954603`.
- **`48D O_48` Single-Gate Boot Root:** DF `<=2^{59.9663}` B (`peak<=2^{62.9663}` B); exact Rouché-certified `|N_{K_f}|<2^{1691}<<2^{1770}=crt_half`, single-gate `C>2^{1080}` (`surv_per_lat=1.9465e-6`), ECM (`143.792,169.0`), Step B (`<=2^{57.935}` charged `2^{59}` Ir once per winning boot relation), `plan59`.
