# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{27}`), `448 KiB` `EMIT8`/`EMIT9`, Band-D1 & Boot (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX`, `R_a=388.56<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5432}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{93.0899}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.5432}` B**; `2^{38}`-B block index `<=1,493<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B (`2^{45}` `64 KiB` pages) `EMIT9` spill slab + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` (`57,335` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9505}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.6824}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.5432}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** 2-lane `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31`, `p_cut=36`, 16B-desc 2-row `b1c_row` `15.13<=15.15`, `C_B1_ROW_RUN=4.13`), sequential disjoint VA `256x b1_apply`/`b1c_apply` (`1.251`).
- **Band-2 `EMIT8` (`448 KiB` `P_a`, `e8_owner_drain` + `e8_sync_apply`):** `E_0` fills dual-mapped `448 KiB` `P_a` (`57,335` slots/owner, `p_overflow=0`, `G in {64..16376}`) without touching score rows; at epoch end `C[a]` runs `e8_owner_drain+e8_sync_apply` (`4.0` empty; `25.25<=26.0` WC 7-hit tail). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}<V_reg`, `D(O)>1.02` -> `EMIT9`).
- **Band-2 `EMIT9` (`64 KiB` Spill-List + Owner Drain, `verify_dist_handoff`, `0` hooks, `e0_score_ram_mapped=False`):** `E_0` links full `64 KiB` pages (`4,089` hits, `tbnz x0,#15`) via `e9_spill_push` (`17` Ir) onto `owner_head[a]`; `C[a]` drains via `e9_owner_drain` (`apply_page` `5,148` + `19.17` -> **`1.27150<=1.272` Ir/hit**, `12,777` hits, `0` leaks). Bulk barriers (`<<2^{48}` Ir) absorbed in `misc`; survivor forwarding `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B), Band-D1 & Boot

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3440}` B; **PT:** `<=2^{41.31}` B; **ECM:** `<=601.97 MiB`; **Boot DF root:** `<=2^{58.9455}` B (peak `<=2^{61.9455}` B).
- **Band-D1 `6D+6D` Descent (`R>=20`, `exact_levels.py::banded_cell_ir`):** Contiguous shell-ordered `b`-list (`8*P_6[R^2]` B) + `K+1` prefix cursors (`8*(K+1)*2^{P_1}` B) per prime fits inside `<=2^{62}/16=2^{58}` B/prime (`<=2^{45.6732}` B at `R=103, K=48, P_1=34`), so 1-list-node prime batches stay `<=2^{62}` B `<2^{64}` B; score row `P_6[R^2]<=2^{42.5}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.3793}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9505}` B).
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.4167}} p` (`<=2^{58.9455}` B, peak `<=2^{61.9455}` B). Uncapped Bareiss LLL (`P(Abort)===0`, WC `39.97B<=41B=FIX_LLL`, empirical mean `E[lll_ir]<=1.56B` under `H-EB3`) selects exclusively `v=B[0]` (`4,028/4,096` primitive, `|N_g|<=2^{1975}`), runs Gate-1 (`P mod |N_g|`, abort `>2^{1320}`), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` and `(60,640.0)`, final ECM to `n_A=168.9583` (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), then deferred Pollard-Strassen (`<=2^{57.997}` Ir, charged `2^{59}` Ir) into 1,036-node `plan59`+46-bin bottom band to recover `x=(log_g(z_e)-e) mod r`.
