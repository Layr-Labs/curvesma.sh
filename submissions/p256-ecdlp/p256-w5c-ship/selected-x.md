# Selected-X Equal-Sum Octad Construction (`p256-w5c-ship`)

- **Curve:** NIST P-256 (`a = -3`, `mu_2 = {+1, -1}`, no CM endomorphism).
- **Pool Layout:** `M_G = 32` generators/cluster, `R_POOL = 16` pools/cluster, `N_POOLS = 512` pools, `MX = 64` selected `X`-points per pool (`8` Equal-Sum Octads `h = 0..7` of `r = 4` pairs sharing `s_h = x_{2m} + x_{2m+1} mod p`).
- **48-Column 3-Window `K8_01[0..2]` (covering all 256 bits of `x_Y = 101 + 101 + 54` directly in `T_SPEC["K8_01"]`):**
  - Cols `0..7`: `Q_0..Q_7` linear terms (degree 2..7 in `K8_15`, `B^8` added in `fwd64_one_p256`).
  - Cols `8..15`: `U_0..U_7(x_Y) = c_{h,3} - s_h*x_Y` linear terms (`x_Y^2` added from `Y` frame).
  - Cols `16..47`: all `32` per-pair `L_q(x_Y) = (x_Y - x_{2q+1}) / (K_SQ * d_q)` linear polynomials.
- **Per-Octad 3-Window `X3B` Lagrange Tables (`96` tables/pool = `8 x 4 x 3`):**
  - Stores `(a_{m,0}*K_SQ^3, a_{m,1}*K_SQ^2, a_{m,2}*K_SQ) * (w_i << sh_i) mod p` over `(86, 85, 85)`-bit windows.
  - Together with `t_3` and `1`-mul `c1bsplit_l2_p256`, produces exact `(K_SQ^2 / d_q)/(x_Y - x_{2q})` and `(K_SQ^2 / d_q)/(x_Y - x_{2q+1})` for all 64 `X`-points.
- **Phase-0 Mining:** `NBATCH_MINE = 1,525,000,000 * 256`, `PTS_MINE_CHAIN = 992 * 33`, `B1_MINE = 112`, `K_NEED_MINE = 4,096` octads, `p_phase0_fail <= 3.100e-21`.
