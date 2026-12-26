# Lemmas and Kill Certificates (`p256-w6b-ship`)

## Lemma I -- Exact `a = -3` Affine Cancellation
For NIST P-256 `y^2 = x^3 - 3x + b`, `X = (x_X, y_X)`, `Y = (x_Y, y_Y)` (`x_Y != x_X`), and `z = (x_Y - x_X)^{-1} mod p`:
`M * x(X +- Y) + A_aff === f_A(z) -/+ f_u(z) * y_Y (mod p)`, where `f_A(z) = M*(2*y_X^2*z^2 + (3*x_X^2 - 3)*z + x_X) + A_aff` and `f_u(z) = M*(2*y_X*z^2)`. Both `x_Y` and `y_Y^2` cancel identically.

## Lemma II -- 6-Table 3-Sign `SQ_TBL`, `ubfx`-Masked `QS_MUL_CORE_81`, and `SQ_M2_ADD_BAD = 0`
Splitting `s mod 2^256` into `s0 (115b)`, `m (26b)`, `s1 (115b)`, `s2 = s0 + s1 (116b)` with `ubfx #0, #51` clearing `m[0..12]` from `x9`/`x21` before forming `s2`: `SQ_T0_BASE` strictly consumes `vals[4:6]`. Fused 192b `tm0+(tm1<<64)` never overflows (`max(tm0_hi) < 2^34`, `max(tm1_hi) < 2^64 - 2^37`, `4*p + max < 4*2^256`), bounding signed carry `x19 in [-4, +3]`. Full 256-bit `SQ_M2` yields `SQ_M2_ADD_BAD = 0`.

## Lemma III -- Constant-Time 1-Shot Two's-Complement `C0_TBL` Fold
`C0_TBL[idx]` (`idx in 0..26`) stores `(idx - 8)*C0 mod 2^256`. Deterministic `103` steps (`102 + ret`) verified on `qs_mul_br_p256` including explicit `x19 = -3` and `x19 = +2`. Rare 2nd-pass folds billed in Row 13 (incl. `u_pair_2b` carry `<= 3` and `l_pair_2b` carry `<= 2`).

## Lemma IV -- Depth-3 19-Term `K8` + Zero-`t_0` Lagrange Split (`X3B_SUM_6/9`)
1. `fwd64_one_p256` sums all `19` nonzero terms (`x_Y^8` + `3x K8_01[0..2]` + `15x K8_15` over `(102,102,102,103,103)*3` packing degrees `2..7` = `1,536` bits with zero padding), writes `Q_0..Q_7` to `tree_buf`, and computes `Q_ALL = K_SQ^7 * prod Q_h` in `7` `QS_MUL_F81` calls.
2. `p256_fe_inv_ct` + `qs_mul_br_p256(K_SQ^{-2} * R^{-1})` yields `inv_QALL = K_SQ^{-8} * prod Q_h^{-1}`.
3. `k8_prep_qs_p256` unwinds in `14` `QS_MUL_F81` calls directly from `tree_buf`, producing `J_4[h] = K_SQ^{-1} * Q_h^{-1}`.
4. `Delta_{h,3} = 0 => a_{m,0} == 0` for `m in {0,1,2}`: `X3B_SUM_6` (`3x ld64b`) handles `m=0,1,2`, `X3B_SUM_9` (`5x ld64b`) handles `m=3` (`72` X3B tables/pool, `896 B/octad`).
5. `u_pair_2b_p256` (`54` insns) adds live `x_Y^2` in real AArch64; `l_pair_2b_p256` (`42` insns) sums raw 48-col `K8_01[0..2]`.
6. `c1bsplit_l2_p256` (`94` insns) emits `(z_even, c_even in [-4,+3])` and `(z_odd, c_odd in [-4,+4])` via `2x st64b`.

## Lemma 4B -- Bernstein & Abel-Summation Capacity Tails
- `p_d_p2 <= 3.029e-28`, `p_d_cl <= 6.245e-17`, `p_d_rq <= 3.029e-28`, `p_d_f <= 3.196e-09`, `p_phase0_fail <= 3.100e-21`.

## Lemma V-192 -- Error Envelope and `G_GUARD = 24`
50-insn carry-propagated `MUL_F192` guarantees `mul_f192_p256` in `[0, 4]` ULPs and `eo_inc_hot_p256` in `[-5, +11]` ULPs. `ovf_scan_inl_check_p256` ignores low `G_GUARD = 24` bits (`KEYBITS = 36`, `TAG_BITS = 168`), giving `p_guard_cross <= 11/2^24 <= 6.557e-07`.

## Kill Certificates
- `KC-P256-SQ128-KARA`: 2-window Karatsuba `SQ_TBL` loses `+163..+644 mbit` to `T_BUILD`.
- `KC-P256-M1-SAT`: strict Model M1 saturates `~1-2 mbit` below `124.228622`.
- `KC-P256-QUAD-R2`: `r = 2` costs `+0.25` mul/X over `r = 4` Octad.
- `KC-P256-CARRYFREE-F192`: 33-insn carry-free `MUL_F192` fails single-192-bit equality.
