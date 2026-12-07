# STORAGE.md: Exact-Rational C47 Storage (`stor_bound.py`) & 2-Phase Drain

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX=150/10000` (`1.50%`), `R_a=388.56<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}` (`C[0]` sink):
- **Flat 64b RAM & `ROW_VBASE=2^{48}`:** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5432}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{93.0899}` B `<2^{94}` B.
- **Score nodes `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{48.5432}` B**; `2^{38}`-B block index `<=1,493<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B (`2^{45}` `64 KiB` pages) `EMIT9` spill slab + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` (`57,335` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` LUT + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9505}` B (`<16` EiB)**.
- **List nodes `L[k]` (`N_L=2^{27}`):** `15` EiB pool cap (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.6825}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909>=1,908`) + `1 GiB` queue: **`B[j]<=2^{52.5432}` B**.
- **`f`-cofactor `F_0` (`1` node):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging: **`F_0<=2^{63.9278}` B (`<16` EiB)**.

## 2. Data Movement, Broadcast & 2-Phase Drain

- **Setup/broadcast (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR switches.
- **Band-1 `[2^{19},2^{41})`:** `list_p1` (`3.2695<=3.28`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78=C_LIST_B1` (`P_B1_SPLIT=31`, `p_cut=36`, `C_B1C_ROW=21.15`, `C_B1_ROW_RUN=4.13`).
- **2-Phase Distributed Spill-List & Owner-Drain (`kernels_v32.s`, `v25_verify.py::verify_dist_handoff`, `0` hooks/WFE/`TTBR`/bulk copy):**
  1. **Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)`, `256x b1_apply`/`b1c_apply` (`1.251`).
  2. **Band-2 `EMIT8` (`448 KiB` `P_a`, `e8_owner_drain`+`e8_sync_apply`):** Each `C[a]` maps `[2^{48},2^{48}+CB1)` privately and dual-maps `448 KiB` `P_a` (`57,335` slots) with `E_0` (budgeted on both). Phase 1 (`E_0`): writes hit addrs over `T_s=floor((F_s-G+1)/M_s)` orbits (`p_overflow=0`, `G in {64..16376}`). Phase 2 (`C[a]`): drains privately (`4.0` Ir empty; `25.25<=26.0` Ir/flush worst-case 7-hit tail). `C_flush(O)<=J_fix(O,G)+(26/G)*N_emit(O)`; `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}<V_reg`; `D(O)>1.02` -> `EMIT9`).
  3. **Band-2 `EMIT9` (`64 KiB` Spill-List + Owner Drain):** `E_0` uses `2^{61}` B (`65,536` B stride) spill slab + `8*N_sc` `owner_head[]`. Page `B` header `[B+0..63]` holds `{&P_a,4089,w_p,owner_id,next}`; hits `0..4,087` fill `[B+64..B+32767]` (`bit 15==0`); hit `4,088` sets `bit 15==1` (`tbnz x0,#15`, `32,760` B spare). Phase 1 (`E_0`): `e9_spill_push` (`17` Ir, preserves `NZCV`). Phase 2 (`C[a]`): `e9_owner_drain` + `apply_page` (`5,148` Ir/pg) + `e8_sync_apply` (`6` Ir empty; `19.17` Ir/pg amortized). Live 4-CPU audit (`hooks_used=0`, `12,777` hits, `0` leaks, `t5` catches 32 KiB stride): `(15+17+5,148+19.17)/4,089=1.27150<=1.272` Ir/hit. Phase barriers (`<=2`/epoch * `200` Ir `<<2^{48}`) absorbed in `misc`.
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & `B[0]`-Only 3-Gate Boot

- **LA (`bw=(384,24)` Gram):** `<=2^{59.3274}` B; **Descent:** DF root `<=2^{56.5288}` B, peak `<=2^{59.5289}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{93.3793}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9505}` B).
- **Zero-Abort Uncapped Fixed-Threshold `B[0]`-Only 3-Gate Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{59.0}} p` (`<=2^{56.5288}` B, peak `<=2^{59.5289}` B). Uncapped `+ls64` 2x8 Hensel Bareiss LLL (`P(Abort)===0`, universal worst-case `31,174,551,370<=31.2B=FIX_LLL`, empirical mean work `E[lll_ir]<=0.82B=C_LLL_EB` under `H-EB3`, `N=12,288`) selects exclusively `v=B[0]` (`4,028/4,096` primitive, `|N_g|<=2^{1975}`), runs Gate-1 (`P mod |N_g|`, abort `>2^{1340}`, deterministically implying `#A<=22,#B==0`), forwards every survivor (`100%` retention, zero quota truncation) through 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` and `(60,640.0)` (`H-EB0` `D2=2.0`), final ECM to `175`b, then deferred Pollard-Strassen (`<=2^{57.997}` Ir, charged `2^{59}` Ir) into 1,036-node `0.25`-bit `L_top=175` `plan59`+46-bin bottom band (`BA=8.0`, `Phi_tree<=0.522592`) to recover `x=(log_g(z_e)-e) mod r`.
