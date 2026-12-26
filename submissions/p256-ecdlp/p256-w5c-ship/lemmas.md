# Lemmas and Kill Certificates (`p256-w5c-ship`)

## Lemma I -- Exact `a = -3` Affine Cancellation
For NIST P-256 `y^2 = x^3 - 3x + b`, `X = (x_X, y_X)`, `Y = (x_Y, y_Y)` with `x_Y != x_X`, and `z = (x_Y - x_X)^{-1} mod p`:

    M * x(X +- Y) + A_aff === f_A(z) -/+ f_u(z) * y_Y (mod p),
    f_A(z) = M * (2*y_X^2*z^2 + (3*x_X^2 - 3)*z + x_X) + A_aff,
    f_u(z) = M * (2*y_X*z^2).

Both `x_Y` and `y_Y^2` cancel identically. Verified end-to-end across 8 real Equal-Sum Octads (64 real NIST P-256 `X` points) x 2 distinct real `Y` points (`256` EC leaves) plus `64` standalone real `(X, Y)` pairs in `evidence.py`.

## Lemma II -- 6-Table 3-Sign `SQ_TBL` Identity and `SQ_M2_ADD_BAD = 0`
Splitting `s mod 2^256` into `s0 (115b)`, `m (26b)`, `s1 (115b)`, `s2 = s0 + s1 (116b)` with `s0 = p0 (72b) + 2^72 * p1 (43b)` and `s1 = q0 (25b) + 2^25 * p2 (90b)`, the 6 tables `(SQ_0, SQ_1, SQ_2, SQ_M0, SQ_M1, SQ_M2)` satisfy `0 <= SQ_M0 < 2^98`, `0 <= SQ_M1 < 2^128`, and full 256-bit `SQ_M2` (`SQ_M2_ADD_BAD = 0`). Difference `(S_+, sgn_+) - (S_-, sgn_-)` recovers `K_SQ * A * B mod p` with signed carry `x19 in [-5, +4]`.

## Lemma III -- Constant-Time 1-Shot Two's-Complement `C0_TBL` Fold
`C0_TBL[idx]` (`idx in 0..25`) stores `(idx - 8) * C0 mod 2^256`. Adding `C0_TBL[x19 + 8]` with `x7 = asr(x19, 63)` yields `adc x19, x7, xzr == 0` in 1 single pass whenever `0 <= R + x19 * C0 < 2^256` (cold wrap `<= 5*C0/2^256 < 1.17e-9` for `QS_MUL`, `<= 9*C0/2^256 < 2.10e-9` for `X3B_SUM_PAIR`, `<= 17*C0/2^256 < 3.96e-9` for `Q_h`). Deterministic `105` steps (`104 + ret`) verified on `qs_mul_br_p256` including explicit `x19 = -3` and `x19 = +2` cases.

## Lemma IV -- Exact Equal-Sum Octad Lagrange Split + 48-col `K8_01`
For octad `h in 0..7` with pairs `(x_{8h+2m}, x_{8h+2m+1})` sharing `s_h = x_{2m} + x_{2m+1} mod p`, `c_{h,m} = x_{2m}*x_{2m+1} mod p`, `d_{h,m} = x_{2m+1} - x_{2m} mod p`, `Delta_{h,m} = c_{h,m} - c_{h,3}` (`Delta_{h,3} = 0`), and `U = P_{h,3}(x_Y) = x_Y^2 - s_h*x_Y + c_{h,3}`:
1. `fwd64_one_p256` (`acc_0 = K_SQ`) -> `fe_inv` -> `p256_fe_mul_mont(K_SQ^{-1})` -> `k8_prep_qs_p256` yields `J_4[h] = K_SQ^{-1} * Q_h(x_Y)^{-1} mod p`.
2. Three `QS_MUL`s compute `t_0 = J_4[h]`, `t_1 = K_SQ*U*t_0`, `t_2 = K_SQ*U*t_1`, `t_3 = K_SQ*U*t_2`.
3. Since `Q_h(U)/P_{h,m}(U) = prod_{j!=m}(U + Delta_{h,j}) = a_{m,0} + a_{m,1}*U + a_{m,2}*U^2 + U^3`, summing the 9 raw stored `X3B` rows indexed by live `(86, 85, 85)`-bit windows of `(t_0, t_1, t_2)` plus `t_3` yields exact `Ip_{h,m} = K_SQ^2 / P_{h,m}(x_Y) mod p` with ZERO extra `QS_MUL`s.
4. `l_pair_2b_p256` reads pair `q = 4h+m`'s own column `16+q` from the 3-window `K8_01[0..2]` (`101+101+54` bits), producing exact `L_q(x_Y) = (x_Y - x_{2q+1}) / (K_SQ * d_q) mod p`.
5. `c1bsplit_l2_p256` computes `z_even = K_SQ * Ip_q * L_q = (K_SQ^2 / d_q) / (x_Y - x_{2q})` (`c_even in [-5, +4]`) and `z_odd = z_even + Ip_q = (K_SQ^2 / d_q) / (x_Y - x_{2q+1})` (`c_odd in [-5, +5]`). Both fit inside widened `Q_TBL_TOOM3` / `Z2_1` (`s68`, 11 signed carry values `[-5, +5]`).

## Lemma 4B -- Bernstein & Abel-Summation Capacity Tails
Exact `Fraction` bounds via `_bernstein_tail_ub`:
- `p_d_p2` (`CAP_H = 2^46 - 1`, `b = 1`): `<= 3.029e-28`
- `p_d_cl` (`CAND_CAP = 2^37`, `TAG_BITS = 168`, `b = 2`): `<= 6.245e-17`
- `p_d_rq` (`REQ_CAP = 256 * 933 * 2^39`, `b = 2`): `<= 3.029e-28`
- `p_d_f` (inline slot cap `16`, `b = 1`): `<= 3.196e-09`
- `p_phase0_fail` (Janson + `p_bad_x` + zero + defect): `<= 3.100e-21`

## Lemma V-192 -- Single-192-Bit Error Envelope and `G_GUARD = 24`
50-insn carry-propagated `MUL_F192` guarantees `mul_f192_p256` single-192-bit error in `[0, 4]` ULPs and full `eo_inc_hot_p256` error `diff192 in [-5, +11]` ULPs (live `[-4, +8]` across 64 standalone pairs + 256 E2E leaves). `ovf_scan_inl_check_p256` ignores low `G_GUARD = 24` bits (`KEYBITS = 36`, `TAG_BITS = 168`), giving `p_guard_cross <= 11/2^24 <= 6.557e-7`.

## Kill Certificates
- `KC-P256-SQ128-KARA`: 2-window `(128+128)` Karatsuba `SQ_TBL` loses `+163..+644 mbit` to `T_BUILD`.
- `KC-P256-M1-SAT`: strict Model M1 saturates `~1-2 mbit` below `124.228622`.
- `KC-P256-QUAD-R2`: `r = 2` costs `+0.25` mul/X over `r = 4` Octad.
- `KC-P256-CARRYFREE-F192`: 33-insn carry-free `MUL_F192` fails single-192-bit equality (`~4*2^128` ULP error).
