# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, 2-Batch Stage-2 `F_0`, Band-1 (`N_L=2^{27}`) & `896 KiB` `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=250/10000=EPS_OR_MAX` (`2.50%`), `R_a=373.98<R_a*sqrt(1+DELTA)=378.63<R_A_MAX=379`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=16,702,457,353,001<=2^{43.9252}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{47.9182}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{91.8433}` B `<2^{92}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `896 KiB` (`14*64 KiB`) dual-mapped `P_a` + `1 MiB` outbox -> **`C[a]<=2^{47.9182}` B** (`<=969<2^{26}` `2^{38}`-B blocks).
- **Emitter `E_0` (`1` node):** `8 B` `a_tab` (`A6=(270,251,235,179,179,179)`) + `8*N_sc` `owner_head[]` + `0.125` EiB `DUMMY_ARENA` (`1<<57` B `>42*|E_b^+|*8`) + `2^{61}` B (`2^{45}` `64 KiB` pages) `EMIT9` slab + `8 B` `B_TAB` (`l=(359,334,312,238,238,238)`) + 64-shell `896 KiB` `P_a` (`114,679` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP` -> **`E_0<=2^{63.9720}` B (`<=2^{63.99}` B `<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`5,606,380<=2^{27}` shards, `lists_node_max<=2^{59.3941}` B) + `2^{57}` B scratch + `1072*SA` metadata -> **`L[k]<=2^{63.9189}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue -> **`B[j]<=2^{51.9182}` B**.
- **2-Stage `F_0` (`1` node, `F2_STAGE_ON=True`):** Stage-1 (`p<=2^{62.0}`, `L_1=50`, `F_NODE_SP=8,316,803,598,542,081`) + `F2_KS2=2` sequential Stage-2 batches on `(2^{62.0},2^{65.0}]` (`L_2=51`, `F2_CAP=198`, `F_NODE_SP_S2=33,267,214,200,527,652`) + `1 GiB` staging -> **`F_0<=2^{63.3793}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup/broadcast (`FR` in `lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31, p_cut=36, C_B1C_ROW=21.15, C_B1_ROW_RUN=4.13`); sequential `k=0..2^{27}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`).
- **Band-2 `EMIT8` (`896 KiB` `P_a`, `e8_owner_drain`+`e8_sync_apply`):** Each `C[a]` maps `[2^{48},2^{48}+CB1)` privately and dual-maps `896 KiB` `P_a` (`114,679` slots) with `E_0` (budgeted on both). Phase-1 (`E_0`): `T_s=floor((F_s-G+1)/M_s)` orbits (`p_overflow=0`, `G in {64..32760}`, DP `cap=57,339`). Phase-2 (`C[a]`): `e8_owner_drain` (`4.0` Ir empty; `25.25<=26.0` Ir/flush WC 7-hit tail). `C_flush(O)<=J_fix(O,G)+(26/G)*N_emit(O)`; `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{87.56}<V_reg`) cancels `1/p` (`D(O)>1.02` -> `EMIT9`).
- **Band-2 `EMIT9` (`64 KiB` Spill-List + Owner Drain, `verify_dist_handoff`, `hooks_used=0`, `e0_score_ram_mapped=False`):** `2^{61}` B slab (`65,536` B stride, `4,089` hits/page, `tbnz x0,#15`); Phase-1 `e9_spill_push` (`17` Ir) links full pages to `owner_head[a]`; Phase-2 `e9_owner_drain` drains via `apply_page` (`5,148` Ir/pg) + `e8_sync_apply` (`12.46` Ir/pg amortized at `N_sc=16.70T`) -> **`(15+17+5,148+12.46)/4,089=1.26986<=1.272` Ir/hit** (`12,777` hits, `0` leaks). Barriers `<<2^{48}` Ir in `misc`; survivor forwarding `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{93}` B) & 3-Gate Boot Steps A–E

- **LA (`bw=(512,32)` Gram):** `<=2^{59.3807}` B; **Descent:** DF root `<=2^{58.9456}` B, peak `<=2^{61.9456}` B, `6D+6D` `B_1` sieve `<=2^{78.06}` B (`<=1,092,189<2^{27}` list nodes), ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{92.4539}` B `<2^{93}` B** (`storage_cap_abort=0`, max node `2^{63.9720}` B).
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.4167}} p` (`<=2^{58.9456}` B, peak `<=2^{61.9456}` B). Uncapped Bareiss LLL (`P(Abort)===0`, WC `26,027,336,592<=26.5B` via `+ls64 _bareiss_swap_gen` + flow conservation, `H-EB3` `E[lll_ir]<=1.03B`) inspects only `v=B[0]` (`4,028/4,096` primitive, `|N_g|<=2^{1975}`), runs Gate-1 (`<=2^{1320}`), ECM gates `(24,1100.0)` and `(60,640.0)`, final ECM (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), and deferred Pollard-Strassen (`<=2^{57.997}` Ir, charged `2^{59}` Ir) into 1,036-node `plan59`+46-bin bottom band (`6D+6D` `B_1` descent) to recover `x=(log_g(z_e)-e) mod r`.
