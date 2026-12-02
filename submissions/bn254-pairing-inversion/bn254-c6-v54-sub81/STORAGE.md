# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Direct-Apply Band-1 (`N_L=2^{29}`) & 64-Shell `EMIT8` (`31` Inner Shells) Layout (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=1/200>=EPS_OR_MAX=35/10000`, `R_a=550.51<R_A_MAX=553.0`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=146,258,946,070,230=2^{47.0555}` (`C[0]` sink):
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Each node has `<2^{64}` B byte-addressed RAM (`1` Ir/scalar ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1=2^{51.0632}` B, `ROW_VBASE+CB1=2^{51.2292}<2^{52}<2^{64}` B, `max_rec_addr_lt_2_52=True`). 1-plane `B_TAB` & Band-1 lists store `ROW_VBASE+b_off` (`+0` OOB sink), allowing bare `staddb`.
- **Live Shell-1 score rows:** `L=N_sc*CB1<=2^{98.1187}` B `<2^{99}` B.
- **Score nodes `C[a]` (`N_sc=146,258,946,070,230`):** `CB1` (`2^{51.0632}` B) + `0` Band-1 inbox (Direct-Apply) + `128 KiB` dual-mapped `P_a` (inner-shell worst case) + `1 MiB` outbox: **`C[a]<=2^{51.0632}` B (`2.090` PiB)**; `2^{38}`-B block index `<=2^{13.0634}<2^{26}`.
- **Lattice emitter `E_0` (`1` node, single-threaded):**
  - In-place `8 B` `a_tab[pack_a]` + `8*N_sc` (`1.015` PiB) dense `&a_tab` pointer list for `LD64B` `emit8_lazy_flush`: valid `a in E_a^+` init/reset to `slot_a+0x40` (`[slot_a+0]=&a_tab[pack_a]!=0` preserved in both `EMIT8` & `EMIT9`; `ptrs[]` deleted). OOB `a` maps to `DUMMY_ARENA` (`EMIT8`) or `DUMMY_SLOT+0x40` (`[+0]=0`, `8`-op reset, `0` wakes in `EMIT9`).
  - **`1.0` EiB `DUMMY_ARENA` (`2^{60}` B = `2^{57}` `8 B` slots):** In `EMIT8`, `a=0` resets in `1` `str`/epoch while OOB `a!=0` writes sequentially with **zero resets and zero overflow** across Lattice B2, certified by `dummy_arena_ok=(21*2*|E_b^+|*8 < 2^{60})` (`2^{59.455}<2^{60}` B).
  - 1-plane `8 B` `B_TAB[pack_b]` (`a_tab_8b_and_1plane_btab_ok=True`).
  - **64-shell dual-mapped `P_a` pages (grouped contiguously by radial shell `m=0..63`):** Inner **31** shells (`m<31`, up from `10`) hold `128 KiB` (`16,375` usable payload slots `[+0x40..+0x1FFF8]`, lazy threshold `T_m=4,088`), outer `33` (`m>=31`) hold `64 KiB` (`8,183` usable slots `[+0x40..+0xFFF8]`, lazy threshold `T_m=2,040`), total `(N_sc+ceil(31*N_sc/64))*64 KiB=12.435` EiB; all `64 KiB`-aligned for `EMIT9` (`tbnz #15`, `bic #0xFFFF`).
  - Plus `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.9891}` B (`15.880` EiB `<16` EiB)**.
- **Per-band list nodes `L[k]` (`N_L=2^{29}`):** Deleting Band-1 staging raises list pool cap to `15.0` EiB (`30*2^{59}` B, `N_L=2^{29}`, `lists_node_max_log2=63.9069`) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9191}` B (`15.128` EiB `<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=13`, `21,814,168` B) + `1 GiB` queue: **`B[j]<=2^{55.0632}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=50` tree + `1 GiB` staging: **`F_0<=2^{62.7915}` B (`6.924` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` nodes + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + **`128*N_L*N_sc` (`2^{68.768}` u)** explicit outer `(L[k],C[a])` TTBR switches.
- **Direct-Apply Band-1 `[2^{24},2^{44.0})`:** 16x `base=2^{63}-8p` `list_p1`+`list_b1_p2` (`C_LIST_B1=6.79>=6.78125`); Band-1c `[39.0,44.0)` (`p_cut=39.0`, unsectored, wheel-free) stores 16B `(start_k,end_k)` pairs with 64B-aligned `start_k` (`P64` padding paid in RAM, **0 dummy hits executed**, `C_B1C_ROW=25.7>=25.62`). Zero Band-1 tail-page flushes.
- **Deterministic sequential synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; 0 spin/WFE/LDAXR/shared queue/bulk copy):**
  1. **Outer-`C[a]` / Inner-`p` Band-1 (`L[k]->C[a]`):** Sequential `k=0..2^{29}-1`, outer over `C[a]`, inner over all primes `p in L[k]` (`32 B` cursor in `L[k]` scratch, `<=160 KiB`). Disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)<2^{64}` (`b1_disjoint_va_ok=True`). Switches `C[a]` ONCE per `(k,a)` and runs `256x b1_apply`/`b1c_apply` (`1.250977<=1.251=C_HIT_LO`).
  2. **64-Shell `EMIT8` (`E_0->C[a]`):** Eligible orbits (`p in [2^{44},2^{61.5}]`, `M_m<=cap_m-T_m+1`, `fl_o<=0.98`) batch `K_m=floor((cap_m-T_m+1)/M_m)` orbits/epoch per shell `m` (`31` inner `128 KiB` `cap=16,375, T_m=4,088`; `33` outer `64 KiB` `cap=8,183, T_m=2,040`; `M_m=3*M_gs_ell_K(24)`, `p_overflow=0`). Between epochs, **`LD64B` `emit8_lazy_flush`** loads `8` dense `&a_tab` pointers per `ld64b` (`22/8=2.75` ops/skipped bucket, `98.0` worst-case `k=1` extra ops/flushed bucket incl. 7-sibling re-scan + `+16` TTBR via `bl e8_sync_apply` preserving `x19,x17` + `256x e8_apply` `1.251`), plus end-of-band `emit8_epoch_flush` drain.
  3. **`EMIT9` fallback (`E_0->C[a]`):** On `P_a` bit-15 trigger (`4,089` slots): `E9FLUSH`(2)+`pt_flush_sync`(13) (`15/4089<=0.008` Ir/leaf; `8`-op dummy reset) calls `28`-op `lat_sync_apply` (`+16` TTBR, `128x lat_apply` `1.263447+0.004<=1.268` Ir/rec) then resets `[x2]=slot_a+0x40`.
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Single-Worker Working Sets (`<2^{64}` B) & Total Storage (`<2^{99}` B)

- **LA (`bw=(768,32)`):** `<=2^{61.2727}` B; **Descent:** DF root `<=2^{60.4664}` B, peak `<=2^{62.4906}` B, ECM `<=601.97 MiB`; **PT on `E_0`:** `<=2^{41.31}` B (`<=2^{42}` B cap incl. `64 MiB` `O_E3`).
- **`stor_bound.py`:** **`machine_total<=2^{98.1575}` B `<2^{99}` B `<2^{100}` B** (`storage_cap_abort=0.0`, max node `2^{63.9891}` B `<2^{64}` B).
- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `80.763422`, `conservative_lat_b2_plus10` `81.980792`, `conservative_srt_030_cap` `80.946617`, `flat_shared_arena_ref` `81.029852`, `de_bruijn_tighter_cap` `80.928785`.

## 3.5 Boot-Root Factor Recovery (2-Gate Progressive ECM, Steps A–E) (`ADAPTIVE.md` §1.2)

For each uniform `e in [0,r-1]`, boot retains only DF post-order product root `P=prod_{p<=2^{62.9375}} p` (`|P|<=2^{60.4664}` B, peak `4.0679|P|<=2^{62.4906}` B, `boot_df_tree_ok`). Kept boot vectors (`|N_g(v)|<=2^{1975}`) run deterministic **2-Gate Progressive Boot ECM + Steps A–E** (`BOOT_2GATE_ON=True`, `boot_2gate_ok=True`):
- **Step A:** Reduces `P mod |N_g(v)|` -> `|N_g(v)|=S*C`; aborts if `C>2^{1225}`.
- **Gate 1 (`b_mid=137.75`, `BOOT_KM=60`):** 1-rung T2 Suyama-12 ECM (`H-ECM,H-SEP>=0.60`) strips primes in `(2^{62.9375},2^{137.75}]`, leaving `C_2`; aborts if `C_2>2^{840}` (`BOOT_TAU2=840.0`, under **`H-EB0-2G`**).
- **Gate 2 (`n_A=164`):** Full ECM on `C_2<=2^{840}` + primality checks verifying `<=11` A-primes `<=2^{164}`, `<=1` B-prime `<=2^{185}`, `sum(X_1+X_2+Y)<=1225`, `sum(X_2+Y)<=840`.
- **Step B (Deferred Pollard-Strassen over `[1,2^{63}]`):** Runs **only on accepted boot roots** (`+2^{59}` Ir in `E3`), evaluating `prod_{i=1}^{2^{31}}(X+i)` at `j*2^{31}` mod `S` to factor `S` (verified on miniature modulus `13,199`).
- **Steps C–E:** Divides out `v_p(N_g(v))`, maps ideals `(p,r_p)` in `O_{K_g}` (`p>2^{59}` via `plan59` DAG; `p in [2^{55},2^{59}]` via 2-step bottom layer `[55,57,59]`), and recovers `x=(log_g(z_e)-e) mod r`.
