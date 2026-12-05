# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{27}`) & `512 KiB EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction`: `DELTA=1/50>=EPS_OR_MAX=200/10000`, `R_a=382.52<R_A_MAX=410`, `Q_a,Q_b<=0.870`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=26,140,998,331,717<=2^{44.5714}` (`C[0]` sink). Mixed-radix table half-widths `A6=BC=(391,364,341,260,260,260)` and `l=BD=(520,484,452,345,345,345)` are shared directly from `stor_bound.py` into `v20_lat_b2.py` and `pt_verify.py`:
- **Score nodes `C[a]` (`N_sc`):** `ROW_VBASE=2^{48}`, `CB1<=2^{48.5679}` B (`L=N_sc*CB1<=2^{93.1393}` B `<2^{94}` B), `128 KiB` `P_a`, `1 MiB` outbox: **`C[a]<=2^{48.5679}` B** (`score_node_log2=48.567842`); `2^{38}`-B blocks `<=1,518<2^{26}`.
- **Emitter `E_0` (`1` node):** `a_tab` (`2^{58.6138}` B) + `B_TAB` (`2^{61.0635}` B) + `0.75 EiB` `DUMMY_ARENA` (`2^{59.5850}` B) + `512 KiB` (`65,527` 8B slots=`524,216` B + 72 B hdr) `EMIT8` queues (`2^{63.5714}` B, 64 shells time-shared) + `8*N_sc` (`2^{47.5714}` B) + `32*|E_b^+|` (`2^{53.5679}` B) + `1 TiB` `isqrt` + `2 GiB` wheels + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9186}` B** (`<16` EiB).
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB cap (`6,462,895<=2^{27}` shards, `lists_node_max<=2^{59.6130}` B) + `2^{57}` B scratch + `1072*SA`: **`L[k]<=2^{63.9190}` B** (`list_node_log2=63.918909`).
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.5679}` B**.
- **2-Stage `f`-SRT (`F_01, F_02`):** Stage-1 (`<=2^{56.0}`, `L=45`, `leaf=6/7`, `F_NODE_SP=1,213,140,504,314,988`) **`F_01<=2^{58.0435}` B**; Stage-2 (`(2^{56.0},2^{65.0}]`, `N_rem<=2^{256}`, `L=51, leaf=4`, `F_NODE2_SP=66,534,428,537,979,936`) **`F_02<=2^{63.6347}` B**.

## 2. Data Movement & Sync Handoff (0 spin/WFE/bulk copy)

- **Broadcast (`lists`):** `a_tab`+`B_TAB`+`bcast_ls64` (`1.03125<=1.035` Ir/16B) + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches. Band-1 `[2^{19},2^{41})`: `list_p1` (`3.8047`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32, p_cut=36, C_B1C_ROW=25.7`).
- **Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`).
- **All-64-Shell `512 KiB EMIT8` (`E_0->C[a]`):** 64 shells sequentially time-share one `65,527`-slot (`524,216` B) queue/score node (`P_APPLY_ACTIVE=1.0`, `C_LAT_APPLY=1.268>=1.267116=apply+flush`); `q_a>0.87` maps to `C[0]` (`0.75 EiB` `DUMMY_ARENA`, `p_overflow=0`). Eligible orbits (`p in [2^{41},2^{65.0}]`, `G in {120..8184}`, `M_s<=F_s-G+1`, `D(O)<=0.98`) batch `T_s=floor((F_s-G+1)/M_s)` orbits/epoch (`emit8_lazy_flush` `2.75`, verified in `v25_verify.py::lat_apply_e2e` at production `524,288`-B stride, `65,527`-slot capacity, and `8,184`-record trigger `x15=0x70000` -> `e8_sync_apply`+`256x e8_apply` `1.251`, `V_lo=2^{87.95}<V_reg<V_{E_{12,trunc}}`). `EMIT9` fallback: `E9FLUSH`(2)+`pt_flush_sync`(13) (`0.003668<=0.008`) + `lat_sync_apply` (`1.263447`) `=1.267116<=1.268=C_LAT_APPLY`. Forwarding: `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & 3-Gate `12D` Boot

- **LA (`bw=(384,24)`):** `<=2^{59.4181}` B; **Descent:** DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B), ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.4197}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `<=2^{63.9190}` B `<2^{64}` B).
- **3-Gate `12D` Boot (`ADAPTIVE.md` §1):** DF root `P=prod_{p<=2^{61.3958}} p` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B); Gate-1 (`>2^{1340}`), Gate-1.5/2 (`86.5521/1075, 130.875/620`), final ECM to `n_A=163.21875` (`<=13` A-primes, `<=1` B-prime `<=2^{174}`), deferred PS (`<=2^{58.073}` Ir, charged `2^{59}` Ir) into 294-node `plan59`+23-band descent.
