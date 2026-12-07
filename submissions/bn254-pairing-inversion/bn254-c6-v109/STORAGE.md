# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Band-1 (`N_L=2^{27}`) & All-64-Shell `448 KiB` `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX=150/10000` (`1.50%`), `R_a=388.56<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5432}` B `<2^{52}`). Live rows: `N_sc*CB1<=2^{93.0899}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.5432}` B**; `2^{38}`-B block index `<=1,493<2^{26}`.
- **Emitter `E_0` (`1` node):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B (`2^{45}` `64 KiB` pages) `EMIT9` spill slab + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` (`57,335` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9505}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.6824}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.5432}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31`, `p_cut=36`, `C_B1C_ROW=15.15`, `C_B1_ROW_RUN=4.13`).
- **2-Phase Distributed Spill-List & Owner-Drain (`kernels_v32.s`, `verify_dist_handoff`, `0` hooks/wakeup/spin/WFE/`TTBR`/bulk copy):**
  1. **Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)`, `256x b1_apply`/`b1c_apply` (`1.251`).
  2. **Band-2 `EMIT8` (`448 KiB` `P_a`, `e8_owner_drain`+`e8_sync_apply`):** Each `C[a]` maps `[2^{48},2^{48}+CB1)` privately and dual-maps `448 KiB` `P_a` (`57,335` slots) with `E_0`. Phase 1 (`E_0`): over `T_s=floor((F_s-G+1)/M_s)` orbits (`p_overflow=0`, `G in {64..16376}`), `E_0` writes hit addresses into `P_a`. Phase 2 (`C[a]`): runs `e8_owner_drain` in private VA (`4.0` empty; `25.25<=26.0` WC 7-hit tail). `C_flush(O)<=J_fix(O,G)+(26/G)*N_emit(O)`; `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}<V_reg`) cancels `1/p` (`D(O)>1.02` -> `EMIT9`).
  3. **Band-2 `EMIT9` (`64 KiB` Spill-List + Owner Drain):** `E_0` reserves `2^{61}` B (`2^{45}` `64 KiB`-aligned pages) spill slab + `8*N_sc` `owner_head[]`. Header `[B+0..63]` holds `{&P_a, 4089, w_p, owner_id, next}`; hits `0..4,087` fill `[B+64..B+32767]` (`bit 15==0`); hit `4,088` writes `[B+32768..B+32775]` (`bit 15==1`, firing `tbnz x0,#15`, `32,760` B spare). Phase 1 (`E_0`): flush stubs call `e9_spill_push` (`17` Ir, preserves `NZCV`), linking full `B` onto `owner_head[owner_id]` and advancing `slab_cursor` by `65,536` B. Phase 2 (`C[a]`): runs `e9_owner_drain` in private VA (`apply_page` `5,148` Ir/pg + partial `*(&P_a)` via `e8_sync_apply`, `19.17` Ir/pg amortized). Live 4-CPU audit (`hooks_used=0`, `12,777` hits, `0` leaks): **`(15+17+5,148+19.17)/4,089=1.27150<=1.272` Ir/hit**. Phase barriers (`<=2/epoch * 200` Ir) absorbed in `misc` (`>2^{16}x` margin).
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & Band-D1 / Zero-Gate Sieved Boot

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3440}` B; **Descent & Sieved Boot:** Band-D1 1-list-node prime batch `<=2^{62.0}` B `<2^{64}` B (`1` prime `<=2^{43.9244}` B at `R=85`, `<=2^{45.6}` B at `R=103`), score row `C[a]=P_6[R^2]` `<=2^{40.825}` B at `R=85` (`<=2^{42.49}` B at `R=103`), zero retained `x_EA` product tree (`boot_root_retained_bytes=0`), ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.3793}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9505}` B).
- **Zero-Gate 1-Threshold Sieved Boot (`ADAPTIVE.md` §1):** Draws fresh uniform `e in [1,r-1]`, runs uncapped deterministic `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40,692,920,651`, `2*FIX_LLL` pre-sieve rejection budget), checks exact integer Bareiss/Sylvester spectral bounds `M_0(L_e)<=1730.0` & `lam_min(G_B)>0` (certified `G_T2_16`, `20/20` live prod BN254 `L_e` pass), sieves `B_{12}(85)` on side `g` via 1-side Band-D1+D2 (`<=2^{62}` B/node, Stage-1 `slack=110` -> `Au(59)` -> Stage-2 `N_g>=2^{1050}` & `A>=2^{767}` & `M<=2^{1040}` & `JointVor` -> 1-stage `L_top=145` T2 ECM, deferred `2^{59}` Ir split), descending all primes in `(2^{59},2^{145}]` via `plan59`+46-bin bottom band to recover `x=(log_g(z_e)-e) mod r`.
