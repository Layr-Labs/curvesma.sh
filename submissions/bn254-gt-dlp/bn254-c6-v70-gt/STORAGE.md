# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Direct-Apply Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` Layout (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=423.58<R_A_MAX=455.0`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=45,995,487,929,813<=2^{45.3866}` (`C[0]` sink):
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Each node has `<2^{64}` B byte-addressed RAM (`1` Ir/scalar ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{49.3871}` B, `ROW_VBASE+CB1<2^{52}<2^{64}` B, `max_rec_addr_lt_2_52=True`). 1-plane `B_TAB` & Band-1 lists store `ROW_VBASE+b_off` (`+0` OOB sink), allowing bare `staddb`.
- **Live Shell-1 score rows:** `L=N_sc*CB1<=2^{94.7737}` B `<2^{95}` B.
- **Score nodes `C[a]` (`N_sc=45,995,487,929,813`):** `CB1` (`<=2^{49.3871}` B) + `0` Band-1 inbox + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{49.3871}` B**; `2^{38}`-B block index `<=2,679<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):** In-place `8 B` `a_tab[pack_a]` + `8*N_sc` `&a_tab` list; `0.75` EiB `DUMMY_ARENA` (`6<<57` B); 1-plane `8 B` `B_TAB[pack_b]`; all-64-shell `128 KiB` dual-mapped `P_a` pages (`E8_INNER_SHELLS=64`, `16,375` slots, `T_m=4,088`); `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.0828}` B (`<16` EiB)**.
- **Per-band list nodes `L[k]` (`N_L=2^{27}`):** List pool cap `15.0` EiB (`22,924,166<=2^{27}` shards, `lists_node_max<=2^{61.4071}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909`) + `1 GiB` queue: **`B[j]<=2^{53.3871}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`, supporting both 6-limb `CW6` and 7-limb `CW` batches) + `1 GiB` staging: **`F_0<=2^{63.9278}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` nodes + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` outer `(L[k],C[a])` TTBR switches.
- **Direct-Apply Band-1 `[2^{19},2^{42.0})`:** `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32.0`, `p_cut=37.0`, `C_B1C_ROW=25.7`).
- **Deterministic sequential synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; 0 spin/WFE/LDAXR/shared queue/bulk copy):** Outer-`C[a]` / Inner-`p` Band-1 (`256x b1_apply`, `1.251`), all-64-shell `EMIT8` (`emit8_lazy_flush`, `2.75`, `p_overflow=0`), `EMIT9` fallback (`<=0.008` Ir/leaf), survivor forwarding (`64*sf` in `cof`).

## 3. Single-Worker Working Sets (`<2^{64}` B) & Total Storage (`<2^{95}` B)

- **LA (`bw=(640,40)` Cauchy-Binet Gram):** `<=2^{59.5664}` B; **Descent:** DF root `<=2^{59.9976}` B, peak `<=2^{62.9976}` B `<2^{64}` B, ECM `<=601.97 MiB`; **PT on `E_0`:** `<=2^{41.31}` B (`<=2^{42}` B cap).
- **`stor_bound.py`:** **`machine_total<=2^{94.8701}` B `<2^{95}` B `<2^{100}` B** (`storage_cap_abort=0.0`, max node `2^{63.9278}` B `<2^{64}` B).

## 3.5 Boot-Root Factor Recovery (48D `O_48` 3-Gate Progressive ECM + Deterministic `K_boot=34` Cap, Steps A–E) (`ADAPTIVE.md` §1)

For uniform `e in [0,r-1]`, 48D `O_48` boot retains DF post-order root `P=prod_{p<=2^{62.4688}} p` (`<=2^{59.9976}` B, peak `<=2^{62.9976}` B `<2^{64}` B). Kept vectors (`|N_{K_f}(v)|<=2^{2113}`, Rouche-certified & 40-prime exact CRT covered) run **3-Gate Progressive Boot ECM + Steps A–E** (`BOOT_2GATE_ON=BOOT_3GATE_ON=True`, `boot_3gate_ok=True`, `boot_o48_ok=True`):
- **Step A (Gate-1):** Reduces `P mod |N_{K_f}(v)|` -> `S*C`; aborts if `C>2^{1200}` (`ea=[3,1200]`).
- **Gate-1.5 (`b_mid1=84.4375`, `BOOT_KM1=22`):** 1-rung T2 Suyama-12 ECM (`H-ECM,H-SEP>=0.60`) strips primes in `(2^{62.4688},2^{84.4375}]`, leaving `C_{1.5}`; aborts if `C_{1.5}>2^{1000}` (`BOOT_TAU15=1000.0`, under **`H-EB0-3G`**).
- **Gate-2 (`b_mid2=121.4375`, `BOOT_KM=54`):** Continues 1-rung T2 ECM to `2^{121.4375}`, leaving `C_2`; aborts if `C_2>2^{580}` (`BOOT_TAU2=580.0`, under **`H-EB0-3G`**).
- **Final ECM & Deterministic Missing-FB Cap (`n_A=144.5625`, `K_boot=34`):** Full ECM on `C_2<=2^{580}` + primality checks (`<=12` A-primes `<=2^{144.5625}`, `<=1` B-prime `<=2^{170}`, `sum(X_1+X_2+X_3+Y)<=1200`, `sum(X_2+X_3+Y)<=1000`, `sum(X_3+Y)<=580`); plus deterministic predicate rejecting any candidate with `>=1` omitted FB prime `<2^{54.4}` or `>34` primes in `[2^{54.4}, 2^{59.0})` (pure 1st-moment Markov yield bound at `g===1.0`).
- **Steps B–E:** Deferred Pollard-Strassen over `[1,2^{62.4688}]` (`<=2^{57.959}` Ir, charged `2^{59}` Ir) on accepted roots only, mapping ideals into 14-column `plan59` + `2` zero-child `(54.4,59.0)` leaf bottom nodes (`R=76`, uniform `p0_floor=0.001`) to recover `x=(log_g(z_e)-e) mod r`.
