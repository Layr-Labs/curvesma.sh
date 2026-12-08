# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{28}`) & Two-Node RPC `EMIT8`/`EMIT9` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`DELTA=0.015>=EPS_OR_MAX`, `R_a=538.74<R_A_MAX=540`, `Q_a,Q_b<=0.85` +`DELTA=0.865`, `max_rows_per_Cs=1`, `E8_INNER_SHELLS=32`, `N_sc=1+Ha_EXACT=131,455,748,992,043<=2^{46.9016}`, `C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps 1 Shell-1 row (`CB0<=2^{48.2435}<2^{49}`, `CB1<=2^{50.9087}<2^{52}`); live rows `N_sc*CB1<=2^{97.8103}<2^{98}` B.
- **Score `C[a]` (`N_sc`):** `CB1` + `128 KiB` dual-mapped `P_a` (64 KiB outer 32 shells) + `1 MiB` outbox: **`<=2^{50.9087}` B**; `2^{38}`-B blocks `<=7,690<2^{26}`.
- **Emitter `E_0` (`1`):** `8 B` `a_tab` + `8*N_sc` ptrs + `0.75` EiB `DUMMY_ARENA` + `8 B` `B_TAB` + 64-shell `P_a` (`32` inner `128 KiB` `F_s=16,375` + `32` outer `64 KiB` `F_s=8,183`, `64 KiB` skew stride) + `32*|E_b^+|` + `1` TiB `isqrt` + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`<=2^{63.8277}` B `<2^{64}` B**.
- **List `L[k]` (`N_L=2^{28}`):** `15` EiB pool (`44,949,227<=2^{28}` shards, `lists_node_max<=2^{61.3971}` B) + `2^{57}` B scratch + `1072*SA` meta: **`<=2^{63.9191}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `496,456` B, `STAGEB_G_SP=1,909`) + `1 GiB` queue: **`<=2^{54.9087}` B**.
- **`f`-cofactor `F_0` (`1`):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`<=2^{63.9278}` B**.

## 2. Data Movement, Two-Node Synchronous Owner-Side RPC & Barriers

- **Broadcast (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches (`barrier_misc_budget_ok=True`).
- **Band-1 `[2^{19},2^{41})`:** 2-lane `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78` (`P_B1_SPLIT=32`, `p_cut=36`, `b1_row_sec=4.125`, `b1c_row=21.125`); sequential `k=0..2^{28}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`), `2*N_L` fences (`<=2^{31}` Ir `<< misc=2^{73.5596}` u).
- **Two-Node Synchronous Owner-Side RPC (`E_0->C[a]`, `two_node_rpc_isolated_ok=True`, `hooks_used=0`):**
  - `EMIT8` (`[2^{41},2^{64.0}]`, `M_s<=F_s-G+1`, `G in {120,248,504,1016,2040,4088}`, `D(O)<=0.98`): batches `T_s=floor((F_s-G+1)/M_s)` orbits/epoch (`p_overflow=0`). `E_0` maps NO `C[a]` row (`E_0.m16=None`; any `staddb`/`staddh` raises `ValueError`, live-verified `_iso_e0`) and writes only 8-B `(ROW_VBASE+b_off)` ptrs into dual-mapped `P_a`. At epoch end, `E_0` runs `emit8_lazy_flush` (`2.375<=2.38`/owner) and issues a synchronous RPC to `C[a]`'s isolated VM (private `ROW_VBASE=2^{48}` row + `_PaView` restricted to `[pa0,pa0+65536)`, live-verified `_iso_pa`) running `e8_sync_apply` (`mov x19, x23`, `<=34` Ir) -> `256x e8_apply` (`1.251`). Including the explicit 16-Ir synchronous RPC handshake (`16*n_rpc` charged in `v25_verify.py`), control is `<=50` Ir inside `F_fl=98.0` Ir/flush (`>=48` Ir headroom, 0 drain queue, 0 hooks). `C_flush<=J_fix+(98/G)*N_emit`, `D=p*J_fix/V_lo+98/G` (`V_lo=2^{93.8}<V_reg`).
  - `EMIT9` fallback: `E_0` (`m16=None`) runs `E9FLUSH`(2)+`pt_flush_sync`(13) -> synchronous RPC to `C[a]` (`_PaView` + private row) running `apply_page` (`11` Ir + `128x apply`), charging `+16` Ir/RPC (`Dm+16*Ai<=8*5184`). Survivors (`C[a]->B[j]->F_0`): `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{100}` B) & 9-Gate Boot

- **LA (`bw=(1024,48)` Gram):** `<=2^{60.2997}` B (`spmv<=2^{59.5061}`, `pm_basis<=2^{59.0586}`); **Descent:** DF root `<=2^{58.9247}` B, peak `<=2^{61.9247}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B; **`machine_total<=2^{97.8344}<2^{100}` B** (`storage_cap_abort=0`, max node `2^{63.9278}` B).
- **9-Gate Boot (`ADAPTIVE.md` §1):** `boot=[174,87,14,1], ea=[2,1340]`, 9 gates (`61.3958/1340`..`152.4375/335`, `H-EB0-9G`), final ECM to `174.0`, deferred Pollard-Strassen (`<=2^{57.645}` Ir, charged `2^{59}`) into the 594-node DAG.
