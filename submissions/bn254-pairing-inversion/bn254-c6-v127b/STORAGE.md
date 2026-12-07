# STORAGE.md: Exact-Rational C47 Storage, Band-1 (`N_L=2^{27}`), `512 KiB` `EMIT8`/`EMIT9` & Stage-4 (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof: `DELTA=150/10000>=EPS_OR_MAX`, `R_a=384.40<R_A_MAX=410`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=25,699,085,723,765<=2^{44.5468}`. Every node `<2^{64}` B (`1` Ir/ld/st); `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{48.5432}` B `<2^{52}`; live rows `L=N_sc*CB1<=2^{93.0899}` B `<2^{94}` B):
- **`C[a]` (`N_sc`):** `CB1` + `512 KiB` `P_a` + `1 MiB` outbox: `<=2^{48.5432}` B (`<=1,493<2^{26}` blocks).
- **`E_0` (`1`):** `a_tab` + `owner_head` + `0.75` EiB `DUMMY_ARENA` + `2^{60}` B `EMIT9` slab + `64 KiB` `e8_out_q` + `B_TAB` + 64-shell `512 KiB` `P_a` + `32*|E_b^+|` + `1` TiB `isqrt` + `2` GiB `WHEEL_TABS` + `2^{42}` B `PT_TABLES_CAP`: `<=2^{63.9929}` B.
- **`L[k]` (`2^{27}`):** `15` EiB pool (`<=2^{59.6824}` B) + `2^{57}` B scratch: `<=2^{63.9190}` B. **`B[j]` (`2^{16}`):** `<=2^{52.5432}` B. **`F_0` (`1`):** `L_f=51` tree (`F_NODE_SP=33,267,214,297,347,988`): `<=2^{63.9278}` B.

## 2. Movement, Drain & Working Sets (`<2^{64}` B/node, Total `<2^{94}` B)

- **Band-1 & Band-2:** `bcast_ls64` (`1.035`), `C_LIST_B1=5.78`, `b1c_row=15.15`, `b1_row_sec=4.13`, `256x b1_apply` (`1.251`); `EMIT8` `e8_scan16_trigger=1.4375`, `110.25<=112.0` Ir/flush; `EMIT9` `1.27619<=1.277` Ir/hit (`0` leaks).
- **Working Sets & Total:** LA (`bw=(384,24)` Gram) `<=2^{59.3716}` B; Stage-1/2 PT `<=2^{41.31}` B; ECM `<=601.97 MiB`; Boot batch-smoothness root (`LB=62.0`) `<=2^{59.5289}` B retained (peak `<=2^{62.5289}` B; 7 trees sequential). **`stor_bound.py`: `machine_total<=2^{93.3793}` B `<2^{94}` B**, `storage_cap_abort=0`, max node `2^{63.9929}` B.
- **Stage-4 Multi-LB Band-D1 `6D+6D` & Table-Free 4D-Owner/8D-Payload 12D FP (`R in [44..103]`, `0` PT tables):** Low primes `<=2^{P_1}` use Band-D1 `6D+6D` (`ram_1p<=2^{45.843}` B @`R=103`); high primes `(2^{P_1},2^{lb_n}]` (`lb_n<=62.0`) use table-free 12D FP (`S=2R+1<=207`, owners `<=9.18e8<2^{36}`, per-owner `<=207^8=2^{61.5479}` B `<2^{64}` B, total `<=2^{91.3218}` B `<2^{93.3793}` B). Canonical ellipsoid pure-12D-FP bootstrap (`L_e cap E_{Ge'}(76)`, `nsides=1`, `band_af=1.0`, zero `6D+6D`) is gated by exact integer `11x11` Bareiss adjugate coordinate widths so every accepted `L_e` satisfies 8D-payload per-owner `<2^{64}` B (`max=2^{61.1472}` B live) and total `<2^{93.379}` B (`9/10` pass live vs conservative `p_gate_lll=0.50`), feeding the 534-node Multi-LB FP DAG to recover `x=(log_g(z_e)-e) mod r`.
