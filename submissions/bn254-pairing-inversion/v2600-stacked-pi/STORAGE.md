# BN254 v2200 Storage & Arena Bound (GT-DLP & Pairing-Inversion)
- Claim (`FIX-U`): `71.406626937` (`exact=71.406626935`, `K_gate=7194244577235879602`, `p_succ>0.39`)
- OP: `(lf,lg)=(66.0,66.5)`, `exc=0.00562`, `W=13.7`, `A3=39.0`, `p_lat=41.5`, `F2_B1=61.5`, `CT=51`, `log2_V<=84.613156`, `NC27=1.20e-8`, `CZ(-gamma)` intact.
- `stor_bound.main` (all W22 ON): `ok=True`, `emitter_log2=63.5493<64.0` (W22-1 `f_dead_a_cap=0.0145<=0.01471`, `0/10000` live FN), `f_node_log2=63.0623<64.0` (incl. exact `3,324,170,471,168 B = 3.023 TiB/node` CRT14 tables; `CT=52` breaches `64.435>64.0`), `list_node_log2=63.9189<64.0`, `score_node_log2=54.5837<64.0`, `machine_total_log2=98.0335<100.0`.
- B2 `W22_DL3_FAST` arena: max `(6,6,6,11)` -> `NB=29`, `2^30*1032 B=1.108 TB<<4096 GiB=A8` (`3.97x`), `(BR+1)+B0+B1+B2=30<=32`.
- LA: `mem_1own=59.2788<59.4541` (`m184_z6_66.00_66.50_e0.00562_W137_25..33`).
