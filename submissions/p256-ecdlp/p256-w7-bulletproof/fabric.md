# Flat-64 Banked Fabric Specification (`p256-w7-bulletproof`)

## 1. Self-Contained 90-Bit PULP `axi_mux` / `axi_demux` Scalar Fabric
- **Endpoints:** `N_G = 2^60` (+1 control), `N_HOME = 2^88` (`N_REL = 0`), `N_BANK = 2^70`, `N_T = 50,442,705,065,316,712,710,144` (`N_T_X3B = 81,064,793,292,668,928`, `N_T_K8_01 = 73,786,976,294,838,468,608`, `K8_01 = 48 cols`, `K8_15 = 8 octad cols`).
- **Explicit Memory:** `FABRIC_BYTES = 405,715,857,271,623,001,644,258,559,262,720 B`, `BATCH_TREE_BUF = 17,179,869,184 B` (inside `G_bytes`), `PEAK_BYTES = 2627735435734062893467822756457528354932800 <= 2^140.914801 B < 2^142 B`.
- **Per-Node/Bank (`< 2^64 B`):** `G_bytes = 8,405,452,046,213,843,008 B`, `H_bytes = 8,455,244,444,864,512 B`, `B_bytes = 9,223,372,039,059,931,136 B`.

## 2. Disjoint Zero-Arithmetic Passive-Wire Service Apertures on `G`
All 19 `SERVICE_ALIASES` are pairwise-disjoint and disjoint from all backed `G_REGIONS` (incl. `BATCH_TREE_BUF`):
- `K8_AP_A` (`0x0100_0000_0000_0000`) / `K8_AP_C` (`0x0D00_0000_0000_0000`): standard-domain `x_Y^1..x_Y^7` latch + 18-bank x 256-B passive-wire read.
- `Z_TRIG_APERTURE` (`0x0900_0000_0000_0000`) / `Z_ACT_APERTURE` (`0x0900_0000_0000_4000`, `4 KiB`): pure bit-slice of AArch64 Toom-3 `(e0_u96, e1_s99, e2_s98, e3_s99, e4_s68)`.
- `X3B_TRIG_APERTURE` / `X3B_ACT_APERTURE`: pure 86+85+85-bit slicing of live `t_0, t_1, t_2` (`896 B/octad`).
- `SQ_T0/1/2_APERTURE`: strictly consumes hardware `vals[0:4]`, `vals[4:6]` (w/ `ubfx #0,#51`), and `vals[6]`.
- `H_ACT_APERTURE` (`HH_INLINE` leaf-dependent `s1 = H_ACT_0 | ((top44) << 5)`), `H_OVF_CUR_APERTURE`, `H_OVF_BUF_APERTURE`, `T_FWD_APERTURE`, `T_LATCH`, `B_LATCH`, `B_META_AP`, `YVIEW`, `POOLREG`, `H_LATCH`.

## 3. `INBOX_LOCK` 18-ERG Protocol & Strict `ARMv8.7-A` Compliance
Acquire ERG 16 via `swp`/`ldaxr`/`wfe`, `dsb sy`, write payload, publish READY on ERG 17 via `stlr`, `dsb sy`, release ERG 16. `-march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror`. Zero `x18`/`w18`, zero SIMD/FP/SVE, zero `adrp`, zero C6.2.155 overlaps, `x30` strictly preserved.
