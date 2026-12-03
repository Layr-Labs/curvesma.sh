# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Direct-Apply Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` Layout (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=494.14<R_A_MAX=515.0`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=95,858,282,916,545=2^{46.4460}` (`C[0]` sink):
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Each node has `<2^{64}` B byte-addressed RAM (`1` Ir/scalar ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1=2^{50.4512}` B, `ROW_VBASE+CB1<2^{52}<2^{64}` B, `max_rec_addr_lt_2_52=True`). 1-plane `B_TAB` & Band-1 lists store `ROW_VBASE+b_off` (`+0` OOB sink), allowing bare `staddb`.
- **Live Shell-1 score rows:** `L=N_sc*CB1<=2^{96.8971}` B `<2^{97}` B.
- **Score nodes `C[a]` (`N_sc=95,858,282,916,545`):** `CB1` (`2^{50.4512}` B) + `0` Band-1 inbox + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{50.4512}` B (`1.366` PiB)**; `2^{38}`-B block index `<=5,600<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):**
  - In-place `8 B` `a_tab[pack_a]` + `8*N_sc` dense `&a_tab` pointer list for `emit8_lazy_flush`: valid `a in E_a^+` init/reset to `slot_a+0x40` (`[slot_a+0]=&a_tab[pack_a]!=0` preserved in `EMIT8`/`EMIT9`; `ptrs[]` deleted). OOB `a` maps to `DUMMY_ARENA` (`EMIT8`) or `DUMMY_SLOT+0x40` (`[+0]=0`, `8`-op reset, `0` wakes in `EMIT9`).
  - **`0.75` EiB `DUMMY_ARENA` (`6<<57` B):** In `EMIT8`, `a=0` resets in `1` `str`/epoch while OOB `a!=0` writes sequentially with zero resets/overflow across Lattice B2 (`dummy_arena_ok=True`).
  - 1-plane `8 B` `B_TAB[pack_b]` (`a_tab_8b_and_1plane_btab_ok=True`).
  - **All-64-shell `128 KiB` dual-mapped `P_a` pages (`E8_INNER_SHELLS=64`):** All `64/64` radial shells hold `128 KiB` (`16,375` usable slots `[+0x40..+0x1FFF8]`, lazy threshold `T_m=4,088`, total `2*N_sc*64 KiB=11.095` EiB), all `64 KiB`-aligned for `EMIT9` (`tbnz #15`, `bic #0xFFFF`).
  - Plus `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.8241}` B (`14.16` EiB `<16` EiB)**.
- **Per-band list nodes `L[k]` (`N_L=2^{27}`):** List pool cap `15.0` EiB (`30*2^{59}` B, `112,157,043<=2^{27}` shards) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B (`15.13` EiB `<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909 >= ceil(pbits(0,19,0.16)/64)=1,908`, `496,456` B) + `1 GiB` queue: **`B[j]<=2^{54.4512}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988 >= ceil(pbits(0,64,0.08)/64)`) + `1 GiB` staging: **`F_0<=2^{63.9277}` B (`15.22` EiB `<16` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` nodes + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` outer `(L[k],C[a])` TTBR switches.
- **Direct-Apply Band-1 `[2^{19},2^{43.0})`:** Half-range `x4` `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.5156`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=34.0`, `p_cut=38.0`, `C_B1C_ROW=25.7`).
- **Deterministic sequential synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; 0 spin/WFE/LDAXR/shared queue/bulk copy):**
  1. **Outer-`C[a]` / Inner-`p` Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)<2^{64}` (`b1_disjoint_va_ok=True`), `256x b1_apply`/`b1c_apply` (`1.250977<=1.251=C_HIT_LO`).
  2. **All-64-Shell `EMIT8` (`E_0->C[a]`):** Eligible orbits (`p in [2^{43},2^{64}]`, `M_m<=cap-T_m+1`, `fl_o<=0.98`) batch `K_m=floor((16375-4088+1)/M_m)` orbits/epoch (`M_m=3*M_gs_ell_K(24)`, `p_overflow=0`). Between epochs, `emit8_lazy_flush` (`2.75` ops/bucket via `ld64b` + indirect `ldr`) flushes active buckets (`>=4,088`) via `bl e8_sync_apply` + `256x e8_apply` (`1.251`).
  3. **`EMIT9` fallback (`E_0->C[a]`):** `E9FLUSH`(2)+`pt_flush_sync`(13) (`15/4089<=0.008` Ir/leaf) calls `28`-op `lat_sync_apply` (`+16` TTBR, `128x lat_apply` `1.263447+0.004<=1.268` Ir/rec) then resets `[x2]=slot_a+0x40`.
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Single-Worker Working Sets (`<2^{64}` B) & Total Storage (`<2^{97}` B)

- **LA (`bw=(768,32)`):** `<=2^{61.2186}` B; **Descent:** DF root `<=2^{57.7892}` B, peak `<=2^{60.7892}` B, ECM `<=601.97 MiB`; **PT on `E_0`:** `<=2^{41.31}` B (`<=2^{42}` B cap incl. `64 MiB` `O_E3`).
- **`stor_bound.py`:** **`machine_total<=2^{96.9199}` B `<2^{97}` B `<2^{100}` B** (`storage_cap_abort=0.0`, max node `2^{63.9277}` B `<2^{64}` B).

## 3.5 Boot-Root Factor Recovery (2-Gate Progressive ECM, Steps A–E) (`ADAPTIVE.md` §1)

For uniform `e in [0,r-1]`, boot retains DF post-order root `P=prod_{p<=2^{60.2604}} p` (`<=2^{57.7892}` B, peak `<=2^{60.7892}` B). Kept vectors (`|N_g(v)|<=2^{1975}`) run **2-Gate Progressive Boot ECM + Steps A–E** (`BOOT_2GATE_ON=True`, `boot_2gate_ok=True`):
- **Step A:** Reduces `P mod |N_g(v)|` -> `S*C`; aborts if `C>2^{1250}` (`ea=[1,1250]`).
- **Gate 1 (`b_mid=134.625`, `BOOT_KM=60`):** 1-rung T2 Suyama-12 ECM (`H-ECM,H-SEP>=0.60`) strips primes in `(2^{60.2604},2^{134.625}]`, leaving `C_2`; aborts if `C_2>2^{840}` (`BOOT_TAU2=840.0`, under **`H-EB0-2G`**).
- **Gate 2 (`n_A=164`):** Full ECM on `C_2<=2^{840}` + primality checks (`<=12` A-primes `<=2^{164}`, `<=1` B-prime `<=2^{180}`, `sum(X_1+X_2+Y)<=1250`, `sum(X_2+Y)<=840`).
- **Steps B–E:** Deferred Pollard-Strassen over `[1,2^{60.2604}]` (`<=2^{58.034}` Ir, charged `2^{59}` Ir) on accepted roots only, mapping ideals `(p,r_p)` into `plan59` + `[55,57,59]` bottom layer to recover `x=(log_g(z_e)-e) mod r`.
