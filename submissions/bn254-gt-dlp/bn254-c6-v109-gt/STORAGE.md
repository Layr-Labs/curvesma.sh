# STORAGE.md: Exact-Rational Storage Proof (`stor_bound.py`), 2-Phase Drain & Working Sets

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`DELTA=1.50%`, `R_a=388.56<410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=25,699,085,723,765<=2^{44.5468}`): every node `<2^{64}` B (`1` Ir/ld/st); live rows `L=N_sc*CB1<=2^{93.0899}` B (`CB1<=2^{48.5432}` B `<2^{52}`, `ROW_VBASE=2^{48}`):
- **Score `C[a]` (`N_sc`):** `CB1` + `448 KiB` dual-mapped `P_a` + `1 MiB` outbox -> **`C[a]<=2^{48.5432}` B** (`<=1,493<2^{26}` blocks).
- **Emitter `E_0` (`1`):** `8 B` `a_tab` + `8*N_sc` `owner_head[]` + `0.75` EiB `DUMMY_ARENA` + `2^{61}` B `EMIT9` slab + `8 B` `B_TAB` + 64-shell `448 KiB` `P_a` + `32*|E_b^+|` + `1` TiB `isqrt` + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP` -> **`E_0<=2^{63.9505}` B**.
- **List `L[k]` (`N_L=2^{27}`):** `15` EiB pool (`7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.6824}` B) + `2^{57}` B scratch -> **`L[k]<=2^{63.9190}` B**.
- **`B_coord` `B[j]` (`2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`) + `1 GiB` queue -> **`B[j]<=2^{52.5432}` B**.
- **`f`-cofactor `F_0` (`1`):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`) + `1 GiB` staging -> **`F_0<=2^{63.9278}` B**.

## 2. Data Movement & 2-Phase Drain (`verify_dist_handoff`, `0` hooks)

- **Setup/broadcast (`EY`):** `a_tab`/`B_TAB` + `bcast_ls64` (`1.03125<=1.035` Ir/16B) + `128*|E_a|` `b_init` + `N_L*(4.4*|E_a|+8.4*CR)` + `128*N_L*N_sc` TTBR; Band-1 `C_LIST_B1=5.78` (`5.7773`), `C_B1C_ROW=21.15`, `C_B1_ROW_RUN=4.13`; survivor forwarding `64*sf` in `cof`.
- **Band-1:** Sequential `k=0..2^{27}-1`, disjoint VA `C[a]:[2^{48},2^{52})`, `L[k]:[2^{52},2^{52}+g)`, `256x b1_apply`/`b1c_apply` (`1.251`).
- **Band-2 `EMIT8`/`EMIT9`:** `EMIT8` fills dual-mapped `448 KiB` `P_a` (`57,335` slots, `p_overflow=0`); Phase 2 (`C[a]`) drains (`4.0` empty; `25.25<=26.0` Ir/flush; `D(O)>1.02` -> `EMIT9`). `EMIT9` uses `2^{61}` B slab (`64 KiB` pages, hit `4,088` sets `bit 15==1`): `E_0` runs `e9_spill_push` (`17` Ir); Phase 2 (`C[a]`) runs `e9_owner_drain` (`5,148+19.17`) -> `1.27150<=1.272` Ir/hit (`12,777` hits, `0` hooks/leaks; barriers `<<2^{48}` Ir in `misc`).

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{94}` B) & Boot

- **LA (`bw=(384,24)`):** `<=2^{59.3440}` B; **PT:** `<=2^{41.31}` B; **Descent:** DF root `<=2^{58.9455}` B, peak `<=2^{61.9455}` B, ECM `<=601.97 MiB`, Stage-4 6D+6D `K=64` Band-1 `<=2^{78.06}` B across `<=1,092,189<<2^{27}` list nodes (`<=2^{58}` B/node, owner `<=2^{43.60}` B).
- **`stor_bound.py`:** **`machine_total<=2^{93.3793}` B `<2^{94}` B** (`storage_cap_abort=0`, max node `2^{63.9505}` B).
- **Boot (`ADAPTIVE.md` §1):** Retains DF root `P=prod_{p<=2^{61.4167}} p`. Uncapped `+ls64` Bareiss LLL (`P(Abort)===0`, WC `35.74B<=35.8B`, `H-EB3<=1.50B`) inspects `v=B[0]` only (`4,028/4,096` prim, `|N_g|<=2^{1975}`), Gate-1 (`<=2^{1320}`), 2 T2 ECM gates `(24,1100.0)`/`(60,640.0)`, final ECM (`n_A=168.9583`, `<=14` A, `<=1` B `<=2^{175}`), deferred Pollard-Strassen (`<=2^{58.074}`, charged `2^{59}`), 1,036-node DAG -> `x=(log_g(z_e)-e) mod r`.
