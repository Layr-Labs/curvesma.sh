# Lemmas and Kill Certificates (`p256-w7-bulletproof`)

## Lemma I -- Exact `a = -3` Affine Cancellation
`M * x(X +- Y) + A_aff === f_A(z) -/+ f_u(z) * y_Y (mod p)` for `z = (x_Y - x_X)^{-1} mod p`. Both `x_Y` and `y_Y^2` cancel identically.

## Lemma II -- Masked `QS_MUL_CORE_81`, Fused 192b, and `SQ_M2_ADD_BAD = 0`
`ubfx #0, #51` clears `m[0..12]` from `x9`/`x21` before `s2 = s0 + s1`; `SQ_T0_BASE` strictly consumes `vals[4:6]`. `max(tm0_hi) < 2^34`, `max(tm1_hi) < 2^64 - 2^37`, `4*p + max < 4*2^256`, bounding `x19 in [-4,+3]`. Full 256-bit `SQ_M2` yields `SQ_M2_ADD_BAD = 0`.

## Lemma III -- Constant-Time 1-Shot `C0_TBL` Fold
`C0_TBL[idx]` (`idx in 0..26`) stores `(idx - 8)*C0 mod 2^256`. Deterministic `103` steps (`102 + ret`) on `qs_mul_br_p256`.

## Lemma IV -- Montgomery Batch Inversion + Std-Domain `K8` Gather + Zero-`t_0` `X3B`
1. `batch_inv_fwd_step_p256`: `prefix[k] = K_SQ^{k+1} * prod_{0..k} Q_ALL[i]`.
2. `p256_fe_inv_ct` + `qs_mul_br_p256(K_SQ^{-2} * R^{-1})`: `acc_{K-1} = K_SQ^{-K-1} * prod_{0..K-1}^{-1}`.
3. `batch_inv_bwd_step_p256`: `inv_QALL_scaled[k] = K_SQ^{-1} * Q_ALL[k]^{-1}` and `acc_{k-1} = K_SQ^{-k-1} * prod_{0..k-1}^{-1}`.
4. `p256_expand_k8_powers` outputs standard-domain `x_Y^1..x_Y^8`; `k8_gather_octad_p256` gathers all `8*19` contiguous octad-major terms into `[x6]`.
5. `Delta_{h,3} = 0 => a_{m,0} == 0` for `m in {0,1,2}` (`X3B_SUM_6` x3 + `X3B_SUM_9`, `72` tables/pool).
6. `L_eoh_ovf_p(8)` / `L_eoh_ovf_m(7)` compute leaf-dependent `s1 = H_ACT_0 | ((q >> 20) << 5)` (`EO_OVF_MAX = 8` billed in Row 16).

## Lemma 4B -- Bernstein & Abel-Summation Capacity Tails
- `p_d_p2 <= 3.029e-28`, `p_d_cl <= 6.245e-17`, `p_d_rq <= 3.029e-28`, `p_d_f <= 3.196e-09`, `p_phase0_fail <= 3.100e-21`.

## Lemma V-192 -- Error Envelope and `G_GUARD = 24`
50-insn carry-propagated `MUL_F192`: `mul_f192_p256` in `[0, 4]`, `eo_inc_hot_p256` in `[-5, +11]`. `p_guard_cross <= 6.557e-07`.

## Kill Certificates
- `KC-P256-SQ128-KARA`, `KC-P256-M1-SAT`, `KC-P256-QUAD-R2`, `KC-P256-CARRYFREE-F192`.
