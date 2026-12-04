# STORAGE.md: Exact-Rational C47 Layout, 3-Chunk `L_f=51` `F_0` & All-64-Shell `EMIT8` (`stor_bound.py`)

## 1. Exact-Rational Storage Proof (`stor_bound.py`, `ok=True`)

Exact `Fraction` proof (`stor_bound.py`): `DELTA=1/200>=EPS_OR_MAX=50/10000`, `R_a=416.11<R_A_MAX=455.0`, `Q_a,Q_b<=0.855`, `max_rows_per_Cs=1`, `N_sc=1+Ha_EXACT=45,995,487,929,813<=2^{45.3866}` (`C[0]` sink):
- **Flat 64-bit RAM & `ROW_VBASE=2^{48}`:** Every node has `<2^{64}` B RAM (`1` Ir/scalar ld/st). Each `C[a]` maps one Shell-1 row `[2^{48},2^{48}+CB1)` (`CB1<=2^{49.3871}` B, `ROW_VBASE+CB1<2^{52}<2^{64}` B). 1-plane `B_TAB` & Band-1 lists store `ROW_VBASE+b_off` (`+0` OOB sink), allowing bare `staddb`.
- **Live Shell-1 score rows:** `L=N_sc*CB1<=2^{94.7737}` B `<2^{95}` B.
- **Score nodes `C[a]` (`N_sc=45,995,487,929,813`):** `CB1` (`<=2^{49.3871}` B) + `0` Band-1 inbox + `128 KiB` dual-mapped `P_a` + `1 MiB` outbox: **`C[a]<=2^{49.3871}` B**; `2^{38}`-B block index `<=2,679<2^{26}`.
- **Lattice emitter `E_0` (`1` node):** In-place `8 B` `a_tab[pack_a]` + `8*N_sc` `&a_tab`; `0.75` EiB `DUMMY_ARENA`; 1-plane `8 B` `B_TAB[pack_b]`; all-64-shell `128 KiB` dual-mapped `P_a` pages (`E8_INNER_SHELLS=64`, `16,375` slots, `T_m=4,088`); `32*|E_b^+|` + `isqrt` LUT (`1` TiB) + `WHEEL_TABS` (`2` GiB) + `PT_TABLES_CAP` (`2^{42}` B): **`E_0<=2^{63.0828}` B (`<16` EiB)**.
- **Per-band list nodes `L[k]` (`N_L=2^{27}`):** Pool cap `15.0` EiB (`20,865,128<=2^{27}` shards, `lists_node_max<=2^{61.2746}` B) + `2^{57}` B scratch + `1072*SA` metadata: **`L[k]<=2^{63.9190}` B (`<16` EiB)**.
- **`B_coord` `B[j]` (`N_B=2^{16}`):** `16*|E_b^+|` + `32 MiB` `g`-SRT (`L_g=8`, `STAGEB_G_SP=1,909`) + `1 GiB` queue: **`B[j]<=2^{53.3871}` B**.
- **3-Chunk `f`-cofactor `F_0` (`1` node, `L_f=51`, `F_NODE_CHUNKS=3`):** At `B_f=2^{65.5}`, the FB product is split into `3` balanced chunks $P=P_1P_2P_3\bmod Q$ (`F_NODE_SP=31,364,630,390,781,936=0x6f6e621f9ed290` limbs/chunk, `Jch/rf=1.9898<2`; `(F_NODE_CHUNKS-1)*F_NODE_SP*8` explicitly added to machine total RAM): **`F_0<=2^{63.9165}` B (`<16` EiB)**. Unified `leaf=7, L=51` batch tree computes the single Newton reciprocal $I_Q$ once (`<=4.1*mul_F(2*(rf+55))` incl. linear ops) + 3 Barrett chunk reductions (`6.0*mul_F`) + 2 modular combines (`6.0*mul_F`) = `16.1*mul_F(2*(rf+55))`, replacing `AF()`'s `3*mul_F(2*(Jf+55))` root charge (`cof<=1.5479` Ir/cell).

## 2. Data Movement, Working Sets (`<2^{64}` B) & Total Storage (`<2^{95}` B)

- **Setup/broadcast & Direct-Apply Band-1 (`[2^{19},2^{42.0})`):** `bcast_ls64` (`1.03125<=1.035` Ir/16B), `list_p1` (`3.8047<=3.82`) + `16x list_b1_p2` (`2.515625`) = `6.3203<=6.33=C_LIST_B1` (`P_B1_SPLIT=32.0`, `p_cut=37.0`). Deterministic synchronous handoff (`E_0->C[a]`, `L[k]->C[a]`; `256x b1_apply=1.251`, `emit8_lazy_flush=2.75`, `p_overflow=0`).
- **Working sets:** LA (`bw=(768,40)` Cauchy-Binet Gram) `<=2^{60.0397}` B; Descent DF root `<=2^{58.7372}` B, peak `<=2^{61.7372}` B, ECM `<=601.97 MiB`; PT on `E_0` `<=2^{41.31}` B.
- **`stor_bound.py`:** **`machine_total<=2^{94.8701}` B `<2^{95}` B `<2^{100}` B** (`storage_cap_abort=0.0`, max node `2^{63.9190}` B `<2^{64}` B).

## 3. Boot-Root Factor Recovery (`O_48`, Zero-`H-EB0-3G`, `KNAP-2G` & `K_boot=6`) (`ADAPTIVE.md` §1)

For uniform `e in [0,r-1]`, 48D `O_48` boot retains DF post-order root `P=prod_{p<=2^{61.2083}} p` (`<=2^{58.7372}` B, peak `<=2^{61.7372}` B). Kept vectors (`|N_{K_f}(v)|<=2^{2113}`, Rouche + 40-prime CRT) run **Zero-`H-EB0-3G` Full-ECM Boot + `KNAP-2G` + Steps A–E**:
- **Step A (Gate-1):** Reduces `P mod |N_{K_f}(v)| -> S*C`; aborts if `C>2^{1115}` (`boot=[165,76,12,1]`, `ea=[2,1115]`).
- **Full ECM (`At2===At`, Zero `H-EB0-3G`):** 100% of Gate-1 survivors pay full 1-rung T2 Suyama-12 ECM (`61.2083->124.1458->142.9167`). Post-ECM Gate-2 (`C_2<=2^{574}`) bounds child counts deterministically inside `KNAP-2G`.
- **Deterministic Missing-FB Cap (`K_boot=6`):** Rejects `>=1` omitted prime `<2^{46.7}` (Stage-3 `O_lo<=2e-4` gate) or `>6` omitted primes in `[2^{46.7},2^{59.0})` (explicit `H-2CORE` Zero-`0.6` + `r<=5` `H-FM`).
- **Steps B–E:** Deferred Pollard-Strassen (`<=2^{58.092}` Ir, charged `2^{59}` Ir) maps ideals into 62-row 17-col deterministic-cap `plan59` + 2-band bottom (`Bot L [46.7,54.0)` `m=0`, `Bot H [54.0,59.0)` `m<=1`, `mu_min=2005.66`, `p0_h5_max=0.001`) to recover `x=(log_g(z_e)-e) mod r`.
