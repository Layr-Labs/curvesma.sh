# STORAGE.md: Exact-Rational Storage (`R_A_MAX=386`, `816 KiB` `EMIT8`/`EMIT9`, `stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX`, `R_a=384.40<R_A_MAX=386`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=17,988,890,853,941<=2^{44.0322}`. Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.0258}` B `<2^{52}`; live rows `L=N_sc*CB1<=2^{92.0580}` B `<2^{94}` B):
- **`C[a]` (`N_sc`):** `CB1` + `816 KiB` `P_a` + `1 MiB` outbox: `<=2^{48.0258}` B (`<2^{26}` blocks).
- **`E_0` (`1`):** tightened `a_tab`/`B_TAB` (`(274,255,238,181^3)` / `(364,338,317,241^3)`), `owner_head`, `2^{57}` B `DUMMY_ARENA` (`>42*T*8`), `2^{60}` B `EMIT9` slab, `64 KiB` `e8_out_q`, 64-shell `816 KiB` `P_a` (`A4=104,448`), `32*|E_b^+|`, `1` TiB `isqrt`, `2` GiB `WHEEL_TABS`, `2^{42}` B `PT_TABLES_CAP`: **`<=2^{63.8541}` B `<2^{64}` B**.
- **`L[k]` (`2^{27}`):** `15` EiB pool + `2^{57}` B scratch: `<=2^{63.9190}` B. **`B[j]` (`2^{16}`):** `<=2^{52.0258}` B. **`F_0` (`1`):** `L_f=51` tree: `<=2^{63.9278}` B.

## 2. Movement, Working Sets & Stage-4 (`<2^{64}` B/node, Total `<=2^{92.5981}` B `<2^{94}` B)

- **Band-1/2:** `bcast_ls64` (`1.035`), `C_LIST_B1=5.78`, `b1c_row=15.15`, `b1_row_sec=4.13`, `256x b1_apply` (`1.251`); `EMIT8` `e8_scan16_trigger=1.4375`, `110.25<=112.0` Ir/flush; `EMIT9` `1.27619<=1.277` (`0` leaks).
- **Working Sets & Total:** LA (`bw=(384,24)` Gram) `<=2^{59.3716}` B; Stage-1/2 PT `<=2^{41.31}` B; ECM `<=601.97 MiB`; Boot batch-smoothness root (`x_EA=59.0=LB`) `<=2^{56.5289}` B retained (peak `<=2^{59.5289}` B); Stage-4 `K=64` 6D+6D `B_1` descent peak bucket storage `<=2^{78.06}` B (`<=1,092,189<2^{27}` list nodes). **`stor_bound.py`: `machine_total<=2^{92.5981}` B `<2^{94}` B**, `storage_cap_abort=0`, max node `2^{63.9278}` B.
