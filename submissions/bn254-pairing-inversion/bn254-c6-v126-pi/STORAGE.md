# STORAGE.md: Exact-Rational C47 Storage (`R_A_MAX=364`, `<2^{93}` B Total), Single-Batch Stage-2 `F_0` & `1,088 KiB` `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=250/10000=EPS_OR_MAX` (`2.50%`), `R_a=323.70<R_a*sqrt(1+DELTA)<=327.73<R_A_MAX=364`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=13,157,303,891,781<=2^{43.5810}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{47.5720}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{91.1529}` B `<2^{92}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `1,088 KiB` (`17*64 KiB`) dual-mapped `P_a` + `1 MiB` outbox -> **`C[a]<=2^{47.5720}` B** (`<=762<2^{26}` `2^{38}`-B blocks).
- **Emitter `E_0` (`1` node):** `8 B` `a_tab` (`A6=(261,243,228,173,173,173)`) + `8*N_sc` `owner_head[]` + `0.125` EiB `DUMMY_ARENA` (`1<<57` B) + `2^{61}` B `EMIT9` slab + `8 B` `B_TAB` (`l=(347,323,302,230,230,230)`) + 64-shell `1,088 KiB` `P_a` (`139,255` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP` -> **`E_0<=2^{63.9131}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`1,273,620<=2^{27}` shards at `p_lat=40`, `lists_node_max<=2^{57.3170}` B) + `2^{57}` B scratch + `1072*SA` metadata -> **`L[k]<=2^{63.9189}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue -> **`B[j]<=2^{51.5720}` B**.
- **2-Stage `F_0` (`1` node, `F2_STAGE_ON=True`):** Stage-1 (`p<=2^{62}`, `L_1=50`, `F_NODE_SP=8.32e15`) + **`F2_KS2=1`** single Stage-2 batch (`(2^{62},2^{64}]`, `L_2=51`, `F2_CAP=198`, `F_NODE_SP_S2=3.33e16`) + `1 GiB` staging -> **`F_0<=2^{63.3793}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup/broadcast (`FR` in `lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{40})`:** 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31, p_cut=35`); sequential `k=0..2^{27}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`).
- **Band-2 `EMIT8` (`1,088 KiB` `P_a`) & `EMIT9` (`64 KiB` Spill-List, `verify_dist_handoff`, `hooks_used=0`, `e0_score_ram_mapped=False`):** `C[a]` maps `[2^{48},2^{48}+CB1)` privately and dual-maps `1,088 KiB` `P_a` with `E_0`. Phase-1 (`E_0`): `T_s=floor((F_s-G+1)/M_s)` orbits (`p_overflow=0`, `G in {64..32760}`, DP `cap=69,627`); Phase-2 (`C[a]`): `e8_owner_drain` (`4.0` empty; `25.25<=26.0` WC). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{85.05}<V_reg`, `>1.02` -> `EMIT9`). `EMIT9` `2^{61}` B slab (`4,089` hits/pg): `e9_flush_wrap`/`e9_spill_push` (`15`+`17`) + `e9_owner_drain` (`5,148` body + `9.82` amortized) -> **`1.26921<=1.272` Ir/hit** (`12,777` hits, `0` leaks). Barriers in `misc`; survivor forwarding `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{93}` B) & 3-Gate Boot

- **LA (`bw=(256,32)` Gram):** `<=2^{59.3497}` B; **Descent:** DF root `<=2^{58.9456}` B, peak `<=2^{61.9456}` B, `6D+6D` `B_1` sieve (`_D1_ROW_IR=152`) `<=2^{79.99}` B at `R=117` (`<=2^{78.0106}` B at max `plan59` `R=104`, `1,056,306` list nodes; `<=4,161,048<2^{27}` at `R=117`), Band-2 12D half-ball reuses `C[a]`/`E_0` with antipodal 2-queue `pos`/`neg` `EMIT9` (`6.54e12<N_sc=13.157e12` queues, `<=2^{58.58}` B `<<2^{61}` B slab, `off(-b)=off(+b)^1`, `CB_desc(a)<=2^{42.6553}` B `<<CB1`, base-`210` `a_tab`/`b_tab` each `<=2^{49.2856}` B, init `+2^{54}` Ir in `misc`, `8.272<=8.30` Ir/hit WC), ECM `<=601.97 MiB`; **Stage-2 PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{92.0407}` B `<2^{93}` B** (`storage_cap_abort=0`, max node `<=2^{63.9189}` B).
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`ADAPTIVE.md` §1):** Uncapped `11/40->9/10` Bareiss LLL (`P(Abort)===0`, `FIX_LLL=41B`, `C_LLL_EB=1.56B`) inspects exclusively `v=B[0]`, runs Gate-1 (`N_{>61.4167}<=2^{1320}`), 2 interior ECM gates `(24,1100.0)` and `(60,640.0)` (`c_boot=96, BA=4.0, sc=2 KNAP-SG`), final ECM (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), and deferred Step B (`<=2^{57.998}` Ir, charged `2^{59}` Ir) into the 1,036-node DAG (`_D1_ROW_IR=152`) to recover `x=(log_g(z_e)-e) mod r`.
