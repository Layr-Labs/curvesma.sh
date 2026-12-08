# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{28}`) & Bulk-Synchronous Scalar `EMIT8`/`EMIT9` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`DELTA=0.015>=EPS_OR_MAX`, `R_a=538.74<540`, `Q_a,Q_b<=0.865`, `max_rows_per_Cs=1`, `E8_INNER_SHELLS=32`, `N_sc=1+Ha_EXACT=131,455,748,992,043<=2^{46.9016}`, `C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps 1 Shell-1 row (`CB0<=2^{48.2435}`, `CB1<=2^{50.9087}`); live rows `N_sc*CB1<=2^{97.8103}<2^{98}` B.
- **Score `C[a]` / `32`-Row `C_group`:** Owner `C[a]` (`CB1`+`128 KiB` `P_a`+`1 MiB` outbox): **`<=2^{50.9087}` B** (`2^{38}`-B blocks `<=7,690<2^{26}`). `32`-row `C_group` (`32*CB1`+`32` `P_a`+`32` ptrs): **`<=2^{55.9087}` B `<2^{64}` B** (`score_group32_lt_2_64=True`).
- **Emitter `E_0` (`1`):** `8 B` `a_tab`+`8*N_sc` ptrs+`8*N_sc` `EMIT9` `head_tab`+`2^{46}` B `EMIT9` slab+`0.75 EiB` `DUMMY_ARENA`+`8 B` `B_TAB`+64-shell `P_a` (`32` inner `128 KiB` `F_s=16,375`+`32` outer `64 KiB` `F_s=8,183`, `64 KiB` stride)+`32*|E_b^+|`+`1 TiB` `isqrt`+`2 GiB` `WHEEL_TABS`+`2^{42}` B `PT_TABLES_CAP`: **`<=2^{63.8278}` B `<2^{64}` B**.
- **List `L[k]` (`N_L=2^{28}`):** `15 EiB` pool (`44,949,227<=2^{28}` shards, `lists_node_max<=2^{61.3971}` B)+`2^{57}` B scratch+`1072*SA` meta: **`<=2^{63.9191}` B**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|`+`32 MiB` `g`-SRT (`L_g=8`, `496,456` B, `STAGEB_G_SP=1,909`)+`1 GiB` queue: **`<=2^{54.9087}` B**.
- **`f`-cofactor `F_0` (`1`):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`)+`1 GiB` staging: **`<=2^{63.9278}` B**.

## 2. Data Movement, Bulk-Synchronous Pure-Scalar `EMIT8`/`EMIT9` & Barriers

- **Broadcast/Band-1 (`[2^{19},2^{41})`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B`, `128*|E_a|` `b_init(a)`, `N_L*(4.4*|E_a|+8.4*CR)`, `128*N_L*N_sc` TTBR switches (`barrier_misc_budget_ok=True`). 2-lane `list_p1`(`3.2695`)+`32x list_b1_p2`(`2.5078`)=`5.7773<=5.78` (`P_B1_SPLIT=32, p_cut=36`, `b1_row_sec=4.125`, `b1c_row=21.125`), sequential `k=0..2^{28}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`), `2*N_L` fences (`<=2^{31}` Ir `<< misc=2^{73.5596}` u).
- **Bulk-Synchronous Pure-Scalar `EMIT8`/`EMIT9` (`bulk_sync_isolated_ok=True, zero_hw_primitive_pure_scalar_ok=True, hooks_used=0`):** Standard bulk-synchronous phase barriers between `E_0` (`m16=None`) and score nodes (`C_group`/`C[a]`, `_MemView`-isolated; zero custom hardware primitives, zero polling, zero spin-waits, zero callbacks):
  - `EMIT8` (`[2^{41},2^{64.0}]`, `G in {120..4088}`, `D(O)<=0.98`, `p_overflow=0`): `E_0` (`m16=None`) fills `P_a`; post-barrier, each `32`-row `C_group` (`<=2^{55.9087}` B) runs `emit8_lazy_flush` (`2.375<=2.38` Ir/owner SWAR) or `emit8_epoch_flush` (`7` Ir empty) -> `bl e8_sync_apply` + `256x e8_apply` (`1.251`) + `e8_sync_ret` (`<=48` Ir inside unified **`F_fl=98.0`**; `C_flush<=J_fix+(98/G)*N_emit`, `D=p*J_fix/V_lo+98/G`, `V_lo=2^{93.8}`).
  - `EMIT9`: `E_0` (`m16=None`) runs `E9FLUSH`(2)+`emit_direct_flush`(16)+pure scalar `lat_sync_apply`(`12` Ir: pushes full `4,089`-rec `64 KiB` page onto `head[a]` and bumps `free_slab_ptr` by `65,536` B inside `2^{46}`-B slab; `CU=0.003668<=0.008`). Post-barrier, each owner `C[a]` runs `lat_drain_list`(`11` Ir) -> `apply_page`(`11`+`1280` `lat_apply`) on its private `ROW_VBASE=2^{48}` row: **`CV=1.262225<=1.268`** Ir/rec (`ES=1.25644<=1.26`). Survivors (`C[a]->B[j]->F_0`): `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{100}` B) & 9-Gate Boot

- **LA (`bw=(1024,48)` Gram):** `<=2^{60.2997}` B (`spmv<=2^{59.5061}`, `pm_basis<=2^{59.0586}`); **Descent:** DF root `<=2^{58.9246}` B, peak `<=2^{61.9246}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B; **`machine_total<=2^{97.8344}<2^{100}` B** (`storage_cap_abort=0`, max node `2^{63.9278}` B).
- **9-Gate Boot (`ADAPTIVE.md` §1):** `boot=[174,87,14,1], ea=[2,1340]`, 9 gates (`61.3958/1340`..`152.4375/335`, `H-EB0-9G`), final ECM `174.0`, deferred Pollard-Strassen (`<=2^{57.645}` Ir, charged `2^{59}`) into 594-node DAG.
