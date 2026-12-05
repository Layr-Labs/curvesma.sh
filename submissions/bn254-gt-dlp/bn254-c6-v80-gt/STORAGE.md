# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction`: `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=423.58<R_A_MAX=455`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=45,995,487,929,813<=2^{45.3866}` (`C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `CB1<=2^{49.3871}` B (`L=N_sc*CB1<=2^{94.7736}` B `<2^{95}` B).
- **Score nodes `C[a]` (`N_sc`):** `CB1`+`128 KiB` `P_a`+`1 MiB` outbox: **`C[a]<=2^{49.3871}` B**; block index `<=2^{11.39}<2^{26}`.
- **Emitter `E_0` (`1` node):** `8 B` `a_tab`+`8*N_sc` ptrs+`0.75` EiB `DUMMY_ARENA`+`8 B` `B_TAB`+64-shell `128 KiB` `P_a` (`16,375` slots)+`32*|E_b^+|`+`1` TiB `isqrt`+`2` GiB `WHEEL_TABS`+`2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.0828}` B**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`lists_node_max<=2^{61.4071}` B)+`2^{57}` B scratch+metadata: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|`+`32 MiB` `g`-SRT (`L_g=8`)+`1 GiB` queue: **`B[j]<=2^{53.3871}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`)+`1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Movement, Handoff & Working Sets (`<2^{64}` B/node, Total `<=2^{94.8701}` B `<2^{95}` B)

- **Setup/Band-1 (`lists`):** `bcast_ls64` (`1.03125<=1.035`), `list_p1` (`3.8047`)+`16x list_b1_p2` (`2.515625`)=`6.3203<=6.33` (`P_B1_SPLIT=32, p_cut=37, C_B1C_ROW=25.7`), sequential disjoint VA `256x b1_apply` (`1.251`), zero spin/WFE.
- **All-64-Shell `EMIT8`/`EMIT9`:** Eligible orbits (`p in [2^{42},2^{64.0}]`, `D(O)=p*J_fix/V_lo+98/G<=0.98`, `V_lo=2^{89.70}`) batch `T_s=floor((F_s-G+1)/M_s)` (`p_overflow=0`, `e8_apply` `1.251`); `EMIT9` fallback `<=0.008` -> `lat_sync_apply` (`1.268`). Forwarding `64*sf` in `cof`.
- **LA/Descent/Boot:** LA (`bw=(384,32)` Gram) `<=2^{59.5663}` B; Boot DF root `P=prod_{p<=2^{61.3958}} p` `<=2^{58.9246}` B (peak `<=2^{61.9246}` B), `P_known(<=54.4)` subtree `<=2^{51.9}` B (`2*EJ(54.4)+500*2^{log2_rels}` charged in `C1`), ECM `<=601.97 MiB`, PT `<=2^{41.31}` B; **`machine_total<=2^{94.8701}` B `<2^{95}` B** (`storage_cap_abort=0`).
