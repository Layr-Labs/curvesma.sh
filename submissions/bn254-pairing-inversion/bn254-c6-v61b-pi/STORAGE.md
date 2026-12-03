# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX=1/200`, `R_a=497.81<498.5<515.0=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=95,858,282,916,545=2^{46.4460}` (`C[0]` sink), `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node (`1` Ir/ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{50.4512}` B, `ROW_VBASE+CB1<2^{52}<2^{64}` B). Live Shell-1 rows: `L=N_sc*CB1<=2^{96.8972}` B `<2^{98}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `0` B1 inbox + `128 KiB` page-aligned synchronous handoff buffer `P_a` + `1 MiB` outbox `<=2^{50.4512}` B; block index `<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** `8 B` `a_tab` (`0.2488` EiB), `1.0` EiB `DUMMY_ARENA` (`<=2^{59.0903}<2^{60}` B, `dummy_arena_ok=True`), `8 B` `B_TAB` (`1.3577` EiB), all-64-shell `P_a` (`64/64` `128 KiB` [`16,375` slots, `T_m=4,088`, `0x18000`], `0` outer `64 KiB` shells), `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.759909}` B (`13.5471` EiB, `2.4529` EiB spare)**.
- **List nodes `L[k]` (`N_L=2^{30}`):** 0 staging: `15.0` EiB pool (`208,960,548<=2^{30}` shards, `lists_node_max_log2<=61.6091`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9191}` B (`15.1271` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `22.7 KiB` S1 L1 + `32 MiB` S2 (`L_g=8`, `STAGEB_G_SP=2,026`, `497,392` B) + `1 GiB` queue -> **`B[j]<=2^{54.4512}` B**.
- **`f`-cofactor `F_0` (`F_NODES=1`, `L_f=51`, `B_f=2^{63.75}`):** Eligible `f`-side prime product `P` (primes `<=2^{32}` times `K_f`-split deg-1 primes in `(2^{32},2^{63.75}]`, `KH_F_CAP=0.08`, `J=F_NODE_SP=27,974,281,255,485,808` words `=0.1941` EiB, DF-built `<=4|P|=0.7764` EiB in `gtree`). `2^{51}` `7`-word `N_f` leaves -> `Z` of `r=7*2^{51}` words (`0.1094` EiB). `P mod Z` (`J/r=1.7747<3`) over-charged conservatively by `3*mul_F(2*(J+55))` -> **`F_0<=2^{63.8961}` B (`14.8877` EiB, `1,139.0 PiB` spare)**.

## 2. Data Movement, Broadcast & Synchronous Handoff

- **Setup (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) + `128*|E_a|` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` explicit `(L[k],C[a])` switches.
- **Direct-Apply Band-1 `[2^{19},2^{44.00})`:** B1a/1b `6.79`; B1c `[37.5,44.00)` contiguous `b_0`-chord (`2.3975<=2.50` Ir/pt, `7.3696<=7.45` Ir/res, `C_B1C_ROW=25.7`; `lists<=2^{75.573813}`, `misc<=2^{73.448337}`).
- **Sync handoff:** (1) `L[k]->C[a]`: disjoint VA (`b1_disjoint_va_ok=True`), 1 switch/`(k,a)`, `256x b1_apply/b1c_apply` (`1.251`). (2) `EMIT8` (`E_0->C[a]`): `p_overflow=0`, `emit8_lazy_flush_ls64` (`1.6719<=1.75` Ir/bucket; `80.96<=96.0` Ir/flush in `misc`) + `emit8_epoch_flush`. (3) `EMIT9`: bit-15 (`4,089` slots), `<=0.008` + `128x lat_apply` (`<=1.268`). (4) `C[a]->B[j]->F_0`: `64*sf` in `cof`. Zero cross-owner `ls64` polling.

## 3. Working Sets, Total Storage, Sensitivity & Boot Root

- **LA (`bw=(768,32)`):** `<=2^{61.2337}` B; **Descent:** DF root `<=2^{59.8413}` B, peak `<=2^{62.8413}` B, ECM `<=573.84 MiB`; **PT:** `<=2^{41.31}` B (`<=2^{42}` B cap).
- **`stor_bound.py`:** **`machine_total<=2^{97.0696}` B `<2^{98}` B `<2^{100}` B** (max node `L[k]<=2^{63.9191}` B, `F_0<=2^{63.8961}` B, `E_0<=2^{63.759909}` B `<2^{64}` B).
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `79.460344`, `conservative_lat_b2_plus10` `80.530329`, `conservative_srt_030_cap` `79.613733`, `flat_shared_arena_ref` `79.704347`, `de_bruijn_tighter_cap` `79.601594`.
- **Boot-Root 2-Gate ECM (`48D O_{K_f}`):** DF root `P=prod_{p<=2^{62.3125}} p` (`<=2^{59.8413}` B, peak `<=2^{62.8413}` B). Full-ring `48D O_{K_f}` kept vectors (`|N_{K_f}(gamma)|<=2^{1691}`) run Step A (`C>2^{1120}` aborts, `surv_per_lat=1.5613e-5`), Gate 1 (`b_mid=125.25, BOOT_KM=60`, `C_2>2^{640}` aborts, `g2_surv=1.7076e-8` under `H-EB0-2G`), Gate 2 (`n_A=142.92`: `<=12` A `<=2^{142.92}`, `<=1` B `<=2^{165}`), Step B (`<=2^{58.136}` Ir charged `2^{59}` Ir), Steps C–E (`plan59`, side-`'f'` root).
