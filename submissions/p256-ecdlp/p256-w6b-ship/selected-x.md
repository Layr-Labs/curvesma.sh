# Selected-X Equal-Sum Octad Construction (`p256-w6b-ship`)

- **Curve:** NIST P-256 (`a = -3`, `mu_2 = {+1, -1}`).
- **Pool Layout:** `M_G = 32`, `R_POOL = 16`, `N_POOLS = 512`, `MX = 64` (`8` Equal-Sum Octads `h = 0..7` of `r = 4` pairs sharing `s_h = x_{2m} + x_{2m+1} mod p`).
- **48-Column 3-Window `K8_01[0..2]` (`101 + 101 + 54` bits) + 15-Bank `K8_15` (`(102,102,102,103,103)*3`):**
  - `1 + 3 + 15 = 19` strictly nonzero terms per octad covering degrees `0..8` with zero unused/zero-padded slots.
  - `K8_01` cols `0..7`: `Q_h` linear terms; cols `8..15`: `U_h` linear terms (`x_Y^2` added in real AArch64 by `u_pair_2b_p256`); cols `16..47`: all `32` per-pair `L_q(x_Y)`.
- **Per-Octad 3-Window `X3B` Lagrange Tables (`72` tables/pool):**
  - `Delta_{h,3} = 0 => a_{m,0} == 0` for `m in {0,1,2}` (`6` terms/pair), `9` terms for `m = 3`. Stride `896 B/octad` (`81,064,793,292,668,928` total banks).
- **Phase-0 Mining:** `NBATCH_MINE = 1,525,000,000 * 256`, `PTS_MINE_CHAIN = 992 * 33`, `B1_MINE = 112`, `K_NEED_MINE = 4,096` octads, `p_phase0_fail <= 3.100e-21`.
