# STORAGE.md: Exact-Rational C47 1-Row-Per-Score-Node, Band-1 (`N_L=2^{27}`) & All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=389.44<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=24,830,205,366,346<=2^{44.4972}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.4933}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{92.9904}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.4933}` B**; `2^{38}`-B block index `<=1,444<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** In-place `8 B` `a_tab` + `8*N_sc` pointers + `0.75` EiB `DUMMY_ARENA` + `8 B` `B_TAB` + 64-shell `128 KiB` `P_a` (`16,375` slots) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{62.5986}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.4933}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & Flush Charges

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32`, `p_cut=36`, `C_B1C_ROW=25.7`).
- **Sync handoff & distributed-memory owner selection (`verify_dist_handoff`, `0` hooks, `0` spin/WFE/bulk copy):**
  1. **Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)`, `256x b1_apply`/`b1c_apply` (`1.251`).
  2. **Explicit `E_0 -> C[a]` Distributed Owner-Selection, Ownership-Transfer & Coordination Protocol (Band-2 `EMIT8` & `EMIT9`):** Each score owner `C[a]` (`a in {1..Ha_EXACT}`) is an independent AArch64 processor whose local MMU exclusively maps `[ROW_VBASE=2^{48}, ROW_VBASE+CB1)` to row `a` (zero `TTBR` switch or VA remapping ever occurs). Each owner `a` has a 1-to-1 dual-mapped `128 KiB` receive buffer `P_a` (budgeted in both `E_0` and `C[a]` above) and an `8 B` coherent doorbell slot `M[a]` at `MBOX_BASE+8*a` (inside `E_0`'s `8*N_sc` pointer table). On flush (`n=4,089` in `EMIT9`; `n>=G` in `EMIT8`):
     - **(a) Sender (`E_0`, `7` Ir):** Writes header `(n,log_p)` into `P_a[0..15]`, reads `owner_id=P_a[16]` (`ldr x14,[x3,#16]`/`ldur x14,[x23,#-40]`), computes `M[owner_id]` (`add x15,x_mbox,x14,lsl #3`), release-publishes `(P_a|READY=1)` (`dmb ishst; orr x16,x3,#1; stlr x16,[x15]`) transferring `P_a` ownership to `C[owner_id]`, and synchronously checks completion (`ldar x16,[x15]; cbnz x16,...`, single check under synchronous handoff). Because `P_a` is `C[a]`'s own receive page, zero second bulk copy of the payload occurs.
     - **(b) Remote owner (`C[owner_id]`, `5` Ir + `apply_page`/`e8_sync_apply`):** Only `C[owner_id]` wakes on `M[owner_id]`, loads `ldar x28,[x_my_mbox]; and x28,x28,#-2`, executes `bl apply_page`/`e8_sync_apply` directly on its private local `[2^{48},2^{48}+CB1)` row, and releases `P_a` via `dmb ishst; stlr xzr,[x_my_mbox]`.
     - **(c) Exact instruction-equivalent accounting (`v25_verify.py::verify_dist_handoff`, live 3-node test `E_0,C[1],C[2]` with `0` hooks & `0` cross-owner leaks):** Combined protocol overhead is `12` Ir/flush (`7`+`5`). For **`EMIT9` (`lat_sync_apply`)**: `27` (register save/restore) + `12` (owner-select/doorbell/ack) + `5,137` (`apply_page` live on `4,089` hits) = **`5,176` Ir / `4,089` = `1.26584<=1.268` Ir/hit** (`+8.85` Ir/flush spare). For **`EMIT8` (`e8_sync_apply`)**: `10` (`K_E8A`) + `14` (`e8_sync_apply` fixed overhead) + `12` (protocol) = **`36.0<=98.0` Ir/flush** (`+62.0` Ir/flush spare; `50.0<=98.0` even at worst-case 7-hit tail).
  3. **All-64-Shell `EMIT8` (`E_0->C[a]`):** Eligible orbits (`p in [2^{41},2^{63.5}]`, `M_s<=F_s-G+1`, `D(O)<=0.98`) batch `T_s=floor((F_s-G+1)/M_s)` orbits/epoch (`p_overflow=0`) with uniform trigger `G in {120,248,504,1016,2040,4088}`; `emit8_lazy_flush` (`2.75`) -> `e8_sync_apply` + `256x e8_apply` (`1.251`). Deterministic `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)`; charging `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`, `e8_denom_le_current_pop_ok=True`) cancels `1/p` with `p` identically in global `lat_b2` (`D(O)>0.98` -> `EMIT9`).
  4. **`EMIT9` fallback:** `E9FLUSH`(2)+`pt_flush_sync`(13) (`<=0.008`) -> `lat_sync_apply` (`1.268`).
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & 9-Gate Boot Steps A–E

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3440}` B; **Descent:** DF root `<=2^{58.9246}` B, peak `<=2^{61.9246}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.2984}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9278}` B).
- **9-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.3958}} p` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B). Kept vectors (`|N_g|<=2^{1975}`) run Gate-1 (`P mod |N_g|`, abort `>2^{1340}`), 8 progressive 1-rung T2 ECM early-abort gates `((12,1278),(19,1215),(23,1133),(40,958),(46,857),(62,606),(73,466),(76,339))` (`73.375..150.042` b, `H-EB0-9G`), final ECM to `n_A=163.2188` (`<=13` A-primes, `<=1` B-prime `<=2^{174}`), then deferred Pollard-Strassen (`<=2^{58.092}` Ir, charged `2^{59}` Ir) into 340-node `plan59`+46-bin bottom band to recover `x=(log_g(z_e)-e) mod r`.
