# STORAGE.md: Exact-Rational C47 1-Row/Score-Node, Direct-Apply B1 (`N_L=2^{30}`), 64-Shell `128 KiB` `EMIT8` & Single-Node `L_f=51` `F_0` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=EPS_OR_MAX=1/200`, `R_a=487.30<508<515=R_A_MAX`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=95,858,282,916,545=2^{46.4460}` (`C[0]` sink), `N_SEC=744`:
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Every node has `<2^{64}` B byte-addressed RAM (`1` Ir/ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{50.4512}` B, `ROW_VBASE+CB1<=2^{50.6936}<2^{52}<2^{64}` B, `max_rec_addr_lt_2_52=True`). 1-plane `B_TAB` & B1 lists store `ROW_VBASE+b_off` (`+0` OOB sink), allowing bare `staddb`.
- **Live Shell-1 rows:** `L=N_sc*CB1<=2^{96.8972}` B `<2^{98}` B.
- **Score nodes `C[a]` (`N_sc=95,858,282,916,545`):** `CB1` + `0` B1 inbox + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox -> **`C[a]<=2^{50.4512}` B (`1.3672` PiB)**; `2^{38}`-B block index `<=2^{12.4515}<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):** In-place `8 B` `a_tab[pack_a]` (`8*Q<=0.4691` EiB; valid `a` init/reset to `slot_a+0x40`, `[slot_a+0]=&a_tab[pack_a]!=0`, OOB `a` -> `DUMMY_ARENA` [`EMIT8`] or `DUMMY_SLOT+0x40` [`EMIT9`, 0 wakes]); **`1.0` EiB `DUMMY_ARENA` (`2^{60}` B)** (`21*2*|E_b^+|*8<=2^{58.8436}<2^{60}` B, `dummy_arena_ok=True`); 1-plane `8 B` `B_TAB[pack_b]` (`8*Z<=2.5575` EiB); **all-64-shell `128 KiB` `P_a` pages** (`E8_INNER_SHELLS=64`, `16,375` slots `[+0x40..+0x1FFF8]`, `T_m=4,088`, trigger `0x18000`, `2*N_sc*64 KiB<=10.8979` EiB, `64 KiB`-aligned for `EMIT9`); plus `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B) -> **`E_0<=2^{63.9038}` B (`14.9671` EiB `<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{30}`):** Direct-Apply B1 (`0` staging), pool cap `15.0` EiB across `278,597,519<=2^{30}` shards (`lists_node_max_log2<=62.0221`) + `2^{57}` B scratch + `1072*SA<=0.0017` EiB -> **`L[k]<=2^{63.9191}` B (`15.1268` EiB `<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` (`<=0.0214` EiB) + `22.7 KiB` S1 `g`-SRT (`154` FFD groups) + `32 MiB` S2 `g`-SRT (`L_g=13`, `21,814,168` B) + `1 GiB` queue -> **`B[j]<=2^{54.4512}` B**.
- **`f`-cofactor `F_0` (`F_NODES=1`, `L_f=51` Bernstein batch tree):** Fixed root `P=prod_{p<2^{64}} p` (`J=F_NODE_SP=33,267,214,297,347,988` words `=0.2308` EiB, `KH_F_CAP=0.08`, DF-built `<=4|P|=0.9234` EiB in `gtree`). `2^{51}` candidate norms `N_f` (`<=411.21b<7*64b`) form `Z` (`r=7*2^{51}` words `=0.1094` EiB; `2^{70.5417}` cands `=763,194` full batches + `1` tail batch in `misc`). Root `P mod Z` (`J/r=2.1105<3`) takes `<=6.5*mul_F(2*(r+55))=7.124e20` Ir, over-charged `1.390x` by `3*mul_F(2*(J+55))=9.904e20` Ir (scratch `8*max(J,r)*8=1.847` EiB), then descends `L_f=51` + `1 GiB` staging -> **`F_0<=2^{63.9278}` B (`15.2182` EiB `<16` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` (`<=2^{69.1584}` u) outer `(L[k],C[a])` TTBR switches.
- **Direct-Apply B1 `[2^{24},2^{44.5})`:** B1a/1b `[24,38)`: `16x list_p1`+`list_b1_p2` (`C_LIST_B1=6.79`); B1c `[38,44.5)` (unsectored, wheel-free): contiguous `b_0`-chord `+ls64` (`2.4955<=2.50` Ir/pt, `7.3696<=7.45` Ir/res, 0 dummy, `C_B1C_ROW=25.7`). 0 B1 tail flushes (`misc<=2^{73.095365}`, `lists<=2^{75.927788}`).
- **Deterministic sequential synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; 0 spin/WFE/LDAXR/bulk copy):** (1) **B1:** outer `C[a]` `[2^{48},2^{52})`, inner `p in L[k]` `[2^{52},2^{52}+g)<2^{64}`, 1 TTBR switch/`(k,a)`, `256x b1_apply`/`b1c_apply` (`<=1.251`); (2) **64-Shell `EMIT8`:** `p in [2^{44.5},2^{60.5}]`, `M_m<=12,288, fl_o<=0.98, K_m=floor(12,288/M_m)` (`p_overflow=0`), `emit8_lazy_flush_ls64` (`<=1.75` Ir/bucket skip, `<=96` Ir/flush in `misc`) + `emit8_epoch_flush`; (3) **`EMIT9`:** bit-15 trigger (`4,089` slots) -> `E9FLUSH`+`pt_flush_sync` (`15/4089<=0.008`) -> `lat_sync_apply`+`128x lat_apply` (`<=1.268`).
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{98}` B) & Sensitivity

- **Total:** `L+N_sc*P_a+N_L*S_L+N_B*B_j+E_0+F_0<=2^{97.0695}` B (`<2^{98}` B, `storage_cap_abort=0`); peak node `<=2^{63.9278}` B `<2^{64}` B (`ram_ok=True`).
- **Stage-3/LA/Boot (`1` node each):** Split `<=2^{59.5}` B; normal-equation BW `bw=(128,32)` (forward+CSR-transpose `M_prod`, dense 64-bit `X_top,Z` `<2^{49}` B, `PM-Basis` `2^{54}` B) `mem_1own<=2^{59.3909}` B `<2^{60}` B; Boot DF root `<=2^{60.4664}` B retained / `<=2^{62.5611}` B peak (`boot_root_bytes<=2^{63.4663}` B `<2^{64}` B).
- **Sensitivity (`part="sensitivity"` / `"dag_survivors"`):** `4x` boot survivors `79.575883`, `1/4` usable boot `79.590371`, `KNAP_ON=False` `80.205908`.
