# STORAGE.md: exact-rational C47 storage, single-batch `F_0`, Band-1 and `1,088 KiB` `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` (`DELTA=250/10000`, `R_a=323.70<R_a*sqrt(1+DELTA)<=327.73<R_A_MAX=364`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=13,157,303,891,781<=2^{43.5810}`): `C[a]<=2^{47.5720}` B, live rows `N_sc*CB1<=2^{91.1529}` B `<2^{92}` B, `E_0<=2^{63.9131}` B, `L[k]<=2^{63.9189}` B (`N_L=2^{27}`, `p_lat=40`), `B[j]<=2^{51.5720}` B (`N_B=2^{16}`), 2-stage `F_0<=2^{63.3793}` B (`F2_KS2=1`, `L_2=51`, `F2_CAP=198`). **`machine_total<=2^{92.0407}` B `<2^{93}` B** (`storage_cap_abort=0`, max node `<=2^{63.9189}` B).

## 2. Data Movement, Broadcast & 2-Phase Distributed Drain

`bcast_ls64` `1.03125<=1.035` Ir/16B; Band-1 `5.7773<=5.78=C_LIST_B1`; Band-2 `EMIT8` private `C[a]` rows plus dual-mapped `1,088 KiB` `P_a` (`139,255` slots), `p_overflow=0`, DP `cap=69,627`, `e8_owner_drain` `25.25<=26.0` Ir/flush, `D(O)>1.02` -> `EMIT9` (`2^{61}` B slab, `4,089` hits/page, `1.26921<=1.272` Ir/hit).

## 3. Working Sets (`<2^{64}` B), Total Storage (`<2^{93}` B) & 3-Gate Boot Steps A–E

Working-set bounds and boot steps: `proof.md` §§2,6.
