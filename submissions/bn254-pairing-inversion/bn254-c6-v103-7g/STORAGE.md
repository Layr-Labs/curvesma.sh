# STORAGE.md: Exact-Rational C47 1-Row-Per-Node, Band-1 (`N_L=2^{27}`) & `448 KiB` `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction`: `DELTA=150/10000>=EPS_OR_MAX`, `R_a=388.56<410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}` (`C[0]` sink):
- **Flat 64b RAM (`ROW_VBASE=2^{48}`):** Each node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5432}` B `<2^{52}`). Live rows: `L=N_sc*CB1<=2^{93.0899}` B `<2^{94}` B.
- **`C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox: `<=2^{48.5432}` B.
- **`E_0` (`1`):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B (`2^{45}` `64 KiB` pgs) `EMIT9` slab + `B_TAB` + 64-shell `448 KiB` `P_a` (`57,335` slots/owner) + `32*|E_b^+|` + `1` TiB `isqrt` + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: **`E_0<=2^{63.9505}` B**.
- **`L[k]` (`2^{27}`):** `15` EiB cap (`7,104,867` shards, `lists_node_max<=2^{59.6824}` B) + `2^{57}` B scratch + metadata: **`L[k]<=2^{63.9190}` B**.
- **`B[j]` (`2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8, STAGEB_G_SP=1,909`) + `1 GiB` queue: **`B[j]<=2^{52.5432}` B**.
- **`F_0` (`1`):** `L_f=51` (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB`: **`F_0<=2^{63.9278}` B**.

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

- **Setup (`EY` in `lists`):** `a_tab` + `B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) to `N_L+N_B` + `128*|E_a|` `b_init(a)` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR.
- **Band-1 `[2^{19},2^{41})`:** 2-lane `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) -> `C_LIST_B1=5.78`; `C_B1C_ROW=21.15`, `C_B1_ROW_RUN=4.13`.
- **2-Phase Drain (`kernels_v32.s`, `verify_dist_handoff`, `hooks_used=0`, `e0_score_ram_mapped=False`):**
  1. **Band-1:** Sequential `k`, disjoint VA, `256x b1_apply`/`b1c_apply` (`1.251`).
  2. **Band-2 `EMIT8` (`448 KiB` `P_a`, `57,335` slots):** Phase 1 (`E_0`) writes hits into dual-mapped `P_a` (`p_overflow=0`). Phase 2 (`C[a]` private VA) runs `e8_owner_drain+e8_sync_apply` (`4.0`/`25.25<=26.0`). `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}`) cancels `1/p` (`D>1.02` -> `EMIT9`).
  3. **Band-2 `EMIT9` (`64 KiB` Spill-List + Owner Drain):** `2^{61}` B slab + `8*N_sc` `owner_head[]`; hit `4,088` fires `tbnz x0,#15`. Phase 1 (`E_0`): `e9_spill_push` (`17`, `64 KiB` stride). Phase 2 (`C[a]`): `e9_owner_drain` (`apply_page=5,148` + `19.17`) -> **`1.27150<=1.272` Ir/hit** (`12,777` hits, `0` leaks, `t5` catches 32 KiB). Barriers (`<<2^{48}`) in `misc`.
- **Survivor forwarding (`C[a]->B[j]->F_0`):** `64*sf` in `cof`.

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & 7-Gate Boot

- **LA:** `<=2^{59.3440}` B; **Descent:** DF root `<=2^{58.9455}` B, peak `<=2^{61.9455}` B, ECM `<=601.97 MiB`; **PT:** `<=2^{41.31}` B. **`machine_total<=2^{93.3793}` B `<2^{94}` B** (`storage_cap_abort=0`).
- **Zero-Abort `B[0]`-Only 7-Gate Boot (`ADAPTIVE.md` §1):** Uncapped Bareiss LLL (`P(Abort)===0`, `WC<=41B`, `E[lll_ir]<=1.56B` under `H-EB3`) selects `v=B[0]` only (`4,028/4,096` prim, `|N_g|<=2^{1975}`), Gate-1 (`<=1350`), 6 T2 ECM gates `((12,1290),(18,1215),(30,1085),(46,880),(62,630),(74,500))`, final ECM (`<=13` A, `<=1` B `<=2^{175}`), deferred Step B (`2^{59}` Ir) into `1,036`-node `plan59`+46-bin bottom band.
