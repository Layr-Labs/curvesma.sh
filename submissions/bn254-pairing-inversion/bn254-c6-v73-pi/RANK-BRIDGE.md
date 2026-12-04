# `RANK-BRIDGE.md`: Zero-`w_mid` H3 (`(63.75,63.75)`, `exc=0.075`, `TEXC_REL=2.5e-6`) + 4-Limb `mont4` Zero-Schur Normal Equations `G = D_R A^T D_L A` (Thms 1–4)

## 1. Premises & Normal-Equations Theorems (`H-SM`, `H-R`, Thms 1–4)

`M_full in Z[w]^{R_0 x U'}` (order-6 `tau`-orbits, `chi=p^10 mod r`) + `s_sm=5` Schirokauer cols `S_full=[W_f(P_chi Lambda_f)|W_g(P_chi Lambda_g)] in F_r^{R_0 x 5}` (`eps_f=r^2-1, eps_g=r-1`; fail `<=5/r`). Stage-3 (`2^{u+30.4}` Ir in `misc`): singleton purge (`surplus~6.1636e-5 U'`), pre-merge trim (`TEXC_REL=2.5e-6` + re-purge), `_dc`-guarded merge (`W=48, W_ROW=48.5, AE=24`). Exploratory-v1 `H3` supported by `verify_live_filtsim_z6` (`w_mid===0.0`, 5 supercritical scales `2^{24}..2^{28}`, `22/22` zero-loss, `min_s0>=41`, strictly monotone), miniature filter check, `avgw<=41.88<=48.5, k5<=7.660<=8.10`, wheel `3.8435e-8<=3.90e-8`. **Zero Schur (`LLA_ON=False`):** `M_sw` (`R<=3.95e-6 U'<=2^{38.7835}, N_cols<=1.1190e-6 U'<=2^{36.9639}, D=N_cols+5`) + `S_sw` form `A=[M_sw|S_sw]` (`R>=D`).

0. **`H-SM`:** Standard `exploratory-v1` on `K_f` (deg 48), `K_g` (deg 12); `r` unramified, `[2,2,2,2]`/`[1,1]` mod `r`, `chi`-dims `4,1`; random `(W_f,W_g)` preserves rank 5 w.p. `>=1-5/r`.
1. **`H-R`:** On trimmed (`TEXC_REL=2.5e-6`) post-merge `A=[M_sw|S_sw] in F_r^{R x D}` (`exc=0.075>0.050001>=exc_crit`, zero Schur), `rk(M_sw)=N_cols`, `rk(A)=D-1`, `ker(A)=span{v_true}` (`v_true=(w_true,c_true), c_true!=0`).
2. **4-Limb `mont4` Normal-Eq BW (`G=D_R A^T D_L A`, `m=64, n=8`, `la<=2^{73.577079715}`, `gen<=2^{61.013247710}`, `mem_1own<=2^{59.1324}` B):**
   Draw uniform `D_L in (F_r^*)^R, D_R in (F_r^*)^D`, 64b `X in [0,2^{64}-1]^{m x D}, Z in [0,2^{64}-1]^{D x n}`. Store CSR(`M_sw`), CSC(`M_sw^T`), `S_sw, D_L, D_R, X` in `<=2^{59.1324}` B (`spmv<=2^{59.1123}, pm_basis<=2^{52.9523}`). 4-limb `kernels_v58.s` (`v70_la_and_bound_kernels_ok=True`): `_seg_mont4_cios` (`167`), `_seg_s_sw_dot5_lazy` (`558`), `_seg_s_sw_t_acc5_row` (`541`; dense `1,266`), `_seg_cx_muladd_u64` (`24.0`). `mv_ir=R*(2*Ai_fwd+1266)+D*167` (`Ai_fwd=863.85`, `z6_spmv_ls64_2vec` `5.5058<=5.51`, `c_tail_z6=471.0>=470.26`). Set `d=ceil((D-1)/n), e=ceil((D-1)/m), L=d+e<=L_seq`; compute `S_l=X G^l(G Z)`, `s`-reduced PM-Basis, reverse `f_i`, pick `F_0` invertible, fresh `rho`, ONE Horner `v=sum G^u Z c_u`, verify `A v==0, c!=0`.
   - **Thm 1 (Cauchy–Binet):** Pick `(D-1)` cols `C` w/`rk(A_{:,C})=D-1`; `G_sym=A^T D_L A`. `det((G_sym)_{C,C})=sum_{|S|=D-1}(prod_{i in S}lam_i)det(A_{S,C})^2` (nonzero multilinear deg `D-1`, `r` odd) => `rk(G_sym)=D-1` w.p. `>=1-(D-1)/(r-1)` => `ker(G)=ker(A)=span{v_true}`.
   - **Thm 2 (`D-1` Distinct Nonzero Eigvals & `u_0`):** Pick `j_0` w/`(v_true)_{j_0}!=0`, `C_0={1..D}\{j_0}`; `(G_sym)_{C_0,C_0} in GL_{D-1}(F_r)`. Strong induction (`mu_i=eps` Hensel lift) gives `disc_t(Q)!=0` (deg `(D-1)(D-2)`), `Q(0,mu)!=0` (deg `D-1`). Schwartz–Zippel => `D-1` distinct nonzero eigvals & simple `0` w.p. `>=1-(D-1)^2/(r-1)` => `F_r^D=im(G)(+)ker(G)`, `u_0 in ker(G^T)` w/`u_0^T v_true!=0`.
   - **Thm 3 (Ctrl, Obs & `u_0^T Z!=0`):** Block-Vandermonde: `rk(C_d(G Z))=D-1` (`<=(D-1)/2^{64}`), `O_e(X)` injective on `im(G)` (`<=(D-1)/2^{64}`), `P(u_0^T Z=0)<=2^{-512}`.
   - **Thm 4 (Soundness, Completeness & Fresh-`rho` Horner):** `Z=v_true alpha^T+Z_im`, `f_i in K_Z`, `F_0 in GL_n(F_r)`, fresh `rho` vanishes w.p. `1/r`. Union bound: `P(LA fail)<=2(D-1)/2^{64}+2^{-512}+D(D-1)/(r-1)+1/r<=1.45322e-8`.

## 2. Live Witnesses (`hx_z6.py`)

1. `unplanted_two_sided_5sm_bw_check`: `p=1187,r=593,s_sm=5`, `rk(M)=59,rk(A)=63`, 4-SM `ker_dim=0`, `18x18` sigma-basis, `275^468==679`.
2. `z6_schur_operator_check`: aux `Z[w]` purge/merge (`log2U>=15,Q=1000033`, 0 col loss/backsub errs; prod LA uses zero Schur).
3. `preconditioned_fallback_check`: 3 rect scales `(16,28,21),(20,32,25),(24,36,29)` (`q=1000033`): E2E Thms 1–4 (`pm_horner_e2e_ok=True`) + `D=9` ctrl (`d9_ker_excitation_ctrl_ok=True`).
