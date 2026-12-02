# STORAGE.md: Exact-Rational C47 Layout (`stor_bound.py`, `ok=True`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`)

`Fraction` proof: `DELTA=1/200>=EPS_OR_MAX=1/200`, `R_a=523.69<526.0<530.0=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=113,661,131,023,264=2^{46.6918}` (`C[0]` sink), `N_SEC=744`:
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** `<2^{64}` B/node (`1` Ir/ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{50.6980}` B, `ROW_VBASE+CB1<=2^{50.9048}<2^{52}<2^{64}` B). Live Shell-1 rows: `L=N_sc*CB1<=2^{97.3897}` B `<2^{98}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `0` B1 inbox + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox `<=2^{50.6980}` B (`1.6223` PiB); `2^{38}`-B block index `<=2^{12.6983}<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):** In-place `8 B` `a_tab` (`0.4691` EiB), `1.0` EiB `DUMMY_ARENA` (`21*2*|E_b^+|*8<=2^{59.0903}<2^{60}` B, `dummy_arena_ok=True`), 1-plane `8 B` `B_TAB` (`2.5574` EiB), 64-shell dual-mapped `P_a` (`54` inner `128 KiB` [`16,375` slots, `T_m=4,088`, `0x18000`] + `10` outer `64 KiB` [`8,183` slots, `T_m=2,040`, `0xC000`], `(N_sc+ceil(54*N_sc/64))*64 KiB<=11.9123` EiB), `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.999041}` B (`15.9894` EiB, `10.9 PiB` spare)**.
- **List nodes `L[k]` (`N_L=2^{30}`):** 0 staging: `15.0` EiB pool (`272,342,689<=2^{30}` shards, `lists_node_max_log2<=61.9852`) + `2^{57}` B scratch + `1072*SA<=0.0021` EiB -> **`L[k]<=2^{63.9191}` B (`15.1271` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` (`<=0.0254` EiB) + `22.7 KiB` S1 L1 + `32 MiB` S2 (`L_g=8`, `STAGEB_G_SP=2,026`, `497,392` B) + `1 GiB` queue -> **`B[j]<=2^{54.6980}` B**.
- **`f`-cofactor `F_0` (`F_NODES=1`, `L_f=51`):** Fixed dividend `P` of all primes `<=2^{32}` times `K_f`-split deg-1 primes in `(2^{32},2^{64}]` (`KH_F_CAP=0.08`, `J=F_NODE_SP=33,267,214,297,347,988` words `=0.2308` EiB from `pbits(0,64,KH_F_CAP)`, DF-built `<=4|P|=0.9234` EiB in `gtree`). `2^{51}` `7`-word `N_f` leaves -> `Z` of `r=7*2^{51}` words (`0.1094` EiB; `2^{71.6950}` `g`-smooth cands `=1,697,564` batches + 1 tail in `misc`). `P mod Z` (`J/r=2.1105<3`) takes `<=6.5*mul_F(2*(r+55))=6.235e20` Ir, over-charged `1.391x` by `3*mul_F(2*(J+55))=8.673e20` Ir (scratch `1.847` EiB); descends `L_f=51` + `1 GiB` staging -> **`F_0<=2^{63.9278}` B (`15.2182` EiB, `800.6 PiB` spare)**.

## 2. Data Movement, Broadcast & Synchronous Handoff

- **Setup (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` (`<=2^{69.4041}` u) explicit `(L[k],C[a])` TTBR switches.
- **Direct-Apply Band-1 `[2^{19},2^{44.00})`:** B1a/1b `C_LIST_B1=6.79`; B1c `[37.5,44.00)` contiguous `b_0`-chord (`2.3975<=2.50=C_LIST_B1C` Ir/pt, `7.3696<=7.45=DC_B1C` Ir/res, 0 dummy, `C_B1C_ROW=25.7`). 0 tail flushes (`lists<=2^{75.978635}`, `misc<=2^{74.282057}`).
- **Sync handoff:** (1) `L[k]->C[a]`: disjoint VA `[2^{48},2^{52})` vs `[2^{52},2^{52}+g)<2^{64}` (`b1_disjoint_va_ok=True`), 1 switch per `(k,a)`, `256x b1_apply/b1c_apply` (`1.251`). (2) `EMIT8` (`E_0->C[a]`, `[2^{44.0},2^{61.5}]`): `K_m` orbits/epoch (`p_overflow=0`), `emit8_lazy_flush_ls64` (`1.6719<=1.75` Ir/bucket; `80.96<=96.0` Ir/flush in `misc`) + `emit8_epoch_flush`. (3) `EMIT9`: bit-15 trigger (`4,089` slots), `<=0.008` + `128x lat_apply` (`<=1.268`). (4) `C[a]->B[j]->F_0`: `64*sf` in `cof`.

## 3. Working Sets, Total Storage, Sensitivity & Boot Root

- **LA (`bw=(768,32)`):** `<=2^{61.0937}` B; **Descent:** DF root `<=2^{60.4663}` B, peak `<=2^{62.5611}` B, ECM `<=601.97 MiB`; **PT on `E_0`:** `<=2^{41.31}` B (`<=2^{42}` B cap).
- **`stor_bound.py`:** **`machine_total<=2^{97.5143}` B `<2^{98}` B `<2^{100}` B** (max node `E_0<=2^{63.999041}` B `<2^{64}` B).
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `80.209016`, `conservative_lat_b2_plus10` `81.344667`, `conservative_srt_030_cap` `80.369374`, `flat_shared_arena_ref` `80.467777`, `de_bruijn_tighter_cap` `80.362479`.
- **Boot-Root 2-Gate ECM (`ADAPTIVE.md` §1.2):** Retains DF root `P=prod_{p<=2^{62.9375}} p` (`<=2^{60.4663}` B, peak `4.2714|P|<=2^{62.5611}` B). Kept vectors (`<=2^{1975}`) run Step A (`P mod |N_g|`, abort `C>2^{1265}`, `surv_per_lat=2.2913e-5`), Gate 1 (`b_mid=132.5, BOOT_KM=56`, abort `C_2>2^{800}`, `g2_surv=6.869e-8` under `H-EB0-2G`), Gate 2 (`n_A=164`: `<=12` A `<=2^{164}`, `<=1` B `<=2^{185}`), Step B (deferred Pollard-Strassen `<=2^{58.136}` Ir, charged `2^{59}` Ir), Steps C–E (`plan59` DAG).
