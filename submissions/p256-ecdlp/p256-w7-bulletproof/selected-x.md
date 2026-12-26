# Selected-X Equal-Sum Octad Construction (`p256-w7-bulletproof`)

- **Pool Layout:** `M_G = 32`, `R_POOL = 16`, `N_POOLS = 512`, `MX = 64` (`8` Equal-Sum Octads `h = 0..7`).
- **48-col `K8_01[0..2]` (`101+101+54`) + 8-col `K8_15` (`(102,102,102,103,103)*3`):** `19` strictly nonzero terms/octad gathered in real AArch64 by `k8_gather_octad_p256`. Both exact column counts (`48` and `8`) billed in `T_SPEC`.
- **Per-Octad `X3B` (`72` tables/pool):** `Delta_{h,3} = 0 => a_{m,0} == 0` for `m in {0,1,2}` (`896 B/octad`, `81,064,793,292,668,928` total banks).
- **Phase-0 Mining:** `NBATCH_MINE = 1,525,000,000 * 256`, `B1_MINE = 112`, `K_NEED_MINE = 4,096`, `p_phase0_fail <= 3.100e-21`.
