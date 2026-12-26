# Flat-64 Banked Fabric Specification (`p256-w5c-ship`)

- **Cluster Counts:** `N_G = 2^60` (+1 control), `N_HOME = 2^88` (`N_REL = 0`), `N_BANK = 2^70` (`M_G = 32`, `N_SUB = 1024`), `N_T = 31,553,266,155,435,896,078,336` (including `N_T_X3B = 108,086,391,056,891,904` X3B Lagrange banks and 3-window `(101, 101, 54)` `K8_01`).
- **Total RAM:** `PEAK_BYTES <= 2^140.914800 B < 2^142 B`.
- **Per-Node/Bank RAM (`< 2^64 B`):**
  - `G_bytes = 8,405,452,029,033,973,824 B` (no `G_SUB_CONST` region needed; 3rd 54-bit window lives directly inside `T_SPEC["K8_01"]`!)
  - `H_bytes = 8,455,244,444,864,512 B`
  - `B_bytes = 9,223,372,039,059,931,136 B`
- **Message Size:** `MSG = 256` bytes per fabric message.

## Disjoint Passive-Wire Service Apertures on `G`
All 19 `SERVICE_ALIASES` are pairwise-disjoint and disjoint from all backed `G_REGIONS`:
- `X3B_TRIG_APERTURE` (`0x0A00_0000_0000_0000`, pure passive-wire 86+85+85-bit slicing of live `t_0, t_1, t_2`)
- `X3B_ACT_APERTURE` (`0x0A00_0001_0000_0000`, raw stored `(C_{h,m,k} * (w_i << sh_i)) mod p` table rows addressed by `X3B_ACT_BASE + 1280*h + 320*m + 64*slot64`)
- `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, `SQ_T2_APERTURE` (6-table 3-sign `SQ_TBL`)
- `Z_TRIG_APERTURE`, `Z_ACT_APERTURE` (Carry-Ext `Q_TBL_TOOM3`, `96+96+s68`, `c_ext in [-5, +5]`)
- `K8_AP_A`, `K8_AP_C`, `T_FWD_APERTURE`, `T_LATCH`, `H_ACT_APERTURE`, `H_OVF_CUR_APERTURE`, `H_OVF_BUF_APERTURE`, `B_LATCH`, `B_META_AP`, `YVIEW`, `POOLREG`, `H_LATCH`.

## `INBOX_LOCK` 18-ERG Protocol (`generic_lock_18erg_p256`)
Acquire ERG 16 (`base + 32768`) via `swp` / `ldaxr` / `wfe` spin, `dsb sy`, write payload at `base + 0`, publish READY on ERG 17 (`base + 34816`) via `stlr`, `dsb sy`, release ERG 16 via `stlr xzr, [x8]`.

## Strict `ARMv8.7-A` Compliance
`-march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror`. Zero `x18`/`w18`, zero SIMD/FP/SVE, zero `adrp`, zero C6.2.155 overlaps, `x30` (LR) strictly preserved.
