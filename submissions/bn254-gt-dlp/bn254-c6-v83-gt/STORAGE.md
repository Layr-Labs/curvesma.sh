# STORAGE.md: Exact-Rational C47 Storage, `q=8` Barrett `F`-Node & All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction`: `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=384.71<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=24,830,205,366,346<=2^{44.4972}` (`C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `CB1<=2^{48.4933}` B (`L=N_sc*CB1<=2^{92.9904}` B `<2^{94}` B).
- **Score nodes `C[a]` (`N_sc`):** `CB1`+`128 KiB` `P_a`+`1 MiB` outbox: **`C[a]<=2^{48.4933}` B**; block index `<=2^{10.50}<2^{26}`.
- **Emitter `E_0` (`1` node):** `8 B` `a_tab`+`8*N_sc` ptrs+`0.75` EiB `DUMMY_ARENA`+`8 B` `B_TAB`+64-shell `128 KiB` `P_a`+`32*|E_b^+|`+`1` TiB `isqrt`+`2` GiB `WHEEL_TABS`+`2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{62.5986}` B**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`lists_node_max<=2^{59.6547}` B)+`2^{57}` B scratch+metadata: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|`+`32 MiB` `g`-SRT (`L_g=8`, `496,456` B)+`1 GiB` queue: **`B[j]<=2^{52.4933}` B**.
- **`f`-cofactor `F_0` (`1` node, `q=8` precomputed-NTT cyclic-wraparound Barrett):** Holds full `F_NODE_SP=133,068,856,995,751,280` (`ceil(pbits(0,66.0,KH_F_CAP)/64)`), `L_f=51` tree (`B=7*2^{51}` limbs, 6-limb & 7-limb batches run sequentially), explicit `72*2^{54}` B Barrett NTT scratch (`24*2^{55}` precomputed `NTT(R)` + `24*2^{55}` working NTT + `24*2^{54}` precomputed `NTT(M)`), and `1 GiB` staging: **`F_0<=2^{63.9250}` B `<2^{64}` B** (`0.935 EB` headroom).

## 2. Movement, Handoff & Working Sets (`<2^{64}` B/node, Total `<=2^{93.2984}` B `<2^{94}` B)

- **Setup/Band-1 (`lists`):** `bcast_ls64` (`1.03125<=1.035`), `list_p1+16x list_b1_p2=6.3203<=6.33` (`P_B1_SPLIT=32, p_cut=36, p_lat=41`), sequential disjoint VA `256x b1_apply` (`1.251`), zero spin/WFE.
- **Band-2 (`[2^{41},2^{66.0}]`):** Band 2A `[41,62]` `EMIT8`/`EMIT9` (`V_lo=2^{88.00}`, `D<=0.98`, `e8_apply` `1.251`, `PT` `O_SCR` `512 KiB` reused in-place); Band 2B `[62,66]` direct `v43b`.
- **LA/Split/Descent/Boot:** LA (`bw=(512,24)` Gram) `<=2^{59.5987}` B; left-child single-tree `split` (`C=2^{48}`) `<=2^{63.6746}` B; Boot DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B), ECM `<=601.97 MiB`, PT `<=2^{41.31}` B; **`machine_total<=2^{93.2984}` B `<2^{94}` B** (`storage_cap_abort=0`).
