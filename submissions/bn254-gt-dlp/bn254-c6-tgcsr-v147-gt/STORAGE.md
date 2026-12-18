# STORAGE.md: Exact-Rational C47 Storage, `EMIT8`/`EMIT9` & Working Sets (`stor_bound.py`)

Exact `Fraction` proof (`ok=True`, `DELTA=2.50%`, `R_A_MAX=364`, `N_sc=13,157,303,891,781<=2^{43.5810}`, `N_L=2^{27}`, `N_B=2^{16}`):
- **Score nodes `C[a]`:** private `[2^{48},2^{48}+CB1)` (`CB1<=2^{47.5720}` B) + `1,088 KiB` dual-mapped `P_a` + `1 MiB` outbox (`L=N_sc*CB1<=2^{91.1529}` B).
- **Emitter `E_0`:** `a_tab` + `owner_head[]` + `0.125` EiB `DUMMY_ARENA` + `2^{61}` B `EMIT9` slab + 64-shell `P_a` (`139,255` slots/owner) + `32*|E_b^+|` + `isqrt`/`WHEEL`/`PT_TABLES_CAP` -> **`E_0<=2^{63.9131}` B**.
- **List nodes `L[k]`:** `15` EiB pool (`1,273,620<=2^{27}` shards, `lists_node_max<=2^{57.3170}` B) + `2^{57}` B scratch -> **`L[k]<=2^{63.9189}` B**.
- **`B[j]`:** `<=2^{51.5720}` B. **2-Stage `F_0` (`F2_KS2=1`):** `p<=2^{62}` + `(2^{62},2^{64}]` -> **`F_0<=2^{63.3793}` B**.
- **Drain:** `EMIT8` `4.0` empty / `25.25<=26.0` Ir/flush; `EMIT9` `17+5,148+9.82` -> `1.26921<=1.272` Ir/hit (`hooks_used=0`, `e0_score_ram_mapped=False`).
- **Peak Working Sets (`<2^{64}` B) & Total (`<2^{93}` B):** LA (`bw=(256,32)`) `<=2^{59.3504}` B (`<=2^{59.4541}` B at widened `H3` caps); descent DF root `<=2^{58.9455}` B, peak `<=2^{61.9456}` B, `6D+6D` `B_1` `<=2^{79.99}` B (`<=4,161,048<2^{27}` list nodes), Band-2 `EMIT9` `<=2^{58.58}<<2^{61}` B, ECM `<=601.97 MiB`, PT `<=2^{41.31}` B. **`machine_total<=2^{92.0407}` B `<2^{93}` B** (`storage_cap_abort=0`).
