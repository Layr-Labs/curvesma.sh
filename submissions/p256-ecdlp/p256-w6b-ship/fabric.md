# Flat-64 Banked Fabric Specification (`p256-w6b-ship`)

## 1. Self-Contained 90-Bit PULP `axi_mux` / `axi_demux` Scalar Fabric
- **Endpoint Counts:** `N_G = 2^60` (+1 control), `N_HOME = 2^88` (`N_REL = 0`), `N_BANK = 2^70` (`M_G = 32`, `N_SUB = 1024`), `N_T = 50,442,705,065,316,712,710,144` (incl. `N_T_X3B = 81,064,793,292,668,928` X3B banks across `72` tables/pool and 3-window `(101, 101, 54)` `K8_01`). Total endpoints `< 2^89`, routed via a 90-bit PULP-style `axi_mux`/`axi_demux` scalar interconnect (`MSG = 256 B`).
- **Explicit Interconnect Memory:** `FABRIC_BYTES = 405,715,857,271,623,001,644,258,559,262,720 B`, charged directly inside `PEAK_BYTES`.
- **Total RAM:** `PEAK_BYTES = 2627735435734043086427194190373112789076032 <= 2^140.914801 B < 2^142 B`.
- **Per-Node/Bank RAM (`< 2^64 B`):** `G_bytes = 8,405,452,029,033,973,824 B`, `H_bytes = 8,455,244,444,864,512 B`, `B_bytes = 9,223,372,039,059,931,136 B`.

## 2. Disjoint Zero-Arithmetic Passive-Wire Service Apertures on `G`
All 19 `SERVICE_ALIASES` are pairwise-disjoint and disjoint from all backed `G_REGIONS` (asserted in `certificate.py`):
- `Z_TRIG_APERTURE` (`0x0900_0000_0000_0000`, `16 KiB`): **ZERO arithmetic** -- pure bit-slice extraction of the 5 AArch64-computed Toom-3 indices `(e0_u96, e1_s99, e2_s98, e3_s99, e4_s68)` written via `ST64B` + `STP`.
- `Z_ACT_APERTURE` (`0x0900_0000_0000_4000`, `4 KiB`): 8 per-X 5-bank `Q_TBL_TOOM3` rows (`8 * 320 = 2,560 B`).
- `X3B_TRIG_APERTURE` (`0x0A00_0000_0000_0000`): pure passive-wire 86+85+85-bit slicing of live `t_0, t_1, t_2`.
- `X3B_ACT_APERTURE` (`0x0A00_0001_0000_0000`): raw stored `(C_{h,m,k} * (w_i << sh_i)) mod p` rows at `X3B_ACT_BASE + 896*h + (192*m if m<3 else 576) + 64*slot64`.
- `SQ_T0/1/2_APERTURE`: strictly consumes hardware `vals[0:4]` (`s`), `vals[4:6]` (`s2` w/ `ubfx #0,#51` mask), and `vals[6]` (`sgn`).
- `K8_AP_A`, `K8_AP_C`, `T_FWD_APERTURE`, `T_LATCH`, `H_ACT_APERTURE`, `H_OVF_CUR_APERTURE`, `H_OVF_BUF_APERTURE`, `B_LATCH`, `B_META_AP`, `YVIEW`, `POOLREG`, `H_LATCH`.

## 3. `INBOX_LOCK` 18-ERG Protocol (`generic_lock_18erg_p256`)
Acquire ERG 16 (`base + 32768`) via `swp` / `ldaxr` / `wfe` spin, `dsb sy`, write payload at `base + 0`, publish READY on ERG 17 (`base + 34816`) via `stlr`, `dsb sy`, release ERG 16 via `stlr xzr, [x8]`.

## 4. Strict `ARMv8.7-A` Compliance
`-march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror`. Zero `x18`/`w18`, zero SIMD/FP/SVE, zero `adrp`, zero C6.2.155 overlaps, `x30` (LR) strictly preserved.
