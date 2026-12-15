# STORAGE.md: Exact-Rational C47 Storage (`R_A_MAX=570`, Single-Pass `<2^{99}` B), 25-Emitter `E_0`, 32-Chunk `F_0` & `EMIT8`

## 1. Exact-Rational Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction`: `DELTA=250/10000` (`2.50%`), `Ra<=568.28<=569`, `(1+EPS_OR_MAX)*569^2<=(1+DELTA)*570^2` (`R_A_MAX=570`), `Q_a,Q_b<=0.875`. All `N_sc=1+Ha_EXACT=187,511,086,851,746<=2^{47.4140}` score nodes (`Dw=48`, `C[0]` sink) run **simultaneously in a single Band-1/Band-2 sieve pass** across `N_EMIT=25` emitters (zero duplicate Band-2 enumeration; 100% of `V_tot` & `N_sc` charged in total work; output relations are deterministically routed by `a`-slice index `sid % 5 != 0` Stage 1a vs `sid % 5 == 0` held-out Stage 1b):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Every node `<2^{64}` B; `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB0<=2^{48.7986}` B, `CB1<=2^{51.4231}` B); live `N_sc*CB1<=2^{98.8371}` B `<2^{99}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `1,088 KiB` `P_a` + `1 MiB` outbox -> `C[a]<=2^{51.4231}` B.
- **Emitters `E_0` (`N_EMIT=25`):** `a_tab` (`A6=(407,379,355,270,270,270)` inside existing `BC`/`BD`), `8*N_sc` `owner_head[]`, `A5=2^{61}` B `DUMMY_ARENA`, `2^{61}` B `EMIT9`, `B_TAB`, 64-shell `P_a` (`139,255` slots), `32*|E_b^+|`, `1` TiB `isqrt`, `2` GiB `WHEEL_TABS`, `2^{42}` B `PT_TABLES_CAP` -> `E_0<=2^{63.8539}` B.
- **List `L[k]` (`N_L=2^{27}`):** `13` EiB pool (`36,260,597<=2^{27}`, `lists_node_max<=2^{61.8742}` B) + `2^{57}` B scratch + `1072*SA` -> `L[k]<=2^{63.7146}` B.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909`) + `1 GiB` -> `B[j]<=2^{55.4231}` B.
- **2-Stage `F_0` (`1` node):** S1 (`p<=2^{62}`, `L_1=50`, `F_NODE_SP=8.32e15`) + `F2_KS2=32` S2 chunks (`(2^{62},2^{69}]`, `L_2=51`, `F2_CAP=207`, `F_NODE_SP_S2=3.33e16`) + `1 GiB` -> `F_0<=2^{63.3793}` B.

## 2. Movement, 2-Phase Drain & Working Sets (`<2^{64}` B)

- **Setup (`FR` in `lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035`), `128*|E_a|` `b_init`, `N_L*(4.4*|E_a|+8.4*CR)`, `128*N_L*N_sc` TTBR. Band-1 `[2^{19},2^{40})`: `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78`, disjoint VA, `256x b1_apply` (`1.251`).
- **Band-2 `EMIT8`/`EMIT9` (`verify_dist_handoff`, `hooks=0`, `e0_score_ram_mapped=False`):** Phase-1 (`E_0`) fills dual-mapped `1,088 KiB` `P_a` (`p_overflow=0`, `cap=69,627`); Phase-2 (`C[a]`) runs `e8_owner_drain` (`4.0/25.25<=26.0`). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{92.45}<<2^{94.8732}=V_tot`, `log2_V<=94.8732`, `>1.02` or `p>2^{64}` -> `EMIT9`). `EMIT9` `2^{61}` B slab (`4,089` hits/pg): `15+17` + `5,148`+`139.90` -> `e9_ir_per_hit<=1.3011<=1.31=C_LAT_APPLY` (`12,777` hits, `0` leaks).
- **LA / Descent / Total:** LA `mem_1own<=2^{62.2199}` B; Descent DF root `boot_root_retained_bytes<=2^{60.1539}` B, peak `boot_root_bytes<=2^{63.1539}` B, `6D+6D` `B_1` (`_D1_ROW_IR=152`) `<=2^{79.99}` B at `R=117`, B2 half-ball reuses `C[a]`/`E_0` via antipodal 2-queue `EMIT9` (`<=2^{59.37}` B `<<2^{61}` B, `CB_desc(a)<=2^{43.45}` B, `base-236` `a_tab`/`b_tab` `<=2^{50.2959}` B, `8.285<=8.30`), ECM `<=601.97 MiB`, S2 PT `<=2^{41.31}` B. **Total:** **`machine_total<=2^{98.8422}` B `<2^{99}` B `<2^{100}` B** (`storage_cap_abort=0`). Strictly-`B[0]`-only 3-gate boot (`BA=64.0`) feeds the 1,104-node `H4-FB` DAG.
