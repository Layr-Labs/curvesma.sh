# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX`, `R_a=486.17<487.0<515.0=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=95,858,282,916,545=2^{46.4460}` (`C[0]` sink), `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node (`1` Ir/ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{50.4512}` B `<2^{52}<2^{64}` B); live rows `N_sc*CB1<=2^{96.8972}` B `<2^{98}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + 0 B1 inbox + `128 KiB` sync handoff `P_a` + `1 MiB` outbox `<=2^{50.4512}` B; block idx `<2^{26}`.
- **Emitter `E_0` (1 node):** `a_tab` (`0.2488` EiB), `1.0` EiB `DUMMY_ARENA` (`<=2^{59.0903}<2^{60}` B), `B_TAB` (`1.3577` EiB), 64/64 `128 KiB` `P_a` (`16,375` slots, `T_m=4,088`, `0` 64 KiB shells), `32*|E_b^+|` + `isqrt` (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.759909}` B (`13.5471` EiB, `2.4529` EiB spare)**.
- **List `L[k]` (`N_L=2^{30}`):** `15.0` EiB pool (`185,371,824<=2^{30}` shards, `lists_node_max_log2<=61.4395`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9191}` B (`15.1271` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `22.7 KiB` S1 + `32 MiB` S2 (`L_g=8`, `STAGEB_G_SP=2,026`, `497,392` B) + `1 GiB` queue -> **`B[j]<=2^{54.4512}` B**.
- **`f`-cofactor `F_0` (`L_f=51`, `B_f=2^{64.00}`):** `KH_F_CAP=0.08`, `J=F_NODE_SP=33,267,214,297,347,988` words (`0.2308` EiB, DF `<=4|P|=0.9233` EiB in `gtree`), `2^{51}` `7`-word leaves -> `r=7*2^{51}` words (`0.1094` EiB); `P mod Z` (`J/r=2.1105<3`) over-charged `3*mul_F(2*(J+55))` -> **`F_0<=2^{63.9278}` B (`15.2180` EiB, `800.8 PiB` spare)**.

## 2. Data Movement & Synchronous Handoff

- **Setup (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) + `128*|E_a|` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` switches.
- **Direct-Apply B1 `[2^{19},2^{44.00})`:** B1a/1b `6.79`; B1c `[37.5,44.00)` `b_0`-chord (`2.3975<=2.50` Ir/pt, `7.3696<=7.45` Ir/res, `C_B1C_ROW=25.7`; `lists<=2^{75.389806}`, `misc<=2^{73.098267}`).
- **Sync handoff:** (1) `L[k]->C[a]`: disjoint VA, 1 switch/`(k,a)`, `256x b1_apply/b1c_apply` (`1.251`). (2) `EMIT8`: `p_overflow=0`, `emit8_lazy_flush_ls64` (`1.6719<=1.75`; flush `80.96<=96.0` in `misc`) + `emit8_epoch_flush`. (3) `EMIT9`: bit-15 (`4,089` slots), `<=0.008` + `128x lat_apply` (`<=1.268`). (4) `C[a]->B[j]->F_0`: `64*sf` in `cof`. Zero cross-owner `ls64` polling.

## 3. Total Storage, Sensitivity & Boot Root

- **LA (`bw=(768,32)` + fallback):** `<=2^{60.3983}` B; **Descent:** DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, ECM `<=573.84 MiB`; **PT:** `<=2^{41.31}` B (`<=2^{42}` B).
- **`stor_bound.py`:** **`machine_total<=2^{97.0696}` B `<2^{98}` B `<2^{100}` B** (`F_0<=2^{63.9278}`, `L[k]<=2^{63.9191}`, `E_0<=2^{63.759909}` B `<2^{64}` B).
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `79.263456`, `conservative_lat_b2_plus10` `80.226846`, `conservative_srt_030_cap` `79.398257`, `flat_shared_arena_ref` `79.477756`, `de_bruijn_tighter_cap` `79.393204`.
- **Single-Gate Boot-Root ECM (`48D` Order `O_48`):** DF `P=prod_{p<=2^{62.4375}} p` (`<=2^{59.9663}` B, peak `<=2^{62.9663}` B); kept vectors (`|N_{K_f}(gamma)|<2^{1691}`) run Step A (`C>2^{1065}` aborts, `surv_per_lat=8.6053e-7`), single-gate ECM (`n_A=144.9375, n_B=169`), Step B (`<=2^{57.935}` charged `2^{59}` Ir), Steps C–E (`plan59`, side-`'f'`).
