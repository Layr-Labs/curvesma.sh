# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Direct-Apply Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` Layout (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=404.82<R_A_MAX=435.0`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=35,245,519,831,138<=2^{45.0026}` (`C[0]` sink):
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Each node has `<2^{64}` B byte-addressed RAM (`1` Ir/scalar ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{49.0012}` B, `ROW_VBASE+CB1<2^{52}<2^{64}` B, `max_rec_addr_lt_2_52=True`). 1-plane `B_TAB` & Band-1 lists store `ROW_VBASE+b_off` (`+0` OOB sink), allowing bare `staddb`.
- **Live Shell-1 score rows:** `L=N_sc*CB1<=2^{94.0037}` B `<2^{95}` B.
- **Score nodes `C[a]` (`N_sc=35,245,519,831,138`):** `CB1` (`<=2^{49.0012}` B) + `0` Band-1 inbox + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{49.0012}` B**; `2^{38}`-B block index `<=2,050<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):**
  - In-place `8 B` `a_tab[pack_a]` + `8*N_sc` `&a_tab` list (`[slot_a+0]=&a_tab[pack_a]!=0`, `ptrs[]` deleted); OOB `a` maps to `DUMMY_ARENA` (`EMIT8`) or `DUMMY_SLOT+0x40` (`EMIT9`).
  - `0.75` EiB `DUMMY_ARENA` (`6<<57` B, `dummy_arena_ok=True`); 1-plane `8 B` `B_TAB[pack_b]` (`a_tab_8b_and_1plane_btab_ok=True`).
  - All-64-shell `128 KiB` dual-mapped `P_a` pages (`E8_INNER_SHELLS=64`, `16,375` slots, `T_m=4,088`, `64 KiB`-aligned).
  - Plus `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{62.8571}` B (`<16` EiB)**.
- **Per-band list nodes `L[k]` (`N_L=2^{27}`):** List pool cap `15.0` EiB (`30*2^{59}` B, `18,085,243<=2^{27}` shards, `lists_node_max<=2^{61.0740}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=ceil(pbits(0,19,0.16)/64)=1,908`, `496,456` B) + `1 GiB` queue: **`B[j]<=2^{53.0012}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988>=ceil(pbits(0,62,0.08)/64)`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` nodes + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` outer `(L[k],C[a])` TTBR switches.
- **Direct-Apply Band-1 `[2^{19},2^{42.0})`:** Half-range `x4` `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32.0`, `p_cut=37.0`, `C_B1C_ROW=25.7`).
- **Deterministic sequential synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; 0 spin/WFE/LDAXR/shared queue/bulk copy):**
  1. **Outer-`C[a]` / Inner-`p` Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)<2^{64}` (`b1_disjoint_va_ok=True`), `256x b1_apply`/`b1c_apply` (`1.250977<=1.251`).
  2. **All-64-Shell `EMIT8` (`E_0->C[a]`):** Eligible orbits (`p in [2^{42},2^{62}]`, `M_m<=cap-T_m+1`, `fl_o<=0.98`) batch `K_m=floor(12288/M_m)` orbits/epoch (`M_m=3*M_gs_ell_K(24)`, `p_overflow=0`); `emit8_lazy_flush` (`2.75` ops/bucket via `ld64b`+`ldr`) flushes active buckets (`>=4,088`) via `e8_sync_apply`+`256x e8_apply` (`1.251`), amortized over explicit current-geometry lower bound `I=2^{88.90}/p <= V_reg/p` (`e8_denom_le_current_pop_ok=True`; orbits with `D(I)>0.98` switch to `EMIT9`).
  3. **`EMIT9` fallback (`E_0->C[a]`):** `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008` Ir/leaf) calls `lat_sync_apply` (`128x lat_apply` `1.268` Ir/rec) and resets `[x2]=slot_a+0x40`.
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Single-Worker Working Sets (`<2^{64}` B) & Total Storage (`<2^{95}` B)

- **LA (`bw=(256,24)` Cauchy-Binet Gram):** `<=2^{59.2858}` B (incl. `M`, `M^T`, `alpha`, `24*32*N_M` buffer & `PM-Basis`); **Descent:** DF root `<=2^{60.1226}` B, peak `<=2^{63.1226}` B `<2^{64}` B, ECM `<=601.97 MiB`; **PT on `E_0`:** `<=2^{41.31}` B (`<=2^{42}` B cap incl. `64 MiB` `O_E3`).
- **`stor_bound.py`:** **`machine_total<=2^{94.1645}` B `<2^{95}` B `<2^{100}` B** (`storage_cap_abort=0.0`, max node `2^{63.9278}` B `<2^{64}` B).

## 3.5 Boot-Root Factor Recovery (3-Gate Progressive ECM, Steps A–E) (`ADAPTIVE.md` §1)

For uniform `e in [0,r-1]`, boot retains DF post-order root `P=prod_{p<=2^{62.5938}} p` (`<=2^{60.1226}` B, peak `<=2^{63.1226}` B `<2^{64}` B). Kept vectors (`|N_g(v)|<=2^{1975}`) run **3-Gate Progressive Boot ECM + Steps A–E** (`BOOT_2GATE_ON=BOOT_3GATE_ON=True`, `boot_3gate_ok=True`):
- **Step A (Gate-1):** Reduces `P mod |N_g(v)|` -> `S*C`; aborts if `C>2^{1300}` (`ea=[3,1300]`).
- **Gate-1.5 (`b_mid1=98.53125`, `BOOT_KM1=33`):** 1-rung T2 Suyama-12 ECM (`H-ECM,H-SEP>=0.60`) strips primes in `(2^{62.5938},2^{98.53125}]`, leaving `C_{1.5}`; aborts if `C_{1.5}>2^{1060}` (`BOOT_TAU15=1060.0`, under **`H-EB0-3G`**).
- **Gate-2 (`b_mid2=129.6771`, `BOOT_KM=59`):** Continues 1-rung T2 ECM to `2^{129.6771}`, leaving `C_2`; aborts if `C_2>2^{610}` (`BOOT_TAU2=610.0`, under **`H-EB0-3G`**).
- **Final ECM (`n_A=162.0208`):** Full ECM on `C_2<=2^{610}` + primality checks (`<=13` A-primes `<=2^{162.0208}`, `<=1` B-prime `<=2^{174}`, `sum(X_1+X_2+X_3+Y)<=1300`, `sum(X_2+X_3+Y)<=1060`, `sum(X_3+Y)<=610`).
- **Steps B–E:** Deferred Pollard-Strassen over `[1,2^{62.5938}]` (`<=2^{58.092}` Ir, charged `2^{59}` Ir) on accepted roots only, mapping ideals `(p,r_p)` into `plan59` + `2` single-step `(54.4,59.0)` bottom nodes (`R=72`, uniform `p0_floor=0.001`) to recover `x=(log_g(z_e)-e) mod r`.
