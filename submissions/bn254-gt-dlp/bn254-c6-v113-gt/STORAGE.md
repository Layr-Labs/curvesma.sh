# STORAGE.md: Exact-Rational C47 Storage, 4-Node Depth-50 `f_node` (`L=52`), Band-1 (`N_L=2^{27}`) & `EMIT8`/`EMIT9` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX=150/10000` (`1.50%`), `R_a=382.40<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5431}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{93.0899}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.5431}` B**; `2^{38}`-B block index `<=1,493<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** In-place `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B `EMIT9` spill slab + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` (`57,335` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9505}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`6,311,959<=2^{27}` shards, `lists_node_max<=2^{59.5608}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9189}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.5431}` B**.
- **`f`-cofactor `F_0..F_3` (`N_F_NODES=4` shards, `L=52`):** At `B_f=2^{65.0}` (`KH_F_CAP=0.08`), `F_NODE_SP=ceil(pbits(0,65.0,0.08)/64)=66,534,428,537,979,936`. A single depth-52 node would exceed `2^{64}` B, so the `L=52` Bernstein tree is sharded across **`N_F_NODES=4` nodes**, each holding one depth-`E=50` subtree (**`F_i<=2^{63.4060}` B `<16` EiB** per node, `4*e` charged in global RAM `u`), joined at the top 2 levels (`+256` Ir/cofactor explicitly charged in `Cc`/`Cd` in `model_bn254_v6.py`).

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup/broadcast (`lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** 2-lane wrap-skip `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31`, `p_cut=36`, `C_B1C_ROW=21.15`, `C_B1_ROW_RUN=4.13`).
- **2-Phase Distributed Spill-List & Owner-Drain (`kernels_v32.s`, `verify_dist_handoff`, `0` hooks):**
  1. **Band-1:** Disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)`, `256x b1_apply`/`b1c_apply` (`1.251`).
  2. **Band-2 `EMIT8` (`448 KiB` `P_a`, `p in [2^{41},2^{64}]`):** `E_0` writes hit addresses into dual-mapped `P_a` (`p_overflow=0`); at epoch boundary each `C[a]` runs `e8_owner_drain+e8_sync_apply` in private VA (`25.25<=26.0` Ir/flush worst-case). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{87.90}<2^{88.0148}=V_reg`; `D(O)>1.02` or `p>2^{64}` -> `EMIT9`).
  3. **Band-2 `EMIT9` (`64 KiB` Spill-List + Owner Drain, covering `(2^{64},2^{65.0}]` & overflow orbits):** `e9_spill_push` (`17` Ir, `64 KiB` stride) + `e9_owner_drain` (`apply_page` `5,148` + `19.17` amortized -> **`1.27150<=1.272` Ir/hit**, `12,777` hits, `0` leaks).
- **Survivor forwarding (`C[a]->B[j]->F_{0..3}`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & `B[0..3]` 9-Gate Boot

- **LA (`bw=(384,24)` Gram):** `<=2^{60.8095}` B; **Descent:** DF root `<=2^{58.925}` B, peak `<=2^{61.925}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.3792}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9505}` B).
- **Zero-Abort `B[0..3]` 9-Gate Boot (`ADAPTIVE.md` §1):** Uncapped Bareiss LLL (`P(Abort)===0`, WC `40.69B<=41B`, `E[lll_ir]<=1.56B` under `H-EB3`) inspects `B[0..3]` (`mean_k=2.573`, `0/10,410` rough shared pairs), runs 9-gate cascade (`[174,87,13,1], ea=[2,1320]`), deferred Step B (`2^{59}` Ir), and descends `>59.0` primes into the 248-row `plan59` DAG after unified `[47.5,59.0)` `NB(1)` leaf thinning (`[47.5,54.4)` pure 1-hop 2-core Volterra leaves, `[54.4,59.0)` `BOT54` leaves).
