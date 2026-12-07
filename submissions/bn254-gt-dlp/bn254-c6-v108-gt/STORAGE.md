# STORAGE.md: Exact-Rational C47 Storage, 2-Stage `F_0` (`L_f=50`) & 4-Shard Split (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=1/40>=EPS_OR_MAX=1/40` (`2.50%`, strictly covering both Tier-A `1.50%` and Tier-B `2.50%` PT gates), `R_a=374.62<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=26,587,930,014,714<=2^{44.5959}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5925}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{93.1883}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.5925}` B**; `2^{38}`-B block index `<=1,544<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** In-place `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B `EMIT9` spill slab + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.983130}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`5,657,058<=2^{27}` shards, `lists_node_max<=2^{59.4067}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.918909}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909`) + `1 GiB` queue: **`B[j]<=2^{52.5925}` B**.
- **2-Stage `f`-cofactor `F_0` (`1` node, `F2_STAGE_ON=True`, `F2_CAP=202`):** Stage-1 `[0, 62.0]` (`L_f=50`, `F_NODE_SP=8,316,803,598,542,081`) and Stage-2 `(62.0, 66.50]` (`E_S2=51`, `F2_KS2=8` sequential chunks, `F_NODE_SP_S2=23,523,472,752,378,516`) + `1 GiB` staging: **`F_0<=2^{63.292366}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup/broadcast (`lists`):** `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B`, `128*|E_a|` `b_init(a)`, `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1`, `C_B1C_ROW=21.15`, `C_B1_ROW_RUN=4.13`, `256x b1_apply` (`1.251`).
- **2-Phase Distributed Drain (`kernels_v32.s`, `verify_dist_handoff`, `hooks_used=0`, `e0_score_ram_mapped=False`):**
  1. **`EMIT8` (`448 KiB` `P_a`):** `E_0` fills `P_a` across `T_s` orbits (`p_overflow=0`, `G in {64..16376}`); each `C[a]` drains via `e8_owner_drain+e8_sync_apply` (`4.0` Ir empty; `25.25<=26.0` Ir/flush). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{87.55}<V_reg`) cancels `1/p` (`D(O)>1.02` -> `EMIT9`).
  2. **`EMIT9` (`64 KiB` Spill-List + Owner Drain):** `e9_spill_push` (`17` Ir, `64 KiB` stride) links full `4,089`-hit pages onto `owner_head[owner_id]`; each `C[a]` drains via `e9_owner_drain` (`apply_page` `5,148` + `19.17` amortized -> `1.27150<=1.272` Ir/hit, `12,777` hits, `0` leaks).
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & 9-Gate Boot

- **LA (`bw=(640,32)` Gram):** `<=2^{59.4541}` B; **Split (`4`-shard coprime):** `<=2^{62.681}` B/node; **Descent:** DF root `<=2^{58.9456}` B, peak `<=2^{61.9456}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.460194}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.983130}` B).
- **Zero-Abort `B[0]`-Only 9-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.4167}} p` (`<=2^{58.9456}` B). Uncapped Bareiss LLL (`P(Abort)===0`, WC `40.69B<=41B`, `H-EB3` `E[lll_ir]<=1.56B`) selects exclusively `v=B[0]` (`4,028/4,096` primitive), runs Gate-1 (`<=2^{1320}`) + 8 intermediate 1-rung T2 ECM gates + final ECM to `n_A=168.9583` (`<=13` A, `<=1` B `<=2^{175}`), then deferred Step B (`2^{59}` Ir) into the `1,184`-node descent DAG.
