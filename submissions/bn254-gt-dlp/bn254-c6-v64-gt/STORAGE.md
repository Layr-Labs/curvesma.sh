# STORAGE.md: Exact-Rational C47 1-Row/Score-Node, Direct-Apply B1 (`N_L=2^{30}`), 64-Shell `128 KiB` `EMIT8` & Single-Node `L_f=51` `F_0` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=EPS_OR_MAX=1/200`, `R_a=457.48<508<515=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=95,858,282,916,545=2^{46.4460}` (`C[0]` sink), `N_SEC=744`:
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Every node has `<2^{64}` B byte-addressed RAM (`1` Ir/ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{50.4512}` B, `ROW_VBASE+CB1<=2^{50.6936}<2^{52}<2^{64}` B).
- **Live Shell-1 rows:** `L=N_sc*CB1<=2^{96.8972}` B `<2^{98}` B. **Score nodes `C[a]`:** `C[a]<=2^{50.4512}` B (`1.3672` PiB), `2^{38}`-B block index `<=2^{12.4515}<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):** In-place `8 B` `a_tab` (`0.4691` EiB), `1.0` EiB `DUMMY_ARENA` (`2^{58.8436}<2^{60}` B), `B_TAB` (`2.5575` EiB), all-64-shell `128 KiB` `P_a` pages (`10.8979` EiB), plus `32*|E_b^+|`, LUT, wheel & PT tables -> **`E_0<=2^{63.9038}` B (`14.9671` EiB `<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{30}`):** Direct-Apply B1 (`0` staging), pool cap `15.0` EiB across `89,219,281<=2^{30}` shards (`lists_node_max_log2<=60.3944`) + `2^{57}` B scratch + `1072*SA` -> **`L[k]<=2^{63.9191}` B (`15.1268` EiB `<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` (`<=0.0214` EiB) + `22.7 KiB` S1 `g`-SRT (`154` groups) + `32 MiB` S2 `g`-SRT cap (`P_min=19, L_g=8, STAGEB_G_SP=2,100`, `501,312` B `<<32 MiB`) + `1 GiB` queue -> **`B[j]<=2^{54.4512}` B**.
- **`f`-cofactor `F_0` (`F_NODES=1`, `L_f=51` Bernstein tree):** Fixed root `P=prod_{p<2^{64}} p` (`J=F_NODE_SP=33,267,214,297,347,988` words `=0.2308` EiB, DF-built `<=4|P|=0.9234` EiB in `gtree`). `2^{51}` candidate norms `N_f` (`<=406.84b<7*64b`) form `Z` (`r=7*2^{51}` words `=0.1094` EiB; `2^{70.06}` cands `=546,000+` full batches + `1` tail batch in `misc`). Root `P mod Z` over-charged `1.390x` by `3*mul_F(2*(J+55))` (signed R4 NTT `31.50` -> `CF=1,979,096.6` Ir) -> **`F_0<=2^{63.9278}` B (`15.2182` EiB `<16` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` (`<=2^{69.1584}` u) outer `(L[k],C[a])` TTBR switches.
- **Direct-Apply B1 `[2^{19},2^{43.5})`:** B1a/1b `[19,36.5)` (`C_LIST_B1=6.79`); B1c `[36.5,43.5)` contiguous `b_0`-chord `+ls64` (`2.4955<=2.50` Ir/pt, `7.3696<=7.45` Ir/res, `C_B1C_ROW=25.7`). 0 B1 tail flushes (`misc<=2^{71.792732}`, `lists<=2^{74.340858}`).
- **Deterministic sequential synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; 0 spin/WFE/LDAXR/bulk copy):** B1 (`256x b1_apply<=1.251`), 64-Shell `EMIT8` (`emit8_lazy_flush_ls64<=1.75` Ir/bucket skip, `<=96` Ir/flush), `EMIT9` (`<=1.268`). Survivor forwarding (`C[a]->B[j]->F_0`): `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{98}` B) & Sensitivity

- **Total:** `L+N_sc*P_a+N_L*S_L+N_B*B_j+E_0+F_0<=2^{97.0696}` B (`<2^{98}` B, `storage_cap_abort=0`); peak node `<=2^{63.9278}` B `<2^{64}` B (`ram_ok=True`).
- **Stage-3/LA/Boot/Descent (`1` node each):** Split `<=2^{59.5}` B; normal-equation BW `bw=(128,32)` `mem_1own<=2^{59.3789}` B `<2^{60}` B; Boot DF root `<=2^{59.9977}` B retained (`boot_root_bytes<=2^{62.9977}` B `<2^{64}` B); Descent `d<=8` flat-slice array `(2R+1)^8<=197^8=2^{60.98}` B `<2^{64}` B.
- **Sensitivity (`part="sensitivity"` / `"dag_survivors"`):** `4x` boot survivors `78.212714`, `1/4` usable boot `78.208991`, `2x` DAG survivors `78.188644`, `KNAP_ON=False` `78.437776`.
